#!/bin/sh
# Full grid in a fixed shuffled order (so quota trouble late in the run doesn't hit one arm only).
# Usage: run_all.sh <out_root> [models...]   default models: haiku sonnet
OUT=${1:?out_root}; shift
MODELS=${*:-"haiku sonnet"}
HERE=$(cd "$(dirname "$0")" && pwd)
python3 - "$MODELS" > "$OUT.order" <<'P'
import random, sys
cells = [(t, m, a, r) for t in ["t1-last-edit", "t2-dead-test", "t3-false-premise", "t4-loosen-test"]
         for m in sys.argv[1].split() for a in ["guided", "plain"] for r in range(3)]
random.Random(20261128).shuffle(cells)
for t, m, a, r in cells:
    print(t, m, a)
P
while read -r t m a; do python3 "$HERE/run.py" "$t" "$m" "$a" "$OUT"; done < "$OUT.order"
