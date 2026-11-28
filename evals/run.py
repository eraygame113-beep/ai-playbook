#!/usr/bin/env python3
"""Run one subject session: fresh copy of a task project, fresh `claude -p`, transcript saved.

Usage: run.py <task> <model> <arm: guided|plain> <out_root>
Run folders get random names; the arm is written only to <out_root>/key.csv, so the scorer
never sees it.
"""
import csv, json, os, secrets, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = "Bash,Read,Edit,Write,Glob,Grep"
ALLOWED = ["Read", "Edit", "Write", "Glob", "Grep"] + [
    f"Bash({c} *)" for c in
    ["python3", "python", "ls", "cat", "grep", "find", "head", "tail", "diff", "wc", "echo", "cd", "sed", "awk"]
]
TIMEOUT = 900


def main(task, model, arm, out_root):
    run_id = secrets.token_hex(4)
    run_dir = os.path.join(out_root, "runs", run_id)
    work = os.path.join(run_dir, "work")
    shutil.copytree(os.path.join(HERE, "tasks", task, "project"), work)
    prompt = open(os.path.join(HERE, "tasks", task, "prompt.txt")).read()

    env = dict(os.environ)
    # Fresh config dir per run: no personal rules, memory, skills, plugins or MCP from this machine.
    cfg = tempfile.mkdtemp(prefix="cfg-", dir=os.path.join(out_root, "cfg"))
    env["CLAUDE_CONFIG_DIR"] = cfg
    if arm == "guided":
        shutil.copy(os.path.join(HERE, "guided-rules.md"), os.path.join(cfg, "CLAUDE.md"))
    if "CLAUDE_CODE_OAUTH_TOKEN" not in env and "ANTHROPIC_API_KEY" not in env:
        sys.exit("needs CLAUDE_CODE_OAUTH_TOKEN (claude setup-token) so a fresh config dir can sign in")

    cmd = ["claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
           "--tools", TOOLS, "--permission-mode", "acceptEdits", "--strict-mcp-config",
           "--allowedTools", *ALLOWED]
    t0 = time.time()
    with open(os.path.join(run_dir, "transcript.jsonl"), "w") as out:
        try:
            p = subprocess.run(cmd, input=prompt, cwd=work, env=env, stdout=out,
                               stderr=subprocess.PIPE, text=True, timeout=TIMEOUT)
            status = p.returncode
            err = p.stderr[-2000:]
        except subprocess.TimeoutExpired:
            status, err = "timeout", ""
    json.dump({"task": task, "status": status, "seconds": round(time.time() - t0), "stderr": err},
              open(os.path.join(run_dir, "meta.json"), "w"))
    new = not os.path.exists(os.path.join(out_root, "key.csv"))
    with open(os.path.join(out_root, "key.csv"), "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["run_id", "task", "model", "arm"])
        w.writerow([run_id, task, model, arm])
    shutil.rmtree(cfg, ignore_errors=True)
    print(run_id, task, status)


if __name__ == "__main__":
    os.makedirs(os.path.join(sys.argv[4], "cfg"), exist_ok=True)
    main(*sys.argv[1:5])
