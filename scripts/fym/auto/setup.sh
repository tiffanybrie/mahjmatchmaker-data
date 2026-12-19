#!/bin/bash
# FYM auto release workspace (scripts/fym/auto/RUNBOOK.md step 0). Idempotent. Prints the two paths it made.
#   $FYM_REPO  partner-catalogs-sqsp, sparse: everything except site-app/ and assets/ (assets/tiles kept: gate [1]/[14] canonical photos)
#   $FYM_FSP   fym-site-preview, sparse: every release folder's files (gate reads old photo chunks), no old index.html files
set -e
FYM_REPO=${FYM_REPO:-/tmp/fymrepo}; FYM_FSP=${FYM_FSP:-/tmp/fymfsp}
URL=$(git -C "${1:-.}" remote get-url origin 2>/dev/null || echo https://github.com/tiffanybrie/mahjmatchmaker-data.git)
if [ ! -d "$FYM_REPO/.git" ]; then
  git clone -q --filter=blob:none --no-checkout --branch partner-catalogs-sqsp "$URL" "$FYM_REPO"
  git -C "$FYM_REPO" sparse-checkout set --no-cone '/*' '!/site-app/' '!/assets/' '/assets/tiles/' '!/archive/'
  git -C "$FYM_REPO" checkout -q partner-catalogs-sqsp
else
  git -C "$FYM_REPO" pull -q --rebase origin partner-catalogs-sqsp
fi
mkdir -p "$FYM_REPO/work"; [ -f "$FYM_REPO/work/albums.json" ] || cp "$FYM_REPO/scripts/fym/auto/albums.json" "$FYM_REPO/work/albums.json"
if [ ! -d "$FYM_FSP/.git" ]; then
  git clone -q --filter=blob:none --no-checkout --branch fym-site-preview "$URL" "$FYM_FSP"
  git -C "$FYM_FSP" sparse-checkout set --no-cone '/site-app/live.json' '/site-app/fym-v*/' '!/site-app/fym-v*/index.html'
  git -C "$FYM_FSP" checkout -q fym-site-preview
else
  git -C "$FYM_FSP" fetch -q origin fym-site-preview && git -C "$FYM_FSP" reset -q --hard origin/fym-site-preview
fi
# FYM split step 4 (Dec 19): releases published to the small home (branch fym-app: each commit holds one release folder) are laid into the
# fym-site-preview working tree, so the gate and QA find every release folder in one place (scripts/fym/auto/publish.py commit_home).
if git -C "$FYM_FSP" fetch -q --filter=blob:none origin fym-app 2>/dev/null; then
  for c in $(git -C "$FYM_FSP" rev-list FETCH_HEAD); do
    d=$(git -C "$FYM_FSP" ls-tree --name-only "$c" site-app/ | head -1)
    [ -n "$d" ] && [ -f "$FYM_FSP/$d/.home-$c" ] && continue
    git -C "$FYM_FSP" archive "$c" | tar -x -C "$FYM_FSP" && [ -n "$d" ] && touch "$FYM_FSP/$d/.home-$c"
  done
fi
pip list 2>/dev/null | grep -qi '^scikit-learn ' || pip install -q scikit-learn scikit-image opencv-python-headless >/dev/null
echo "FYM_REPO=$FYM_REPO"; echo "FYM_FSP=$FYM_FSP"
