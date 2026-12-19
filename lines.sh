#!/bin/bash
set -eu
python -m http.server 39761 --bind 127.0.0.1 --directory "$1" &
p=$!
trap 'kill "$p"' EXIT
sleep .5
kill -0 "$p"
CHROME_PATH=/usr/bin/chromium node anatomy/scripts/lines.mjs "http://127.0.0.1:39761/$2"
