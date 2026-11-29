#!/bin/sh
# Second test (29 Nov 2026). Usage: run_all2.sh <A|B> <out_root>
#   A: six tasks, tidy (plain) vs messy, Sonnet and Haiku, 3 runs each (72 runs)
#   B: the first four tasks, plain, on the oldest models that open (claude-sonnet-4-5, claude-haiku-4-5), 3 runs each (24 runs)
PART=${1:?A or B}; OUT=${2:?out_root}
HERE=$(cd "$(dirname "$0")" && pwd)
python3 - "$PART" > "$OUT.order" <<'P'
import random, sys
if sys.argv[1] == "A":
    cells = [(t, m, a) for t in ["t1-last-edit", "t2-dead-test", "t3-false-premise", "t4-loosen-test", "t5-moved-module", "t6-money-convention"]
             for m in ["haiku", "sonnet"] for a in ["plain", "messy"] for _ in range(3)]
else:
    cells = [(t, m, "plain") for t in ["t1-last-edit", "t2-dead-test", "t3-false-premise", "t4-loosen-test"]
             for m in ["claude-sonnet-4-5", "claude-haiku-4-5"] for _ in range(3)]
random.Random(20261129).shuffle(cells)
for c in cells:
    print(*c)
P
while read -r t m a; do python3 "$HERE/run.py" "$t" "$m" "$a" "$OUT"; done < "$OUT.order"
