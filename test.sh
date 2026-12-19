#!/bin/bash
set -euo pipefail
for d in plasma kv executive; do
 node render.mjs "$d" | tee "$d/check.log"
done
python verify.py plasma kv executive
node plasma-v2/render.mjs | tee plasma-v2/check.log
python plasma-v2/verify.py
python -m unittest discover -s tests -v
python gallery/build.py
node gallery/test.mjs
