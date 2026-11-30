#!/bin/sh
# Save real checker output and screenshot the local report. Run from the repo root.
set -eu
mkdir -p evidence
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
for name in original moved tired; do
  python3 quest.py cases/original.json "cases/$name.json" > "evidence/$name.txt"
  python3 report.py "cases/$name.json" > "$scratch/$name.html"
  chromium --headless --disable-gpu --disable-background-networking --no-first-run --no-proxy-server --user-data-dir="$scratch/profile" --hide-scrollbars --window-size=984,525 --screenshot="$(pwd)/evidence/$name.png" "file://$scratch/$name.html"
done
