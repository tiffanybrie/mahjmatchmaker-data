#!/usr/bin/env python3
"""APPROVAL SWEEP (brief 2026-12-15 item 6; Tiffany 1:15pm "Are you not reading my email?"): Bloomjong's GoAffPro approval
(Dec 14 12:10pm ET) sat unread 25 hours. A brand that approves us must reach onboarding the same day.

A script cannot search Gmail, so the run that holds the Gmail connector does the search and saves the threads; this script judges them.
  1. Gmail (mahjmatchmaker@), exactly this query (print it with --query):
       newer_than:3d (approved OR accepted) (application OR "account has been approved" OR "affiliate program")
       -"referral order" -"new order" -commission -"new referral"
  2. Save the result threads to docs/money/approval-emails/<YYYY-MM-DD>.json as
       {"searched_at": ISO, "query": ..., "threads": [{"id", "date", "sender", "display", "subject", "snippet"}]}
  3. python3 scripts/checks/approval_sweep.py docs/money/approval-emails/<date>.json
Judging: referral/order/commission/payout notices are dropped. Each approval's brand (sender display name; for network senders like
GoAffPro/UpPromote the display name is the brand) is looked up in the partner register (config/affiliate-accounts.json + config/code-truth.json).
  - not there, or there only as "(pending)"  -> FAIL "NEW PARTNER: start onboarding" + a row in docs/rebuild/registers/blocked.json for Main
  - there only as a code partner (code-truth) -> FAIL "NEW AFFILIATE ACCOUNT" (money with no reader; Maven Dec 14)
  - there as an account                        -> ok (an approval for a brand we already list; noted)
With no file argument it reports docs/status/approval-sweep.json and FAILs when that is missing or older than 26 hours (the search did not run).
Writes docs/status/approval-sweep.json. Exit 1 on FAIL. Front door: scripts/hooks/front_door.py. Also printed by money_check_gate.py."""
import json, os, re, sys, glob, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ST = os.path.join(ROOT, 'docs/status/approval-sweep.json'); BL = os.path.join(ROOT, 'docs/rebuild/registers/blocked.json')
QUERY = ('newer_than:3d (approved OR accepted) (application OR "account has been approved" OR "affiliate program") '
         '-"referral order" -"new order" -commission -"new referral"')
NOT_APPROVAL = re.compile(r'referral order|new order|order #|commission|payout|paid you|payment sent|new referral', re.I)
IS_APPROVAL = re.compile(r'approved|accepted|welcome (aboard|to)', re.I)
# Dec 20: The Daily Cheer's "Your affiliate account is being reviewed ... When your registration gets approved, we" counted as an
# approval and raised a false NEW PARTNER. A review / pending notice is not an approval.
UNDER_REVIEW = re.compile(r'being reviewed|under review|reviewing your|is pending|pending (review|approval)|when your (registration|application|account) (gets|is) approved', re.I)
NETWORK = re.compile(r'^(goaffpro|uppromote|secomapp|refersion|shopmy|impact|awin|shareasale|no-?reply)$', re.I)
now = dt.datetime.now(dt.timezone.utc)
norm = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)|\b(the|mahjong|mahj|mah jongg|co|llc|inc|living|orders?)\b', '', s.lower()))

def register():
    names = {}
    a = json.load(open(os.path.join(ROOT, 'config/affiliate-accounts.json')))
    def add(x, src):
        x = str(x); pend = bool(re.search(r'pending', x, re.I))
        for part in re.split(r'\s*/\s*', re.sub(r'\(.*?\)', '', x)):
            k = norm(part)
            if len(k) >= 3: names[k] = names.get(k) if names.get(k) and not names[k]['pending'] else {'name': part.strip(), 'pending': pend, 'src': src}
    for k, v in a.items():
        if isinstance(v, list): [add(x.split(' (')[0] + (' (pending)' if 'pending' in x.lower() else ''), f'affiliate-accounts.{k}') for x in v]
        elif isinstance(v, dict):
            for kk, vv in v.items():
                for x in (vv if isinstance(vv, list) else []): add(str(x).split(' (')[0] + (' (pending)' if 'pending' in str(x).lower() else ''), f'affiliate-accounts.{k}')
    ct = json.load(open(os.path.join(ROOT, 'config/code-truth.json')))
    for k, v in ct.items():
        if k.startswith('_'): continue
        if isinstance(v, dict):
            for b in v: add(b, 'code-truth')
    return names

