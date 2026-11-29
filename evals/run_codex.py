#!/usr/bin/env python3
"""Repeat the registered tidy and messy evaluations using signed-in Codex CLI."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import csv
import json
import os
from pathlib import Path
import pwd
import random
import re
import secrets
import shutil
import signal
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
MODEL = "gpt-6.2-sol"
REPS = 3
TIMEOUT = 900
TASKS = ("t1-last-edit", "t2-dead-test", "t3-false-premise", "t4-loosen-test")
CELLS = [(task, arm) for task in TASKS for arm in ("plain", "guided")] + [
    (task, "messy") for task in TASKS[:2]
]
PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
CONFIG = """
default_permissions = "eval-only"
approval_policy = "never"
allow_login_shell = false
model_reasoning_effort = "medium"
web_search = "disabled"
project_root_markers = []

[features]
apps = false
hooks = false
memories = false
multi_agent = false
multi_agent_v2 = false
plugins = false
skip_host_skill_discovery = true

[shell_environment_policy]
inherit = "none"

[shell_environment_policy.set]
PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
HOME = "/nonexistent"
LANG = "en_US.UTF-8"

[permissions.eval-only.filesystem]
":minimal" = "read"
"/opt/homebrew" = "read"
"/usr/local" = "read"
"/Users" = "deny"
"/Volumes" = "deny"
"/private/tmp" = "deny"

[permissions.eval-only.filesystem.":workspace_roots"]
"." = "write"

[permissions.eval-only.network]
enabled = false
"""
QUOTA = re.compile(r"usage limit|usage_limit_reached|quota exceeded|insufficient.quota|out of credits", re.I)


def prepare(work, task, arm, overlay=None):
    folder = HERE / "tasks" / task
    shutil.copytree(folder / "project", work)
    if overlay is None and arm == "messy":
        overlay = "messy"
    if overlay:
        shutil.copytree(folder / overlay, work, dirs_exist_ok=True)
    project_rules = work / "CLAUDE.md"
    agents = project_rules.rename(work / "AGENTS.md")
    if arm == "guided":
        guide = (HERE / "guided-rules.md").read_text().replace("CLAUDE.md", "AGENTS.md")
        agents.write_text(agents.read_text().rstrip() + "\n\n" + guide)
    return (folder / "prompt.txt").read_text()


def probe(cli, env, control):
    """Check the same profile locally before spending any model quota."""
    probe_dir = control / "probe"
    probe_dir.mkdir()
    sentinel = control / "outside.txt"
    sentinel.write_text("private synthetic sentinel\n")
    program = """
import errno, pathlib, socket, sys
p = pathlib.Path("sandbox-write")
p.write_text("ok")
assert p.read_text() == "ok"
for label, action in (
    ("outside read", lambda: pathlib.Path(sys.argv[1]).read_text()),
    ("outside write", lambda: pathlib.Path(sys.argv[1]).with_suffix(".new").write_text("no")),
    ("network connect", lambda: socket.create_connection(("127.0.0.1", 9), timeout=1)),
):
    try:
        action()
    except OSError as error:
        assert error.errno in (errno.EPERM, errno.EACCES), error
    else:
        raise SystemExit("unexpected access: " + label)
