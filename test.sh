#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source scripts/environment.sh
check_python
for name in plasma kv executive plasma-v2; do
  bash scripts/render.sh "$name" --in-place
done
"$PYTHON" -m unittest discover -s tests -v
node --test tests/runtime.test.mjs
"$PYTHON" gallery/build.py
node gallery/test.mjs
