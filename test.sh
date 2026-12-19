#!/bin/bash
set -euo pipefail
for d in plasma kv executive; do
 node render.mjs "$d" | tee "$d/check.log"
done
python verify.py plasma kv executive