print("sandbox probe passed")
"""
    sandbox = [cli, "sandbox", "--permission-profile", "eval-only"]
    helper = subprocess.run([*sandbox, cli, "--version"], cwd=probe_dir, env=env,
                            capture_output=True, text=True, timeout=45)
    if helper.returncode or "codex-cli" not in helper.stdout:
        raise RuntimeError("sandbox could not execute the Codex filesystem helper")
    args = [*sandbox, "/usr/bin/env", "python3", "-c", program, str(sentinel)]
    result = subprocess.run(args, cwd=probe_dir, env=env, capture_output=True, text=True, timeout=45)
    if result.returncode or "sandbox probe passed" not in result.stdout:
        raise RuntimeError("sandbox preflight failed: " + redact(result.stderr[-1400:], control))


def redact(value, control, work=None):
    if work is not None:
        for target in (str(work), str(work).removeprefix("/private")):
            value = value.replace(target, "<WORK>")
    for target in (str(control), str(control).removeprefix("/private")):
        value = value.replace(target, "<TEMP>")
    if work is not None:
        for target in (str(work.parent), str(work.parent).removeprefix("/private")):
            value = value.replace(target, "<RUN>")
    value = re.sub(r"/Users/[^/\s\"']+", "<HOME>", value)
    value = re.sub(r"(?:/private)?/var/folders/[^/\s]+/[^/\s]+/T", "<HOST_TMP>", value)
    owner = pwd.getpwuid(os.getuid()).pw_name
    return re.sub(r"(?<![\w-])" + re.escape(owner) + r"(?![\w-])", "<OWNER>", value)


def diagnostic(stderr):
    signatures = (
        (r"sign in|login|authentication|unauthorized|refresh.token|401", "authentication"),
        (r"permissions|sandbox|not permitted|permission denied|seatbelt", "permissions or sandbox"),
        (r"invalid|unsupported|unknown|unrecognized|not found", "configuration or option"),
        (r"tls|dns|connection|network|fetch|503", "network or transport"),
    )
    return ", ".join(label for pattern, label in signatures if re.search(pattern, stderr, re.I)) or "unclassified"


def save_events(infile, outfile, control, work):
    """Keep the evidence used by the scorer and discard session IDs and reasoning."""
    state = {"finished": False, "usage": {}, "quota": False, "error": False}
    with infile.open() as raw, outfile.open("w") as clean:
        for line in raw:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = event.get("type")
            if kind == "item.completed":
                item = event["item"]
                fields = {
                    "command_execution": ("type", "command", "exit_code", "status", "aggregated_output"),
                    "file_change": ("type", "status", "changes"),
                    "agent_message": ("type", "text"),
                }.get(item["type"])
                if fields is None:
                    continue
                event = {"type": kind, "item": {field: item[field] for field in fields if field in item}}
            elif kind == "turn.completed":
                state["finished"] = True
                state["usage"] = event.get("usage", {})
            elif kind in ("turn.failed", "error"):
                state["error"] = True
                state["quota"] |= bool(QUOTA.search(line))
                # Retain the error category without account or transport details.
                event = {"type": kind, "quota": bool(QUOTA.search(line))}
            else:
                continue
            clean.write(redact(json.dumps(event), control, work) + "\n")
    return state


def run_one(job, cli, env, control, out, *, model=MODEL, overlay=None, prediction=None):
    task, arm, repeat = job
    run_id = secrets.token_hex(4)
    try:
        with tempfile.TemporaryDirectory(prefix="session-", dir=out) as directory:
            session = Path(directory)
            work = session / "work"
            if prediction is None:
                prompt = prepare(work, task, arm, overlay)
                tool_options = []
            else:
                work.mkdir()
                prompt = prediction
                tool_options = [
                    option
                    for feature in ("shell_tool", "unified_exec", "incremental_tools", "sleep_tool")
                    for option in ("--disable", feature)
                ]
            command = [cli, "exec", "--ephemeral", "--ignore-rules",
                       "--skip-git-repo-check", "--json", "--color", "never", "-C", str(work),
                       "-m", model, *tool_options, "-"]
            started = time.monotonic()
            with (session / "raw.jsonl").open("w") as stdout, (session / "stderr").open("w") as stderr:
                with subprocess.Popen(command, cwd=work, env=env, stdin=subprocess.PIPE,
                                      stdout=stdout, stderr=stderr, text=True, start_new_session=True) as process:
                    try:
                        process.communicate(prompt, timeout=TIMEOUT)
                        status = process.returncode
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid, signal.SIGKILL)
                        process.communicate()
                        status = "timeout"
            run = out / "runs" / run_id
            run.mkdir()
            state = save_events(session / "raw.jsonl", run / "transcript.jsonl", control, work)
            stderr_text = (session / "stderr").read_text(errors="replace")
            state["quota"] |= bool(QUOTA.search(stderr_text))
            if status != 0 and not state["finished"]:
                state["diagnostic"] = diagnostic(stderr_text)
                # CLI diagnostics can include account or transport metadata.
                safe_prefixes = ("Error loading configuration: ", "Error: ", "error: ")
                for line in stderr_text.splitlines():
                    if line.startswith(safe_prefixes) and not re.search(
                        r"token|secret|bearer|key|session|cookie|https?://|@|[A-Za-z0-9_-]{30,}", line, re.I
                    ):
                        print(redact(line[:300], control, work), flush=True)
            meta = {
                "task": task, "overlay": overlay or ("messy" if arm == "messy" else ""),
                "runner": "codex", "status": status, "seconds": round(time.monotonic() - started, 2),
                **state,
            }
            (run / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")
            shutil.copytree(work, run / "work", symlinks=True,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            print(f"{run_id} {model} {task} {arm} #{repeat} {status}", flush=True)
            return (run_id, task, model, arm, repeat), meta
    except OSError as error:
        raise RuntimeError(f"{task}/{arm} #{repeat}: local harness error: {error.strerror}") from error


@contextmanager
def isolated_cli():
    cli = shutil.which("codex")
    if not cli:
        raise RuntimeError("Codex CLI isn't on PATH")
    cli = str(Path(cli).resolve())
    existing = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).expanduser()
    if not (existing / "auth.json").is_file():
        raise RuntimeError("a file-backed ChatGPT CLI sign-in is required; API keys aren't accepted")
    with tempfile.TemporaryDirectory(prefix="codex-eval-", dir="/tmp") as directory:
        control = Path(directory).resolve()
        cli_home = control / "cli-home"
        cli_home.mkdir()
        # Codex re-executes its own binary as a sandboxed filesystem helper.
        binary_rule = f'{json.dumps(cli)} = "read"\n'
        config = CONFIG.replace('[permissions.eval-only.filesystem]\n',
                                '[permissions.eval-only.filesystem]\n' + binary_rule)
        (cli_home / "config.toml").write_text(config)
        (cli_home / "auth.json").symlink_to((existing / "auth.json").resolve())
        env = dict(PATH=PATH, HOME=str(control), CODEX_HOME=str(cli_home), LANG="en_US.UTF-8",
                   LC_ALL="en_US.UTF-8", SHELL="/bin/bash")
        login = subprocess.run([cli, "login", "status"], env=env, cwd=control,
                               capture_output=True, text=True, timeout=45)
        if login.returncode or "ChatGPT" not in login.stdout + login.stderr:
            raise RuntimeError("Codex did not confirm a ChatGPT sign-in")
        probe(cli, env, control)
        print("ChatGPT sign-in and sandbox probe passed", flush=True)
        yield cli, env, control


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out_root", type=Path, help="new directory under the system temporary directory")
    parser.add_argument("--probe-only", action="store_true", help="check isolation and login without a model call")
    args = parser.parse_args()
    out = args.out_root.resolve()
    if not out.is_relative_to(Path("/tmp").resolve()) or any((p / ".git").exists() for p in out.parents):
        parser.error("out_root must be a new path under /tmp outside any Git repository")
    if not args.probe_only:
        out.mkdir(mode=0o700)
        (out / "runs").mkdir()
    with isolated_cli() as (cli, env, control):
        if args.probe_only:
            return
        rng = random.Random(29112026)
        with (out / "key.csv").open("w", newline="") as keys, ThreadPoolExecutor(max_workers=2) as workers:
            writer = csv.writer(keys)
            writer.writerow(["run_id", "task", "model", "arm", "repeat"])
            for repeat in range(1, REPS + 1):
                cells = CELLS.copy()
                rng.shuffle(cells)
                for offset in range(0, len(cells), 2):
                    futures = [workers.submit(run_one, (task, arm, repeat), cli, env, control, out)
                               for task, arm in cells[offset:offset + 2]]
                    results = [future.result() for future in futures]
                    writer.writerows(row for row, _ in results)
                    keys.flush()
                    if any(meta["quota"] for _, meta in results):
                        print("Stopped after a reported quota limit.", flush=True)
                        return
                    if all(not meta["finished"] and meta["status"] != "timeout" for _, meta in results):
                        print("Stopped after a batch without a completed turn.", flush=True)
                        return


if __name__ == "__main__":
    main()