def brand_of(t):
    d = (t.get('display') or '').strip(); s = (t.get('sender') or '').lower()
    if d and not NETWORK.match(d.replace(' ', '')) and d.lower() not in ('tiffany emery',): return d
    m = re.search(r'welcome to (?:the )?([A-Z][\w&\' ]{2,40}?)(?: affiliate| ambassador| program|!|\.|,)', (t.get('subject') or '') + ' ' + (t.get('snippet') or ''))
    if m: return m.group(1)
    m = re.search(r'https?://([a-z0-9-]+)\.goaffpro\.com', t.get('snippet') or '')
    return m.group(1) if m else s.split('@')[-1].split('.')[0]

def lookup(reg, b):
    k = norm(b)
    if k in reg: return reg[k]
    for kk, v in reg.items():
        if len(k) >= 5 and (k in kk or kk in k): return v
    return None

a = sys.argv[1:]
if not a:
    if not os.path.exists(ST): print('APPROVAL SWEEP: FAIL\n  FAIL no docs/status/approval-sweep.json: the Gmail approval search has never run'); sys.exit(1)
    s = json.load(open(ST)); age = (now - dt.datetime.fromisoformat(s['searched_at'].replace('Z', '+00:00'))).total_seconds() / 3600
    fails = list(s.get('fails') or [])
    if age > 26: fails.insert(0, f'the Gmail approval search last ran {age:.0f}h ago ({s["searched_at"]}); it must run every day ({QUERY})')
    print(f'APPROVAL SWEEP: {"FAIL" if fails else "PASS"} (searched {s["searched_at"]})'); [print('  FAIL ' + x) for x in fails]
    sys.exit(1 if fails else 0)
if a[0] == '--query': print(QUERY); sys.exit(0)
D = json.load(open(a[0])); reg = register(); F, OK, rows = [], [], []
for t in D.get('threads') or []:
    txt = f"{t.get('subject', '')} {t.get('snippet', '')}"
    if NOT_APPROVAL.search(t.get('subject') or '') or not IS_APPROVAL.search(txt) or UNDER_REVIEW.search(txt): continue
    b = brand_of(t); r = lookup(reg, b); when = t.get('date')
    if r is None or r['pending']:
        why = 'not in the partner register' if r is None else f'still "(pending)" in {r["src"]}'
        F.append(f'NEW PARTNER: {b} approved us ({when}, "{t.get("subject")}"), {why}: start onboarding')
        rows.append({'brand': b, 'date': when, 'thread': t.get('id'), 'why': why})
    elif r['src'] == 'code-truth':   # a code partner that just opened an affiliate account: money with no reader (Maven, Dec 14)
        F.append(f'NEW AFFILIATE ACCOUNT: {b} approved us ({when}, "{t.get("subject")}"); the brand is a code partner but has no account in '
                 f'config/affiliate-accounts.json: add it there and to the income readers')
        rows.append({'brand': b, 'date': when, 'thread': t.get('id'), 'why': 'code partner with a new affiliate account not in config/affiliate-accounts.json'})
    else: OK.append(f'{b}: approval {when} for a listed partner ({r["src"]})')
st = {'searched_at': D.get('searched_at'), 'query': D.get('query') or QUERY, 'file': os.path.relpath(a[0], ROOT), 'checked_at': now.isoformat(timespec='seconds'),
      'threads': len(D.get('threads') or []), 'fails': F, 'ok': OK, 'new_partners': rows}
json.dump(st, open(ST, 'w'), indent=1)
if rows and os.path.exists(BL):
    B = json.load(open(BL)); ids = {x.get('id') for x in B}
    for r in rows:
        i = 'b-new-partner-' + norm(r['brand'])
        if i in ids: continue
        B.append({'id': i, 'what': f'NEW PARTNER: start onboarding. {r["brand"]} approved us {r["date"]} ({r["why"]}); found by scripts/checks/approval_sweep.py',
                  'since': r['date'], 'unblock': 'Main runs the new-partner onboarding (register row, code page, hub, logos, FYM) and moves the brand out of pending',
                  'who_can': 'Main', 'owner_type': 'main', 'shown': False})
    json.dump(B, open(BL, 'w'), indent=1)
print(f'APPROVAL SWEEP: {"FAIL" if F else "PASS"} ({st["threads"]} thread(s) searched {D.get("searched_at")})')
[print('  FAIL ' + x) for x in F]; [print('  ok   ' + x) for x in OK]
sys.exit(1 if F else 0)
