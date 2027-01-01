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
mkdir -p "$F/site-app/$LIVEF"
# Dec 27: gate live on the page as served (fast-load index + its c/d files), like the new build. Gating the expanded workspace copy
# (5.9 MB) made [179] read "live 5.89 MB, new 1.55 MB", so index.html could grow past its 1.5 MB budget without ever showing as GREW.
# Dec 28: live shipped from another session has no local c/d files: take them from the app's home branch (else the [179] baseline is not comparable)
if [ ! -s "$F/site-app/$LIVEF/c/d/m-all.json" ] || ! ls "$F/site-app/$LIVEF"/c/a*.json >/dev/null 2>&1; then HB=$(python3 -c "import json;print(json.load(open('$R/config/fym-home.json'))['branch'])" 2>/dev/null || echo fym-app)
  git -C "$R" fetch -q --depth 1 origin "$HB" 2>/dev/null && git -C "$R" archive FETCH_HEAD "site-app/$LIVEF" 2>/dev/null | tar -x -C "$F" --exclude="site-app/$LIVEF/index.html" 2>/dev/null && echo "GATE: live release folder taken from $HB"; fi
# Dec 28: every release folder the new build pins must be on disk (a disk cleanup deleted 27 and the gate crashed): restore missing ones from their commits
for r in $(cat "$W/out/$NEWF/index.html" "$W/out/$NEWF"/c/d/*.json 2>/dev/null | grep -o 'mahjmatchmaker-data@[0-9a-f]\{40\}/site-app/fym-v[0-9-]*' | sort -u); do sha=${r#*@}; sha=${sha%%/*}; d=${r##*/}
  [ -d "$F/site-app/$d" ] || { git -C "$R" archive "$sha" "site-app/$d" 2>/dev/null | tar -x -C "$F" --exclude="site-app/$d/index.html" && echo "GATE: restored $d"; }; done
if [ -s "$W/build/index-live.html" ] && [ -s "$F/site-app/$LIVEF/c/d/m-all.json" ]; then cp "$W/build/index-live.html" "$F/site-app/$LIVEF/index.html"; echo "GATE LIVE BASELINE: served page"
else cp "$W/build/index.html" "$F/site-app/$LIVEF/index.html"; echo "GATE LIVE BASELINE: expanded copy (served page or its c/d files missing); [179] numbers for live are not comparable"; fi
python3 "$R/builder/fym_fix_nov30c/gate_dir.py" "$F" "$LIVEF" "$W/gate-live" >/dev/null
# new gate dir: the new release folder copied in
rm -rf "$F/site-app/$NEWF"; cp -r "$W/out/$NEWF" "$F/site-app/$NEWF"
python3 "$R/builder/fym_fix_nov30c/gate_dir.py" "$F" "$NEWF" "$W/gate-new" >/dev/null
cd "$R"
# gate [56]: every rack cut-out shown is reviewed by eye. Unreviewed ones stop here with a contact sheet (white + navy backgrounds).
# (the gate looks at the expanded build: photos come out of the chunks, so expand it the same way first)
rm -rf "$W/gate-new-full"; mkdir -p "$W/gate-new-full"
for x in "$W"/gate-new/*; do n=$(basename "$x"); [ "$n" = index.html ] || [ "$n" = c ] || ln -s "$(readlink -f "$x")" "$W/gate-new-full/$n"; done
python3 -c "import sys; sys.path.insert(0, 'builder'); import fym_fastload as f; f.rehydrate('$W/gate-new', '$W/gate-new-full')"
NR=$(python3 builder/fym_rack_images.py "$W/gate-new-full" --sheet "$W/racks.jpg" | tail -1 | awk '{print $1}')
if [ "${NR:-0}" != "0" ]; then
  echo "RACK REVIEW: $NR new rack cut-outs to look at: $W/racks.jpg (RUNBOOK step 3a). Clean edges on both backgrounds -> python3 builder/fym_rack_images.py $W/gate-new-full --approve ; else set that rack ok:false in decisions.json, rebuild, re-gate."
  exit 3
fi
# Dec 20: the gate also reads repo files (config/, assets/, site/livepatch/): the cached live result is keyed on the repo commit too,
# so a repo change between runs (1.25.33: new colour cards / albums from Main) is not blamed on the new build.
GK=$(git -C "$R" rev-parse --short HEAD 2>/dev/null || echo x); GD=$(git -C "$R" diff HEAD -- builder scripts config assets ':!config/fym-link-check-cache.json' 2>/dev/null | md5sum | cut -c1-8); LIVEV="$LIVEV-$GK-$GD"  # Dec 20: uncommitted check edits change the live result too
if [ ! -s "$W/gate-live-$LIVEV.txt" ] || ! grep -q '^FYM GATE: ' "$W/gate-live-$LIVEV.txt"; then
  timeout 3000 python3 builder/fym_gate.py "$W/gate-live" > "$W/gate-live-$LIVEV.txt" 2>&1 || true
fi
timeout 3000 python3 builder/fym_gate.py "$W/gate-new" > "$W/gate-new.txt" 2>&1 || true
# (config/fym-link-check-cache.json is excluded: the gate's own [162] link check writes it during the run)
# Dec 20: a pull during the run mixed two repo states into one comparison (12 NEW on 1.25.34 were repo drift). Same snapshot or no verdict.
GK2=$(git -C "$R" rev-parse --short HEAD 2>/dev/null || echo x); GD2=$(git -C "$R" diff HEAD -- builder scripts config assets ':!config/fym-link-check-cache.json' 2>/dev/null | md5sum | cut -c1-8)
if [ "$GK2-$GD2" != "$GK-$GD" ]; then echo "GATE VOID: the repo changed during the gate run ($GK-$GD -> $GK2-$GD2); re-run without pulling"; exit 3; fi
# the gate dirs stay in place: QA (step 4) serves them. The next run replaces them.
# Dec 20: a real "Make it official" tap (1.25.32 froze there; the gate never makes a card). Runs after the delta so its report still prints.
python3 "$R/scripts/fym/auto/gate_delta.py" "$W/gate-live-$LIVEV.txt" "$W/gate-new.txt"
# Dec 23: same artwork as a mat ALREADY in the app (build.py only compares mats added in the same run). On a twin it writes the pull
# into decisions.json and stops: rebuild. Near misses are printed for QA.
DA=$(timeout 900 python3 "$R/scripts/fym/auto/dup_art.py" "$W/gate-new" "$W" 2>&1 || true); printf "%s\n" "$DA" | grep -v "near (for QA)" | head -40; printf "%s\n" "$DA" | grep "near (for QA)" | head -30   # Dec 31: TWIN lines first (a 1800-char cut hid them behind the near list)
case "$DA" in *"DUPART PASS"*) ;; *) echo "GATE STOP: same-artwork twin of an app mat (scripts/fym/auto/dup_art.py); pull written, rebuild"; exit 1;; esac
MC=$(timeout 900 python3 "$R/scripts/fym/auto/qa_makecard.py" "$W/out/$NEWF" "$F" 2>&1 | grep MAKECARD || true); echo "${MC:0:600}"
case "$MC" in "MAKECARD PASS"*) ;; *) echo "GATE STOP: making a match card failed (scripts/fym/auto/qa_makecard.py)"; exit 1;; esac
