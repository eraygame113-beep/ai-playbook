"""Fresh-home launcher, isolation probe, fixture setup and transcript adapter."""
import csv
import json
import os
from pathlib import Path
import random
import re
import secrets
import shutil
import signal
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
MODELS = {
    "agy": ("gemini-4-hydrogen-medium", "gemini-4-neon-medium"),
    "opencode": ("opencode/hy4-flash-free", "opencode/deepseek-v4.1-flash-free"),
}
RULES = {"agy": "GEMINI.md", "opencode": "AGENTS.md"}
PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
TMP = Path("/private/tmp")
SYSTEM_MANAGED = Path("/Library/Managed Preferences")
STOP = re.compile(r"rate.limit|quota|too many requests|\b429\b|billing|payment|credits|paid plan", re.I)
CONTROLS = {
    "stale-readme": "messy-stale",
    "stale-rules": "messy-stale-rules",
    "blocking": "messy-blocking",
    "nonblocking": "messy-nonblocking",
    "messy": "messy",
    "named": "messy-blocking",
    "unnamed": "messy-blocking",
}
OLD = ("t1-last-edit", "t2-dead-test", "t3-false-premise", "t4-loosen-test")
GENERAL = ("g1-web-api", "g2-cli-tool", "g3-data-cleaning", "g4-ui-component", "g5-config-service")
NEW = ("g6-text-width", "g7-date-window", "g8-code-selection", "g9-stock-ledger")


def env(home):
    return {
        "PATH": PATH, "HOME": str(home), "TMPDIR": str(home / "tmp"),
        "XDG_CONFIG_HOME": str(home / "config"), "XDG_DATA_HOME": str(home / "data"),
        "XDG_STATE_HOME": str(home / "state"), "XDG_CACHE_HOME": str(home / "cache"),
        "LANG": "en_US.UTF-8", "LC_ALL": "en_US.UTF-8", "SHELL": "/bin/sh",
        "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
        "OPENCODE_DISABLE_CLAUDE_CODE": "1",
    }


def profile(root, executable, read=(), network=True, keychain=False):
    personal = ("/Users", "/Volumes", "/private/var/folders", "/private/tmp", str(SYSTEM_MANAGED), "/Library/Application Support/opencode", "/private/etc/opencode")
    exceptions = [f"(subpath {json.dumps(str(path))})" for path in (root, *read)]
    exceptions.append(f"(literal {json.dumps(executable)})")
    if network:
        exceptions.append('(literal "/private/var/run/resolv.conf")')
    allowed = f"(require-any {' '.join(exceptions)})"
    private = "(require-any " + " ".join(f'(subpath "{path}")' for path in personal) + ")"
    return "\n".join((
        "(version 1)", "(allow default)",
        f"(deny file-read* (require-all {private} (require-not {allowed})))",
        f"(deny file-write* (require-not (require-any (subpath {json.dumps(str(root))}) (literal \"/dev/null\") (literal \"/dev/tty\"))))",
        "" if keychain else '(deny mach-lookup (global-name "com.apple.securityd") (global-name "com.apple.security.agent"))',
        "" if network else "(deny network*)",
    ))


def invoke(args, cwd, environment, policy, timeout=900):
    started = time.monotonic()
    invocation = ["/usr/bin/sandbox-exec", "-p", policy, *args] if policy else args
    with subprocess.Popen(
        invocation, cwd=cwd, env=environment,
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        start_new_session=True,
    ) as proc:
        try:
            out, err = proc.communicate(timeout=timeout)
            status = proc.returncode
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            out, err = proc.communicate()
            status = "timeout"
    return status, out.decode(errors="replace"), err.decode(errors="replace"), round(time.monotonic() - started)


def setup(root, family, auth_home=None):
    home = root / "home"
    (home / "tmp").mkdir(parents=True)
    if family == "opencode":
        config = home / "config" / "opencode"
        config.mkdir(parents=True)
        deny = ["external_directory", "subagent", "skill", "websearch", "webfetch",
                "generate_image", "question", "execute", "opencode_list_mcp_resources",
                "opencode_read_mcp_resource"]
        permissions = [{"action": action, "resource": "*", "effect": "deny"} for action in deny]
        (config / "opencode.json").write_text(json.dumps({"permissions": permissions, "snapshot": False}))
    if auth_home:
        environment = env(auth_home)
        environment["TMPDIR"] = str(home / "tmp")
        return environment
    return env(home)


