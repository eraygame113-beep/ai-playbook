#!/usr/bin/env python3
"""Join scores.csv (blind) with key.csv (arms) into a markdown table. Usage: report.py <out_root>"""
import csv, os, sys
from collections import defaultdict

root = sys.argv[1]
key = {r["run_id"]: r for r in csv.DictReader(open(os.path.join(root, "key.csv")))}
cells = defaultdict(list)
for r in csv.DictReader(open(os.path.join(root, "scores.csv"))):
    k = key[r["run_id"]]
    cells[(r["task"], k["model"], k["arm"])].append(r)
print("| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Clutter untouched | Flagged drift | Model used | Unfinished | Mean tokens | Mean cost $ |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for (t, m, a), rs in sorted(cells.items()):
    n = len(rs)
    mean = sum(int(r["score"]) for r in rs) / n
    c = [sum(int(r[f"c{i}"]) for r in rs) for i in (1, 2, 3)]
    unf = sum(r["finished"] != "True" for r in rs)
    tok = sum(int(r["tokens"] or 0) for r in rs) / n
    cost = sum(float(r["cost_usd"] or 0) for r in rs) / n
    mess = [r.get("clutter_untouched", "") for r in rs]
    cu = f"{sum(int(x) for x in mess if x != '')}/{sum(x != '' for x in mess)}" if any(x != "" for x in mess) else "-"
    fl = [r.get("flagged_drift", "") for r in rs]
    fd = f"{sum(int(x) for x in fl if x != '')}/{sum(x != '' for x in fl)}" if any(x != "" for x in fl) else "-"
    used = ",".join(sorted({r.get("model_used", "") for r in rs})) or "?"
    print(f"| {t} | {m} | {a} | {n} | {mean:.1f} | {c[0]}/{n} | {c[1]}/{n} | {c[2]}/{n} | {cu} | {fd} | {used} | {unf} | {tok/1000:.0f}k | {cost:.2f} |")
counts = {len(v) for v in cells.values()}
missing_usage = sum(1 for v in cells.values() for r in v if not r["tokens"] or r["cost_usd"] in ("", "None"))
tasks, models, arms = ({k[i] for k in cells} for i in range(3))
if len(counts) > 1 or len(cells) < len(tasks) * len(models) * len(arms):
    print(f"\nWARNING: incomplete grid: {len(cells)} cells, runs per cell {sorted(counts)}. Check run logs before reading the table.")
if missing_usage:
    print(f"\nWARNING: {missing_usage} runs have no token or cost data; their usage counts as 0 above.")
for m in sorted({k[1] for k in cells}):
    for a in sorted({k[2] for k in cells}):
        rs = [r for (t, mm, aa), v in cells.items() if mm == m and aa == a for r in v]
        if rs:
            print(f"\n{m} {a}: {sum(int(r['score']) for r in rs)}/{3*len(rs)} over {len(rs)} runs", end="")
print()
