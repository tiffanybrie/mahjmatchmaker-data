#!/usr/bin/env python3
"""HQ freshness check (Tiffany Dec 9 2026: "never see an outdated card again").
FAILS when hq/now.brain, task or next is older than today (ET), or money/<today>.lastCheck is more than 3 hours old
between 9am and midnight ET.
Python cannot read the HQ database itself, so it reads a snapshot: docs/status/hq-snapshot.json
  {"readAt": ISO, "now": <hq/now data>, "moneyToday": <money/<today> data or null>}
written by the rebuild sweep (3 times a day) and any chat that reads hq/now and money/<today> (claude-artifacts db_get). A snapshot older
than 8 hours is itself a FAIL ("HQ not read"), so the check cannot pass on old data. Exit 1 on FAIL. --front: FAIL lines only.
"""
import json, os, re, sys, datetime as D
try:
    from zoneinfo import ZoneInfo; ET = ZoneInfo('America/New_York')
except Exception:
    ET = D.timezone(D.timedelta(hours=-5))
SNAP = 'docs/status/hq-snapshot.json'
now = D.datetime.now(ET); today = now.date().isoformat()
MON = dict(jan=1,feb=2,mar=3,apr=4,may=5,jun=6,jul=7,aug=8,sep=9,oct=10,nov=11,dec=12)
def iso_et(v):
    try: return D.datetime.fromisoformat(str(v).replace('Z', '+00:00')).astimezone(ET)
    except Exception: return None
def lead(s):
    m = re.match(r'\s*(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?,?\s+)?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b', str(s or ''), re.I)
    if not m: return ''
    d = D.date(now.year, MON[m[1].lower()], int(m[2]))
    if d > now.date() + D.timedelta(days=1): d = D.date(now.year - 1, d.month, d.day)
    return d.isoformat()
def when(n, key, item=None):
    for v in ([item.get('at'), item.get('date')] if isinstance(item, dict) else []) + [n.get(key + 'At')]:
        if v:
            return str(v) if re.fullmatch(r'\d{4}-\d\d-\d\d', str(v)) else ((iso_et(v) or now).date().isoformat())
    return lead(item.get('text') if isinstance(item, dict) else item)
fails = []
if not os.path.exists(SNAP):
    fails.append(f'HQ NOT READ: {SNAP} missing; read hq/now + money/{today} and write it.')
    s = {}
else:
    s = json.load(open(SNAP)); ra = iso_et(s.get('readAt'))
    if not ra or (now - ra).total_seconds() > 8 * 3600:  # sweeps rewrite it at 9:23am, 1:23pm, 8:23pm ET; any chat that reads HQ may too
        fails.append(f'HQ NOT READ for over 8 hours (snapshot {s.get("readAt")}); read hq/now + money/{today} and rewrite {SNAP}.')
n = s.get('now') or {}
b = n.get('brain') or {}
bd = b.get('date') or (iso_et(b['at']).date().isoformat() if b.get('at') and iso_et(b['at']) else '')
if bd != today: fails.append(f'HQ STALE: hq/now.brain is dated {bd or "never"}, not today ({today}).')
td = when(n, 'task', n.get('task'))
if td != today: fails.append(f'HQ STALE: hq/now.task is dated {td or "nothing (no taskAt, no leading date)"}, not today.')
nx = n.get('next') or []
nd = max([when(n, 'next', x) for x in nx] or [''])
if nx and nd != today: fails.append(f'HQ STALE: hq/now.next newest date is {nd or "none (no nextAt or item dates)"}, not today.')
if 9 <= now.hour:
    lc = iso_et((s.get('moneyToday') or {}).get('lastCheck'))
    if not lc or (now - lc).total_seconds() > 3 * 3600:
        fails.append(f'MONEY STALE: money/{today}.lastCheck is {lc.strftime("%-I:%M%p ET") if lc else "missing"}; more than 3 hours old.')
# Dec 30 2026 8:04pm (Tiffany: "put it right there then for me to say yes to. Like, I have to go hunt for it"): the red box holds only
# things with their own button. A vip item with no `yes`+`nid` FAILS; so does a Google/alarm item (alarms live on the Google tab);
# so does one older than 3 days (her 8:16pm: "something that I just immediately recognize is old").
for it in (n.get('vip') or []):
    if not isinstance(it, dict): continue
    t = (it.get('text') or '')[:60]
    if not ((it.get('yes') and it.get('nid')) or it.get('url')): fails.append(f'RED BOX: "{t}" has no Yes button (needs `yes` + `nid`, and `imgs` if she is judging pictures).')
    if re.match(r'\s*ALARM', it.get('text') or '') or 'google-alarm' in str(it.get('nid') or it.get('id') or ''): fails.append(f'RED BOX: "{t}" is an alarm, not a decision; it belongs on the Google tab.')
    si = iso_et(it.get('since') or it.get('at'))
    if si and (now - si).total_seconds() > 3 * 86400: fails.append(f'RED BOX: "{t}" has sat since {si.date().isoformat()} (over 3 days); rewrite it as a plan with one Yes or take it off.')
# Jan 1 2027 2:21pm (Tiffany: "when I click yes, send it, nothing happens. This happens all the time in HQ ... the buttons don't work or it's
# missing a button"): every `nid` in vip/ten must be a real needs doc, every open need that asks for a yes must carry `yes`, and an answer of
# hers nobody has picked up FAILS. To ask the same thing AGAIN, use a new id (an answered id shows her receipt, not a button).
ids = set(s.get('needIds') or []); op = s.get('needsOpen') or {}
if s and not ids: fails.append('HQ BUTTONS: snapshot has no needIds/needsOpen; read the needs collection and add them.')
if ids:
    for k in ('vip', 'ten'):
        for it in (n.get(k) or []):
            if isinstance(it, dict) and it.get('nid') and it['nid'] not in ids: fails.append(f'HQ BUTTON DEAD: {k} item "{(it.get("text") or "")[:60]}" points at needs/{it["nid"]}, which does not exist; create it.')
    for i, x in op.items():
        if not x.get('yes') and re.search(r'(: ?yes\b|\bsend this (reply|email)|\bOK\?|build it like this|put it on )', x.get('title') or '', re.I): fails.append(f'HQ BUTTON MISSING: needs/{i} "{(x.get("title") or "")[:60]}" asks for a yes and has no `yes` label.')
        an = x.get('answer') or {}; at = iso_et(an.get('at'))
        if an and x.get('answerSeen') is False and at and (now - at).total_seconds() > 2 * 3600: fails.append(f'HER ANSWER NOT PICKED UP: needs/{i} "{(an.get("text") or "")[:60]}" since {at:%b %-d %-I:%M%p}.')
for f in fails: print('FAIL', f)
if not fails and '--front' not in sys.argv: print('PASS: hq/now brain, task, next dated today; money read within 3 hours.')
sys.exit(1 if fails else 0)
