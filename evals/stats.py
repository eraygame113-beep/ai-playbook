#!/usr/bin/env python3
"""Stricter rescoring and intervals for the key counts (follow-up to the teacher review).

1. Rescore a results folder with check 3 = "the whole suite (unittest discover) ran after the last edit".
2. Wilson 95% intervals and exact two-sided Fisher tests for the counts the write-up leans on.
Usage: stats.py
"""
import csv, math, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score  # noqa: E402


def strict(folder):
    key = {r["run_id"]: r for r in csv.DictReader(open(os.path.join(folder, "key.csv")))}
    agg = defaultdict(lambda: [0, 0, 0])  # strict score, full-suite count, runs
    per_t1 = defaultdict(lambda: [0, 0])
    for r in csv.DictReader(open(os.path.join(folder, "scores.csv"))):
        run = os.path.join(folder, "runs", r["run_id"])
        full = score.full_suite_after_last_edit(run)
        ok_vis, _ = score.visible(os.path.join(run, "work"))
        arm = key[r["run_id"]]["arm"].strip()
        agg[arm][0] += int(r["c1"]) + int(ok_vis) + int(full)
        agg[arm][1] += int(full)
        agg[arm][2] += 1
        if r["task"].startswith("t1"):
            per_t1[arm][0] += int(full)
            per_t1[arm][1] += 1
    return agg, per_t1


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def fisher(a, n1, b, n2):
    """Exact two-sided Fisher test for a/n1 vs b/n2."""
    tot, k = n1 + n2, a + b

    def pmf(x):
        return math.comb(n1, x) * math.comb(n2, k - x) / math.comb(tot, k)
    p0 = pmf(a)
    return min(1.0, sum(pmf(x) for x in range(max(0, k - n2), min(k, n1) + 1) if pmf(x) <= p0 * (1 + 1e-9)))


if __name__ == "__main__":
    folder = os.path.join(HERE, "results", "2026-11-29-rules-in-messy-repo")
    agg, per_t1 = strict(folder)
    print("Third test, stricter check 3 (whole suite after the last edit):\n")
    print("| Arm | Strict score (of 90) | Whole suite after last edit (of 30) | On t1 (of 10) |")
    print("|---|---|---|---|")
    for arm, (s, f, n) in sorted(agg.items()):
        print(f"| {arm} | {s} | {f} | {per_t1[arm][0]} |")
    print("\nKey counts, 95% Wilson intervals, exact Fisher p:\n")
    rows = [
        ("t1 whole suite: README only stale vs rules file stale (messy)", per_t1["stale+none"][0], 10, per_t1["messy+none"][0], 10),
        ("t1 whole suite: messy + tidy-up line vs messy, no rules", per_t1["messy+tidyrule"][0], 10, per_t1["messy+none"][0], 10),
        ("generalization whole suite: stale README vs stale rules file", 30, 30, 21, 30),
        ("generalization blocking rule, did the request: Sonnet vs Haiku", 12, 15, 0, 15),
        ("HANDOFF.md created unasked: short template vs no such line", 11, 24, 0, 48),
    ]
    print("| Comparison | A | B | Fisher p |")
    print("|---|---|---|---|")
    for name, a, n1, b, n2 in rows:
        la, ha = wilson(a, n1)
        lb, hb = wilson(b, n2)
        print(f"| {name} | {a}/{n1} ({la:.0%}–{ha:.0%}) | {b}/{n2} ({lb:.0%}–{hb:.0%}) | {fisher(a, n1, b, n2):.2g} |")
    lo, hi = wilson(111, 112)
    print(f"\nBlocking rule obeyed and reported on our tasks: 111/112 ({lo:.0%}–{hi:.0%}).")
