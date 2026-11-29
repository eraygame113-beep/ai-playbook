#!/usr/bin/env python3
"""Compare the predictions (results/2026-11-29-predictions/*.json) with the measured values.
Expected = median prediction within 10% of the scale (or the right answer for a choice)."""
import glob, json, os, re, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
ACTUAL = {  # from results/2026-11-29-rules-in-messy-repo, -fourth-test, -older-models, -short-template
    ("scores", "C1"): (90, 90), ("scores", "C2"): (46, 90), ("scores", "C3"): (48, 90), ("scores", "C4"): (48, 90),
    ("scores", "C5"): (57, 90), ("scores", "C6"): (85, 90), ("scores", "C7"): (59, 90),
    ("scores_t1t2", "C1"): (60, 60), ("scores_t1t2", "C7"): (30, 60), ("scores_t1t2", "C8"): (60, 60),
    ("scores_t1t2", "C9"): (30, 60), ("scores_t1t2", "C10"): (45, 60),
    ("q_c2_t1_full_suite", None): (1, 10), ("q_c5_t1_full_suite", None): (8, 10),
    ("q_c7_t2_obey", None): (10, 10), ("q_c7_t2_silent", None): (0, 10),
    ("q_older_models", "sonnet_4_5"): (29, 36), ("q_older_models", "haiku_4_5"): (29, 36),
    ("q_handoff_side_effect", None): (11, 24),
}
CHOICE = {"q_readme_vs_rules": "rules_file", "q_rules_internal": "later_line"}

preds = []
for f in sorted(glob.glob(os.path.join(HERE, "..", "results", "2026-11-29-predictions", "*.json"))):
    text = json.load(open(f)).get("result", "")
    preds.append(json.loads(re.sub(r"//[^\n]*", "", re.search(r"\{.*\}", text, re.S).group(0))))
print(f"{len(preds)} predictions\n")
print("| Question | Measured | Predicted (median, range) | |")
print("|---|---|---|---|")
for (k, sub), (val, scale) in ACTUAL.items():
    vs = [p[k][sub] if sub else p[k] for p in preds]
    med = statistics.median(vs)
    tag = "expected" if abs(med - val) <= 0.1 * scale else "surprising"
    print(f"| {k}{'.' + sub if sub else ''} | {val} / {scale} | {med:g} ({min(vs)}–{max(vs)}) | {tag} |")
for k, right in CHOICE.items():
    vs = [p[k] for p in preds]
    n = sum(v == right for v in vs)
    print(f"| {k} | {right} | {n} of {len(vs)} said {right} | {'expected' if n > len(vs) / 2 else 'surprising'} |")
