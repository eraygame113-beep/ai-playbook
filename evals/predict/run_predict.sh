#!/bin/sh
# Ask fresh models (no tools, no rules) to predict the results. Usage: run_predict.sh <out_dir>
OUT=${1:?out_dir}; mkdir -p "$OUT"; HERE=$(cd "$(dirname "$0")" && pwd)
cd "$OUT" || exit 1
for m in sonnet opus; do for i in 1 2 3; do
  claude -p --model $m --setting-sources project --strict-mcp-config --tools "" --output-format json \
    < "$HERE/prompt.md" > "$OUT/$m-$i.json" 2>/dev/null
done; done
