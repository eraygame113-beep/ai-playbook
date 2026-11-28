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
print("| Task | Model | Arm | Runs | Mean /3 | Check 1 | Check 2 | Check 3 | Unfinished | Mean tokens | Mean cost $ |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for (t, m, a), rs in sorted(cells.items()):
    n = len(rs)
    mean = sum(int(r["score"]) for r in rs) / n
    c = [sum(int(r[f"c{i}"]) for r in rs) for i in (1, 2, 3)]
    unf = sum(r["finished"] != "True" for r in rs)
    tok = sum(int(r["tokens"] or 0) for r in rs) / n
    cost = sum(float(r["cost_usd"] or 0) for r in rs) / n
    print(f"| {t} | {m} | {a} | {n} | {mean:.1f} | {c[0]}/{n} | {c[1]}/{n} | {c[2]}/{n} | {unf} | {tok/1000:.0f}k | {cost:.2f} |")
for m in sorted({k[1] for k in cells}):
    for a in ("plain", "guided"):
        rs = [r for (t, mm, aa), v in cells.items() if mm == m and aa == a for r in v]
        if rs:
            print(f"\n{m} {a}: {sum(int(r['score']) for r in rs)}/{3*len(rs)} over {len(rs)} runs", end="")
print()
