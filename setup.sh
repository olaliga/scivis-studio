#!/bin/bash
set -eu
rev=1482e8469b0a9e0d8cc18ea2740a01423d29ae80
if [ ! -d anatomy ]; then
 git clone --no-checkout https://github.com/wheresryan22/anatomy.git anatomy
 git -C anatomy checkout --detach "$rev"
fi
test "$(git -C anatomy rev-parse HEAD)" = "$rev"
git -C anatomy diff --exit-code HEAD -- kit scripts examples/dial-indicator
npm ci --ignore-scripts
git --version
node --version
python --version
chromium --version
node anatomy/examples/dial-indicator/build.mjs --light
bash lines.sh anatomy/examples/dial-indicator dial-indicator-light.html
