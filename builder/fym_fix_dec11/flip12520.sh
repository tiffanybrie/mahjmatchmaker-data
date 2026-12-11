#!/bin/bash
# FYM 1.25.20 go-live: point site-app/live.json (branch fym-site-preview) at the staged 1.25.20 index @41fe0856.
# Run ONLY after independent QA says SHIP (CLAUDE.md rule 19). No checkout: commits through a private index.
# Usage: bash builder/fym_fix_dec11/flip12520.sh [--dry-run]
set -e
cd /home/claude/mahjmatchmaker-data
IDX=https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@41fe0856cdf332a343e98099d43e1100d9886cd7/site-app/fym-v125-20/index.html
git fetch -q --depth 2 --filter=blob:none origin fym-site-preview
TIP=$(git rev-parse FETCH_HEAD)
git show $TIP:site-app/live.json > /tmp/live-old.json
python3 - "$IDX" <<'EOF'
import json, sys, datetime
o = json.load(open('/tmp/live-old.json'))
assert o['version'] == '1.25.19', 'live.json is not 1.25.19 any more: re-check before flipping (' + o['version'] + ')'
prev = {k: o[k] for k in ('version', 'index', 'base', 'shipped')}
n = dict(o); n['version'] = '1.25.20'; n['index'] = sys.argv[1]
n['shipped'] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).isoformat(timespec='seconds')
n['previous'] = prev
open('/tmp/live-new.json', 'w').write(json.dumps(n, indent=2) + '\n')
EOF
cat /tmp/live-new.json
[ "$1" = "--dry-run" ] && exit 0
export GIT_INDEX_FILE=/tmp/fymflipidx; rm -f $GIT_INDEX_FILE
git read-tree $TIP
BL=$(git hash-object -w /tmp/live-new.json)
git update-index --cacheinfo 100644,$BL,site-app/live.json
TR=$(git write-tree)
C=$(printf 'FYM 1.25.20 LIVE: live.json -> fym-v125-20 index @41fe0856 (any rack with any tiles, fit note instead of refusal; independent QA SHIP)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n' | git commit-tree $TR -p $TIP)
git push -q origin $C:refs/heads/fym-site-preview
rm -f $GIT_INDEX_FILE
echo "flipped: $C"