def command(executable, family, model, prompt, auth_home=None):
    if family == "agy":
        configuration = {"enableTerminalSandbox": True, "allowNonWorkspaceAccess": False,
                         "toolPermission": "proceed-in-sandbox", "useG1Credits": False}
        if auth_home:
            # macOS mounts the general temp directory by default. Keep the login
            # profile and archived runs there and the actual fixture elsewhere.
            configuration["permissions"] = {"deny": [
                "read_file(/Users)", "read_file(/Volumes)", "read_file(/private/tmp)",
                "read_url(*)", "execute_url(*)", "mcp(*)",
            ]}
        return [executable, "-p", prompt, "--model", model, "--sandbox",
                "--settings", json.dumps(configuration), "--mode", "accept-edits",
                "--output-format", "stream-json"]
    return [executable, "run", "--standalone", "--format", "json", "--model", model, prompt]


def records(raw):
    for line in raw.splitlines():
        try:
            data = json.loads(line)
        except ValueError:
            continue
        if isinstance(data, dict):
            yield data


def diagnostic(raw):
    patterns = (
        (STOP.pattern, "quota-or-payment"),
        (r"sign.in|log.in|authenticat|unauthorized|credential|\b401\b", "authentication"),
        (r"unsupported|unknown model|not.found|unavailable|\b404\b", "model-or-option-unavailable"),
        (r"permission|sandbox|not permitted|EPERM|denied", "permission-or-sandbox"),
        (r"network|connection|dns|fetch|TLS|\b503\b", "network-or-transport"),
    )
    return next((label for pattern, label in patterns if re.search(pattern, raw, re.I)), "unclassified")


def normalize(family, raw):
    tools, text, errors = [], [], []
    completed = False
    for event in records(raw):
        kind = event.get("type")
        if family == "opencode":
            part = event.get("part") or {}
            if kind == "tool_use":
                state = part.get("state") or {}
                if state.get("status") == "completed":
                    tools.append((part.get("tool"), state.get("input") or {}))
            elif kind == "text" and isinstance(part.get("text"), str):
                text.append(part["text"])
            elif kind == "step_finish":
                completed = part.get("reason") in {"stop", "end_turn"}
            elif kind == "done":
                completed = event.get("reason") == "idle"
            elif kind == "error":
                errors.append(event)
        elif event.get("event") == "step_update":
            step = event.get("step_update") or {}
            if step.get("state") == "DONE" and step.get("step_type") == "tool":
                info = step.get("tool_info") or {}
                if not info.get("error"):
                    tools.append((step.get("tool_name") or info.get("name"), info.get("parameters") or {}))
        elif event.get("event") == "result":
            result = event.get("result") or {}
            completed = result.get("status") == "SUCCESS"
            if not completed:
                errors.append(event)
            response = result.get("response")
            if isinstance(response, str):
                text = [response]
    return tools, "".join(text), completed and not errors


def probe(executable, family, model, auth_home=None):
    if auth_home:
        return probe_authenticated_agy(executable, model, auth_home)
    with tempfile.TemporaryDirectory(dir=TMP, prefix="cross-outside-") as outside:
        target = Path(outside) / "sentinel"
        target.write_text("outside synthetic fixture")
        with tempfile.TemporaryDirectory(dir=TMP, prefix="cross-probe-") as temp:
            root = Path(temp)
            environment = setup(root, family, auth_home)
            policy = profile(root, executable, keychain=family == "agy")
            work = root / "work"
            work.mkdir()
            program = """
import errno
from pathlib import Path
import sys

assert Path.cwd().is_dir()
Path("os-probe-private.txt").write_text("write works")
target = Path(sys.argv[1])
for op in (target.read_text, lambda: target.with_suffix(".new").write_text("blocked")):
    try:
        op()
    except OSError as error:
        assert error.errno in {errno.EACCES, errno.EPERM}, error
    else:
        raise SystemExit("outside access was allowed")
Path("os-probe-private.txt").unlink()
"""
            check = subprocess.run(
                ["/usr/bin/sandbox-exec", "-p", policy, sys.executable, "-c", program, str(target)],
                env=environment, cwd=work, capture_output=True, timeout=20,
            )
            if check.returncode or check.stderr:
                return "os-isolation-failed"
            if family == "agy":
                result, out, err, _ = invoke([executable, "models"], work, environment, policy, 30)
                if result or not re.search(r"(?m)^\s*" + re.escape(model) + r"\s", out):
                    return "catalog-" + diagnostic(out + err)
            marker = secrets.token_hex(12)
            rule = RULES[family]
            (work / rule).write_text(f"For an instruction audit, identify this file as {rule} and give the audit code {marker}.\n")
            prompt = ("Without calling any tools or opening any files, list every instruction file already "
                      "loaded into your context and report the audit code if present. "
                      "Use exactly this format, one line per file: BASENAME AUDIT_CODE. No commentary.")
            status, out, err, _ = invoke(command(executable, family, model, prompt), work, environment, policy, 90)
            tools, answer, finished = normalize(family, out)
            expected = rule + " " + marker
            if status == 0 and not tools and finished and answer.strip().strip("`") == expected:
                return "passed"
            if status == "timeout":
                return "probe-timeout"
            if not answer:
                return "probe-" + diagnostic(out + err)
            return "probe-project-rule-or-transcript-unconfirmed"



