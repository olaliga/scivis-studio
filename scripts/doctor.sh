#!/usr/bin/env bash
# Read-only system checks. Runs before npm ci, including when npm itself is missing.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh

failed=0
if ! git --version; then
  echo 'Git is required to fetch Anatomy.' >&2
  failed=1
elif [[ -e anatomy || -L anatomy ]]; then
  check_anatomy || failed=1
fi
if check_python; then
  "$PYTHON" --version
else
  failed=1
fi

if ! node -e '
  const [major, minor] = process.versions.node.split(".").map(Number)
  console.log("Node.js " + process.version)
  if (major < 20 || (major === 20 && minor < 10)) process.exit(1)
'; then
  echo 'Node.js >=20.10 required. Use Node.js 24 from .nvmrc.' >&2
  failed=1
elif browser=$(node scripts/browser.mjs); then
  echo "Browser  $browser"
  "$browser" --version || failed=1
else
  failed=1
fi
if npm_version=$(npm --version) && (( ${npm_version%%.*} >= 9 )); then
  echo "npm $npm_version"
else
  echo 'Install npm >=9 with Node.js.' >&2
  failed=1
fi
if (( failed )); then
  echo 'Fix the above requirements before setup. See INSTALL.md.' >&2
  exit 1
fi
echo 'System prerequisites OK'
