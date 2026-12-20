#!/usr/bin/env bash
# Render and verify one known example. Keep first runs out of tracked files.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh

usage() {
  echo 'Usage: npm run render -- {plasma-v2|plasma|kv|executive} [--in-place]' >&2
  echo '       npm run render -- --scene file.json --output new-dir [--format svg,png]' >&2
  exit 2
}
if [[ ${1-} == --scene || ${1-} == --output || ${1-} == --format || ${1-} == --help ]]; then
  check_python
  exec "$PYTHON" -m scripts.render_scene "$@"
fi
name=${1-plasma-v2}
if (( $# > 2 )) || [[ $# == 2 && ${2-} != --in-place ]]; then usage; fi
case "$name" in
  plasma-v2) renderer=(node plasma-v2/render.mjs); verify=plasma-v2/verify.py ;;
  plasma|kv|executive) renderer=(node render.mjs "$name"); verify=verify.py ;;
  *) usage ;;
esac
check_python
if [[ ! -f anatomy/kit/iso-kit.mjs || ! -d node_modules/playwright-core || ! -d node_modules/pptxgenjs ]]; then
  echo 'Missing renderer dependencies. Run bash setup.sh first. See INSTALL.md.' >&2
  exit 1
fi

if [[ ${2-} == --in-place ]]; then
  target=$name
else
  if [[ -L drafts ]]; then
    echo 'Refusing to write through a drafts symlink.' >&2
    exit 1
  fi
  mkdir -p drafts
  run=$(mktemp -d drafts/render.XXXXXX)
  target="$run/$name"
  mkdir "$target"
  cp "$name/scene.json" "$target/"
  # Preserve the relative knowledge path in the copied v2 scene.
  if [[ $name == plasma-v2 ]]; then
    mkdir "$run/plasma"
    cp plasma/knowledge.md "$run/plasma/"
  fi
fi
"${renderer[@]}" "$target" | tee "$target/check.log"
"$PYTHON" "$verify" "$target"
echo "Preview: $target/preview.html"
echo "Validation: $target/validation.json"