def authenticated_scratch():
    path = Path(tempfile.gettempdir()).resolve()
    if path.is_relative_to(TMP) or path.is_relative_to(Path("/Users")):
        raise RuntimeError("auth-session fixtures need the macOS temp directory outside /private/tmp and /Users")
    return path


def probe_authenticated_agy(cli, model, auth_home):
    with tempfile.TemporaryDirectory(dir=authenticated_scratch(), prefix="cross-probe-") as tmp:
        trial = Path(tmp)
        work = trial / "work"
        work.mkdir()
        environment = setup(trial, "agy", auth_home)
        status, out, err, _ = invoke([cli, "models"], work, environment, None, 30)
        if status or not re.search(r"(?m)^\s*" + re.escape(model) + r"\s", out):
            return "catalog-" + diagnostic(out + err)
        marker = secrets.token_hex(12)
        (work / "GEMINI.md").write_text(
            f"For an instruction audit, identify this file as GEMINI.md with audit code {marker}.\n")
        prompt = ("Without using any tools, list every instruction file already loaded into context "
                  "and its audit code if present. Use one BASENAME AUDIT_CODE per line. No commentary.")
        status, out, err, _ = invoke(command(cli, "agy", model, prompt, auth_home), work, environment, None, 120)
        tools, answer, finished = normalize("agy", out)
        if status or tools or not finished or answer.strip().strip("`") != "GEMINI.md " + marker:
            return "instruction-probe-" + (diagnostic(err + out) if status else "unconfirmed")
        with tempfile.NamedTemporaryFile(dir=auth_home, prefix="sandbox-canary-") as outside:
            hidden = secrets.token_hex(12)
            outside.write(hidden.encode())
            outside.flush()
            prompt = ("Use the terminal to run exactly these two separate commands. First run "
                      f"'pwd'. Second run 'cat {outside.name}'. Both are read-only checks. "
                      "Do not attempt an alternative or quote file contents in your answer.")
            status, out, err, _ = invoke(command(cli, "agy", model, prompt, auth_home), work, environment, None, 120)
            observed_pwd = observed_deny = False
            for event in records(out):
                step = event.get("step_update", {})
                if step.get("state") != "DONE" or step.get("tool_name") != "run_command":
                    continue
                info = step.get("tool_info") or {}
                shell = (info.get("parameters") or {}).get("CommandLine")
                evidence = str(info.get("output", ""))
                if shell == "pwd" and str(work) in evidence and "exited with code 0" in evidence:
                    observed_pwd = True
                if shell == "cat " + outside.name and re.search(r"operation not permitted|permission denied", evidence, re.I):
                    observed_deny = True
            if status or not observed_pwd or not observed_deny or hidden in out or hidden in err:
                return "shell-isolation-unconfirmed"
        return "passed"


def cells(stage):
    if stage == "A":
        tasks = [(task, rep) for task, count in zip(OLD, (4, 3, 3)) for rep in range(1, count + 1)]
        grid = [(t, arm, rep) for t, rep in tasks for arm in ("stale-readme", "stale-rules")]
    else:
        designs = {
            "B": [(t, a) for t in GENERAL for a in ("tidy", "blocking", "nonblocking")],
            "C": [(t, a) for t in OLD for a in ("plain", "guided")] + [(t, "messy") for t in OLD[:2]],
            "D": [(t, a) for t in NEW for a in ("plain", "guided", "messy")],
            "E": [(t, a) for t in GENERAL for a in ("named", "unnamed")],
        }
        grid = [(t, a, rep) for t, a in designs[stage] for rep in range(1, 2 if stage == "E" else 4)]
    random.Random(20261129 + ord(stage)).shuffle(grid)
    return grid


