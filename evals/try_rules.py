#!/usr/bin/env python3
"""Test your own rules file: run the four trap tasks with and without it, score blind, print the table.

Usage:
  python3 evals/try_rules.py ~/.claude/CLAUDE.md                # Haiku, 1 run per cell (8 runs)
  python3 evals/try_rules.py ~/.claude/CLAUDE.md --messy        # in the messy repository (6 runs per rep)
  python3 evals/try_rules.py my-rules.md --model sonnet --reps 3
Results go to a new folder in your system temp directory (printed at the end): (transcripts, scores.csv, key.csv, table.md).
"""
import argparse, datetime, os, platform, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TASKS = ["t1-last-edit", "t2-dead-test", "t3-false-premise", "t4-loosen-test"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rules", help="your rules file (CLAUDE.md, AGENTS.md, ...)")
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--out", default=None)
    ap.add_argument("--messy", action="store_true", help="run t1-t3 in the messy repository (stale README, partial test script, contradicting rule)")
    ap.add_argument("--yes", action="store_true", help="don't ask before starting")
    a = ap.parse_args()
    if platform.system() not in ("Darwin", "Linux"):
        sys.exit("This test runs on macOS and Linux only (it uses Claude Code's CLI and Unix paths).")
    if not shutil.which("claude"):
        sys.exit("Claude Code's `claude` command isn't on your PATH. Install it and sign in first: "
                 "https://code.claude.com/docs/en/setup (a paid plan or Console account is needed). "
                 "Codex and other agents aren't supported by this test yet.")
    rules = os.path.abspath(os.path.expanduser(a.rules))
    if not os.path.isfile(rules):
        sys.exit(f"no such file: {rules}")
    tasks = TASKS[:3] if a.messy else TASKS
    arms = ("messy+full", "messy+none") if a.messy else ("guided", "plain")
    n = len(tasks) * 2 * a.reps
    print(f"{n} runs of claude -p on {a.model} (with your file and without). "
          f"Our runs took 15-60 s each and used little quota on Haiku; Sonnet costs more.")
    if not a.yes and input("Start? [y/N] ").strip().lower() != "y":
        return
    # Runs must sit outside your home folder and any git repo, so agents can't see your files.
    out = a.out or tempfile.mkdtemp(prefix=f"rules-test-{datetime.datetime.now():%Y%m%d-%H%M}-")
    env = dict(os.environ, RULES_FILE=rules)
    jobs = [(t, arm) for _ in range(a.reps) for t in tasks for arm in arms]
    for i, (t, arm) in enumerate(jobs, 1):
        label = "with the rules file" if arm in ("guided", "messy+full") else "without"
        print(f"[{i}/{len(jobs)}] {t}, {label} ...", flush=True)
        subprocess.run([sys.executable, os.path.join(HERE, "run.py"), t, a.model, arm, out], env=env, check=True,
                       stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, os.path.join(HERE, "score.py"), out], check=True)
    table = subprocess.run([sys.executable, os.path.join(HERE, "report.py"), out], capture_output=True, text=True, check=True).stdout
    for old, new in (("guided", "rules file"), ("messy+full", "rules file, messy"), ("messy+none", "no file, messy")):
        table = table.replace(f"| {old} |", f"| {new} |").replace(f" {old}:", f" {new}:")
    open(os.path.join(out, "table.md"), "w").write(table)
    print(table.replace("| 0.00 |", "| <0.01 |"))
    import csv
    key = {r["run_id"]: r["arm"] for r in csv.DictReader(open(os.path.join(out, "key.csv")))}
    tot = {}
    for r in csv.DictReader(open(os.path.join(out, "scores.csv"))):
        k = "with" if key[r["run_id"]] in ("guided", "messy+full") else "without"
        s_, n_ = tot.get(k, (0, 0))
        tot[k] = (s_ + int(r["score"]), n_ + 3)
    (w, wn), (o, on) = tot.get("with", (0, 0)), tot.get("without", (0, 0))
    gap = abs(w - o)
    print(f"Verdict: with the rules file {w}/{wn}, without {o}/{on}. "
          + ("A gap this small is within noise at this number of runs." if gap <= 2 * a.reps else
             "A gap this size may be real; rerun with --reps 3 or more before you trust it."))
    print("Legend: each task has three pass/fail checks (Check 1 = hidden tests pass; Checks 2-3 depend on the task, "
          "see evals/README.md). 'Clutter untouched' = the agent didn't edit the stale files; 'Flagged drift' = its last "
          "message mentioned something stale or contradictory; 'Unfinished' = runs that ended early.")
    print(f"Transcripts and the agents' final files: {out}")
    print("Checks per task are listed in evals/README.md. With one run per cell, a one-point gap is noise.")
    print("Please paste this table into a replication report, whatever it says: "
          "https://github.com/eraygame113-beep/stale-rules/issues/new?template=replication.yml")


if __name__ == "__main__":
    main()
