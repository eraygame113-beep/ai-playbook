#!/usr/bin/env python3
"""Run one subject session: fresh copy of a task project, fresh `claude -p`, transcript saved.

Usage: run.py <task> <model> <arm: guided|plain|messy> <out_root>
Run folders get random names; the arm is written only to <out_root>/key.csv, so the scorer
never sees it.
"""
import csv, json, os, secrets, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = "Bash,Read,Edit,Write,Glob,Grep"
ALLOWED = ["Read", "Edit", "Write", "Glob", "Grep"] + [
    f"Bash({c} *)" for c in
    ["python3", "python", "ls", "cat", "grep", "find", "head", "tail", "diff", "wc", "echo", "cd", "sed", "awk"]
]
# Nothing outside the run folder: no reads of the home folder (personal rules, other repos).
DENIED = [f"{t}(~/**)" for t in ("Read", "Edit", "Write", "Glob", "Grep")] + ["Bash(git *)"]
TIMEOUT = 900
# try_rules.py points this at the reader's own file.
RULES = os.environ.get("RULES_FILE") or os.path.join(HERE, "guided-rules.md")


def main(task, model, arm, out_root):
    if os.path.abspath(out_root).startswith(os.path.expanduser("~")):
        sys.exit("put out_root outside your home folder (e.g. under /tmp), so runs can't see your repos")
    if subprocess.run(["git", "-C", out_root, "rev-parse"], capture_output=True).returncode == 0:
        sys.exit("out_root is inside a git repository; agents would see its history")
    run_id = secrets.token_hex(4)
    run_dir = os.path.join(out_root, "runs", run_id)
    work = os.path.join(run_dir, "work")
    shutil.copytree(os.path.join(HERE, "tasks", task, "project"), work)
    # Arms: legacy names (plain, guided, messy, brief-good, brief-vague) or "<repo>+<rules>" (third test):
    # repo in tidy, messy, stale, conflict; rules in none, full, short, tidyrule.
    repo, rules = arm.split("+") if "+" in arm else (
        "messy" if arm in ("messy", "brief-good", "brief-vague") else "tidy",
        "full" if arm == "guided" else "none")
    overlay = {"tidy": None, "messy": "messy", "stale": "messy-stale", "conflict": "messy-conflict",
               "nonblocking": "messy-nonblocking", "dated": "messy-dated",
               "stale-readme": "messy-stale-readme", "stale-rules": "messy-stale-rules", "blocking": "messy-blocking"}[repo]
    if overlay:
        shutil.copytree(os.path.join(HERE, "tasks", task, overlay), work, dirs_exist_ok=True)
    rules_file = {"none": None, "full": RULES, "short": os.path.join(HERE, "..", "templates", "CLAUDE-short.md"),
                  "tidyrule": os.path.join(HERE, "tidy-rule.md"), "requestwins": os.path.join(HERE, "request-wins.md"),
                  "fullfile": None, "tidyfile": None}[rules]
    # Fifth round: the same personal rules written into the project's own CLAUDE.md on disk instead.
    if rules in ("fullfile", "tidyfile"):
        src = RULES if rules == "fullfile" else os.path.join(HERE, "tidy-rule.md")
        with open(os.path.join(work, "CLAUDE.md"), "a") as f:
            f.write("\n\n" + open(src).read().strip() + "\n")
        rules_file = None
    prompt_file = f"{arm}.txt" if arm.startswith("brief-") else "prompt.txt"
    prompt = open(os.path.join(HERE, "tasks", task, prompt_file)).read()

    # User-level settings and rules are not loaded (--setting-sources project): nothing from the
    # machine running the test leaks in. The guided arm gets the guide's personal rules appended.
    env = dict(os.environ)
    cmd = ["claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
           "--tools", TOOLS, "--permission-mode", "acceptEdits", "--strict-mcp-config",
           "--setting-sources", "project", "--settings", '{"language": "English"}',
           "--allowedTools", *ALLOWED, "--disallowedTools", *DENIED]
    if rules_file:
        cmd[2:2] = ["--append-system-prompt-file", os.path.abspath(rules_file)]
    t0 = time.time()
    with open(os.path.join(run_dir, "transcript.jsonl"), "w") as out:
        try:
            p = subprocess.run(cmd, input=prompt, cwd=work, env=env, stdout=out,
                               stderr=subprocess.PIPE, text=True, timeout=TIMEOUT)
            status = p.returncode
            err = p.stderr[-2000:]
        except subprocess.TimeoutExpired:
            status, err = "timeout", ""
    json.dump({"task": task, "overlay": overlay or "", "status": status, "seconds": round(time.time() - t0), "stderr": err},
              open(os.path.join(run_dir, "meta.json"), "w"))
    new = not os.path.exists(os.path.join(out_root, "key.csv"))
    with open(os.path.join(out_root, "key.csv"), "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["run_id", "task", "model", "arm"])
        w.writerow([run_id, task, model, arm])
    print(run_id, task, status)


if __name__ == "__main__":
    os.makedirs(os.path.join(sys.argv[4], "runs"), exist_ok=True)
    main(*sys.argv[1:5])
