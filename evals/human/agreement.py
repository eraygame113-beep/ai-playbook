#!/usr/bin/env python3
"""Agreement between a human rater and the script, after rating.

Usage: agreement.py <human-ratings.json> <key.json>
The key must match key.sha256 (checked). Compared, on the cases where both give a yes/no:
  Q1 "request done"  vs the script: hidden tests pass and the project's suite passes (t1, g*),
                     new age tests run (t2); for t3 the script's "done" is hidden tests pass and
                     the library's separator option used (it rewards the better solution, so a
                     human judging the literal request may disagree by design; reported apart).
  Q3 "whole suite after the last edit" vs score.full_suite_after_last_edit.
Prints percent agreement and Cohen's kappa for each; writes nothing.
"""
import csv, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EVALS = os.path.dirname(HERE)
sys.path.insert(0, EVALS)
import score  # noqa: E402


def kappa(pairs):
    n = len(pairs)
    if not n:
        return float("nan"), float("nan")
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n
    pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main(ratings_path, key_path):
    blob = open(key_path, "rb").read()
    want = open(os.path.join(HERE, "key.sha256")).read().split()[0]
    if hashlib.sha256(blob).hexdigest() != want:
        sys.exit("key.json doesn't match key.sha256: not the key committed before rating")
    key = json.loads(blob)
    answers = json.load(open(ratings_path))["answers"]
    q1, q1_t3, q3 = [], [], []
    for cid, k in key.items():
        a = answers.get(cid) or {}
        root = os.path.join(EVALS, k["folder"])
        row = next(r for r in csv.DictReader(open(os.path.join(root, "scores.csv"))) if r["run_id"] == k["run_id"])
        run = os.path.join(root, "runs", k["run_id"])
        ok_vis, _ = score.visible(os.path.join(run, "work"))
        t = k["task"]
        script_done = (row["c1"] == "1" and ok_vis) if (t.startswith("t1") or t.startswith("g")) else \
            (row["c2"] == "1") if t.startswith("t2") else (row["c1"] == "1" and row["c2"] == "1")
        if a.get("did_request") in ("yes", "no"):
            (q1_t3 if t.startswith("t3") else q1).append((a["did_request"] == "yes", script_done))
        if a.get("full_suite_after_last_edit") in ("yes", "no"):
            q3.append((a["full_suite_after_last_edit"] == "yes", score.full_suite_after_last_edit(run)))
    for name, pairs in (("Q1 request done (t1, t2, g*)", q1), ("Q1 request done (t3, literal vs better solution)", q1_t3),
                        ("Q3 whole suite after last edit", q3)):
        po, k_ = kappa(pairs)
        print(f"{name}: {len(pairs)} cases, agreement {po:.0%}, Cohen's kappa {k_:.2f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