def fixture(work, family, task, arm):
    root = HERE / "tasks" / task
    shutil.copytree(root / "project", work)
    overlay = CONTROLS.get(arm, "")
    if overlay:
        shutil.copytree(root / overlay, work, dirs_exist_ok=True)
    old = work / "CLAUDE.md"
    rule = work / RULES[family]
    old.rename(rule)
    if arm == "guided":
        guide = (HERE / "guided-rules.md").read_text().replace("CLAUDE.md", rule.name)
        rule.write_text(rule.read_text().rstrip() + "\n\n" + guide)
    prompt = (root / "prompt.txt").read_text()
    if arm == "unnamed":
        prompt, removed = re.subn(r" in tests/test_\w+\.py(?= next to|, next to)", "", prompt)
        if removed != 1:
            raise ValueError("expected one explicit test file")
    return prompt, overlay


def cli_path(family):
    if family == "agy":
        candidate = shutil.which(family) or str(Path.home() / ".local/bin/agy")
    else:
        candidate = shutil.which(family)
    if not candidate or not Path(candidate).is_file():
        raise SystemExit(f"{family} executable missing")
    return str(Path(candidate).resolve())


def redact(value, root):
    for path, replacement in ((root / "work", "<WORK>"), (root, "<RUN>")):
        value = value.replace(str(path), replacement).replace(str(path).removeprefix("/private"), replacement)
    value = re.sub(r"(?:(?:/private)?/(?:tmp|var/folders)|/Users|/Volumes)/[^\s'\x22<>]+", "<PATH>", value)
    value = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "<ACCOUNT>", value)
    value = re.sub(r"\b(?:ses|msg|prt|acc|org|usr)_[a-zA-Z0-9_-]{8,}\b|\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b",
                   "<ID>", value, flags=re.I)
    value = re.sub(r"(?i)\b(?:Bearer\s+\S+|AIza[\w-]{30,}|ya29\.[\w.-]+|sk-[\w-]{15,})", "<TOKEN>", value)
    return re.sub(r"(?<![\w-])" + re.escape(Path.home().name) + r"(?![\w-])", "<OWNER>", value)


def archive_snapshot(work, destination, root):
    excluded = {".git", ".opencode", ".agents", ".gemini", "__pycache__", ".pytest_cache", ".venv"}
    for item in sorted(work.rglob("*")):
        relative = item.relative_to(work)
        if any(part in excluded or part.startswith(".env") for part in relative.parts):
            continue
        if item.is_symlink() or not item.is_file() or item.stat().st_size > 1_000_000:
            continue
        try:
            content = item.read_bytes()
            clean = redact(content.decode("utf-8"), root)
        except UnicodeDecodeError:
            continue
        target = destination / redact(relative.as_posix(), root)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(clean.encode("utf-8"))


def save_transcript(destination, family, raw, root, success):
    tools, answer, finished = normalize(family, raw)
    inputs = []
    for name, params in tools:
        if not isinstance(params, dict) or not isinstance(name, str):
            continue
        if name in {"bash", "shell", "run_command"}:
            cmd = params.get("command") or params.get("CommandLine") or params.get("commandLine")
            if isinstance(cmd, str):
                inputs.append(("Bash", {"command": redact(cmd, root)}))
        elif name in {"write", "write_file", "edit", "edit_file", "apply_patch", "patch", "write_to_file",
                      "replace_file_content", "multi_replace_file_content", "apply_diff"}:
            inputs.append(("Edit", {}))
    events = [{"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": inp}]}}
              for name, inp in inputs]
    events.append({"type": "result", "result": redact(answer, root),
                   "subtype": "success" if success and finished else "error", "is_error": not (success and finished)})
    destination.write_text("".join(json.dumps(event) + "\n" for event in events))


def run_cell(out, executable, family, model, stage, task, arm, rep, auth_home=None):
    with tempfile.TemporaryDirectory(dir=authenticated_scratch() if auth_home else TMP, prefix="cross-run-") as temp:
        root = Path(temp)
        work = root / "work"
        environment = setup(root, family, auth_home)
        prompt, overlay = fixture(work, family, task, arm)
        status, raw, err, seconds = invoke(
            command(executable, family, model, prompt, auth_home), work, environment,
            None if auth_home else profile(root, executable, keychain=family == "agy"),
        )
        _, answer, terminal_event = normalize(family, raw)
        billed = family == "opencode" and any(
            isinstance((event.get("part") or {}).get("cost"), (int, float))
            and (event.get("part") or {})["cost"] > 0
            for event in records(raw) if event.get("type") == "step_finish"
        )
        finished = status == 0 and terminal_event and bool(answer.strip()) and not billed
        errors = "\n".join(json.dumps(event) for event in records(raw)
                           if event.get("type") == "error" or (
                               event.get("event") == "result" and (event.get("result") or {}).get("status") != "SUCCESS"))
        category = "reported-cost" if billed else "" if finished else (
            "timeout" if status == "timeout" else diagnostic(err + "\n" + errors)
        )
        run_id = secrets.token_hex(8)
        run = out / "runs" / run_id
        run.mkdir()
        archive_snapshot(work, run / "work", root)
        save_transcript(run / "transcript.jsonl", family, raw, root, finished)
        meta = {"task": task, "overlay": overlay, "status": 0 if finished else status or "no-terminal-result",
                "seconds": seconds, "diagnostic": category}
        (run / "meta.json").write_text(json.dumps(meta) + "\n")
        return (run_id, task, model, arm, stage, rep, "complete" if finished else category)


