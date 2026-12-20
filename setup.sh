#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source scripts/environment.sh

bash scripts/doctor.sh
if [[ ! -d anatomy ]]; then
  git clone --no-checkout https://github.com/wheresryan22/anatomy.git anatomy
  git -C anatomy checkout --detach "$ANATOMY_REV"
fi
check_anatomy
npm ci --ignore-scripts --no-audit --no-fund
node anatomy/examples/dial-indicator/build.mjs --light
bash lines.sh anatomy/examples/dial-indicator dial-indicator-light.html --require-lines
echo 'Setup OK. Try npm run render -- plasma-v2'
