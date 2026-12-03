#!/bin/sh
# Dec 2 2026: build a combined dir for builder/fym_gate.py from a new website build without touching any other build.
# Why: /tmp/g125N dirs were made with symlinks (index.html -> the previous build's index.html), so `cp new/index.html`
# wrote THROUGH the link and overwrote fym-v125-5/index.html in the working tree (twice). This script always replaces
# index.html with a real file (rm first) and only links the read-only v72 bundles.
# usage: sh builder/make_gate_dir.sh <new_build_dir> <out_dir> [<older build dir> ...]
set -e
NEW=$1; OUT=$2; shift 2
rm -rf "$OUT"; mkdir -p "$OUT/mc"
for f in /home/claude/fsp/site-app/fym-v72/*; do ln -s "$f" "$OUT/$(basename "$f")" 2>/dev/null || true; done
rm -rf "$OUT/mc"; mkdir -p "$OUT/mc"; cp -a /home/claude/fsp/site-app/fym-v72/mc/. "$OUT/mc/" 2>/dev/null || true
for d in "$@" "$NEW"; do [ -d "$d/mc" ] && cp -a "$d/mc/." "$OUT/mc/"; for f in "$d"/*; do b=$(basename "$f"); [ "$b" = index.html ] || [ "$b" = mc ] && continue; rm -rf "$OUT/$b"; cp -a "$f" "$OUT/$b"; done; done
rm -f "$OUT/index.html"; cp "$NEW/index.html" "$OUT/index.html"
[ -L "$OUT/index.html" ] && { echo "index.html is a link: refusing"; exit 1; }
echo "gate dir ready: $OUT"
