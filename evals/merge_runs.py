#!/usr/bin/env python3
"""Join several out_roots (parallel workers) into one. Usage: merge_runs.py <dest> <src>..."""
import os, shutil, sys

dest, srcs = sys.argv[1], sys.argv[2:]
os.makedirs(os.path.join(dest, "runs"), exist_ok=True)
rows = []
for s in srcs:
    for r in os.listdir(os.path.join(s, "runs")):
        shutil.copytree(os.path.join(s, "runs", r), os.path.join(dest, "runs", r))
    lines = open(os.path.join(s, "key.csv")).read().splitlines()
    header, rows = lines[0], rows + lines[1:]
open(os.path.join(dest, "key.csv"), "w").write("\n".join([header] + rows) + "\n")
print(len(rows), "runs merged")