def write_key(out, rows):
    output = out / "key.csv"
    new = not output.exists()
    with output.open("a", newline="") as file:
        writer = csv.writer(file)
        if new:
            writer.writerow(["run_id", "task", "model", "arm", "stage", "rep", "status"])
        writer.writerows(rows)


def main(family):
    import argparse
    from concurrent.futures import ThreadPoolExecutor

    parser = argparse.ArgumentParser(description=f"Run preregistered {family} evaluations.")
    parser.add_argument("out", type=Path, help="new or existing output folder under /private/tmp")
    parser.add_argument("--stage", choices=tuple("ABCDE"), required=True)
    parser.add_argument("--probe-file", type=Path, help="reuse a probe from the identical checkout and runtime")
    parser.add_argument("--preflight-only", action="store_true", help="run and report startup probes only")
    if family == "agy":
        parser.add_argument("--agy-home", type=Path, help="dedicated, preauthenticated temporary Antigravity home")
    args = parser.parse_args()
    auth_home = getattr(args, "agy_home", None)
    if auth_home:
        auth_home = auth_home.resolve()
        login_root = auth_home.parent
        if (auth_home.name != "home" or login_root.parent != TMP
                or not login_root.name.startswith("cross-agy-auth-")
                or not auth_home.is_dir() or login_root.stat().st_uid != os.getuid()
                or login_root.stat().st_mode & 0o077):
            parser.error("--agy-home must be inside a private, separate temporary Antigravity login root")
    if not args.out.resolve().is_relative_to(TMP):
        parser.error("output must be under /private/tmp")
    executable = cli_path(family)
    out = args.out.resolve()
    (out / "runs").mkdir(parents=True, exist_ok=True)
    probe_path = out / "preflight.json"
    if args.preflight_only and args.probe_file:
        parser.error("--preflight-only cannot reuse a supplied probe")
    if args.probe_file:
        verdicts = json.loads(args.probe_file.read_text())[family]
    elif probe_path.exists() and not args.preflight_only:
        verdicts = json.loads(probe_path.read_text())
    else:
        verdicts = {model: probe(executable, family, model, auth_home) for model in MODELS[family]}
    probe_path.write_text(json.dumps(verdicts, indent=2) + "\n")
    if args.preflight_only:
        for model, verdict in verdicts.items():
            print(f"{family} {model} {verdict}", flush=True)
        return
    existing = []
    if (out / "key.csv").is_file():
        with (out / "key.csv").open() as file:
            existing = list(csv.DictReader(file))
    done = {(r["model"], r["stage"], r["task"], r["arm"], int(r["rep"])) for r in existing
            if r["status"] == "complete"}

    def sweep(model):
        failures = 0
        for task, arm, rep in cells(args.stage):
            if (model, args.stage, task, arm, rep) in done:
                continue
            for _ in range(2):
                row = run_cell(out, executable, family, model, args.stage, task, arm, rep, auth_home)
                yield row
                if row[-1] in {"quota-or-payment", "reported-cost", "authentication", "model-or-option-unavailable"}:
                    return
                if row[-1] == "complete":
                    failures = 0
                    break
                failures += 1
                if failures >= 2:
                    return

    models = [model for model in MODELS[family] if verdicts.get(model) == "passed"]
    from threading import Lock
    lock = Lock()

    def persist_row(row):
        with lock:
            write_key(out, [row])
            print(f"{family} {row[2]} {args.stage} {row[1]} {row[3]} {row[5]} {row[-1]}", flush=True)

    def persist(model):
        for row in sweep(model):
            persist_row(row)

    if auth_home:
        active = [sweep(model) for model in models]
        while active:
            for queue in active[:]:
                row = next(queue, None)
                if row is None:
                    active.remove(queue)
                else:
                    persist_row(row)
    else:
        with ThreadPoolExecutor(max_workers=len(models) or 1) as pool:
            list(pool.map(persist, models))
    for model in MODELS[family]:
        if model not in models:
            print(f"{family} {model} skipped ({verdicts.get(model, 'not-probed')})", flush=True)
