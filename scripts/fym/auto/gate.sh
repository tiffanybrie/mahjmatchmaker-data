#!/bin/bash
# FYM auto release gate step (RUNBOOK step 3). Builds a gate dir for LIVE and for the NEW build from the fym-site-preview checkout,
# runs builder/fym_gate.py on both (live result cached per live version), then gate_delta.py. Exit 1 = new failures (do not ship).
# Usage: bash scripts/fym/auto/gate.sh   (env FYM_REPO, FYM_FSP, FYM_AUTO_WORK as set by setup.sh; defaults below)
set -e
R=${FYM_REPO:-/tmp/fymrepo}; F=${FYM_FSP:-/tmp/fymfsp}; W=${FYM_AUTO_WORK:-/tmp/fymauto}
LIVEV=$(python3 -c "import json;print(json.load(open('$W/state.json'))['live'])")
NEWF=$(python3 -c "import json;print(json.load(open('$W/state.json'))['folder'])")
LIVEF=fym-v$(echo $LIVEV | awk -F. '{print $1$2"-"$3}')
# live gate dir: the live index in its own folder (its other files are already in the checkout)
mkdir -p "$F/site-app/$LIVEF"; cp "$W/build/index.html" "$F/site-app/$LIVEF/index.html"
python3 "$R/builder/fym_fix_nov30c/gate_dir.py" "$F" "$LIVEF" "$W/gate-live" >/dev/null
# new gate dir: the new release folder copied in
rm -rf "$F/site-app/$NEWF"; cp -r "$W/out/$NEWF" "$F/site-app/$NEWF"
python3 "$R/builder/fym_fix_nov30c/gate_dir.py" "$F" "$NEWF" "$W/gate-new" >/dev/null
cd "$R"
if [ ! -s "$W/gate-live-$LIVEV.txt" ] || ! grep -q '^FYM GATE: ' "$W/gate-live-$LIVEV.txt"; then
  timeout 3000 python3 builder/fym_gate.py "$W/gate-live" > "$W/gate-live-$LIVEV.txt" 2>&1 || true
fi
timeout 3000 python3 builder/fym_gate.py "$W/gate-new" > "$W/gate-new.txt" 2>&1 || true
rm -rf "$F/site-app/$NEWF"; git -C "$F" checkout -q -- "site-app/$LIVEF" 2>/dev/null || rm -f "$F/site-app/$LIVEF/index.html"
python3 "$R/scripts/fym/auto/gate_delta.py" "$W/gate-live-$LIVEV.txt" "$W/gate-new.txt"
