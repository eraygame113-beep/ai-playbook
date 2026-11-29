#!/bin/sh
# Third test (29 Nov 2026): 210 runs, three workers. Usage: run_all3.sh <out_prefix>
# Each worker writes to <out_prefix>-w<N>; merge_runs.py joins them for scoring.
OUT=${1:?out_prefix}
HERE=$(cd "$(dirname "$0")" && pwd)
python3 - > "$OUT.order" <<'P'
import random
arms = ["tidy+none", "messy+none", "messy+full", "messy+short", "messy+tidyrule", "stale+none", "conflict+none"]
cells = [(t, m, a) for t in ["t1-last-edit", "t2-dead-test", "t3-false-premise"] for m in ["haiku", "sonnet"]
         for a in arms for _ in range(5)]
random.Random(20261129).shuffle(cells)
for c in cells:
    print(*c)
P
for w in 0 1 2; do
  (awk -v w=$w 'NR % 3 == w' "$OUT.order" | while read -r t m a; do python3 "$HERE/run.py" "$t" "$m" "$a" "$OUT-w$w"; done > "$OUT-w$w.log" 2>&1) &
done
wait
