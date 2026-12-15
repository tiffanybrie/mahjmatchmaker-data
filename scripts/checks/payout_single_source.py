#!/usr/bin/env python3
"""ONE payout record (Tiffany Dec 13 7:03pm, after Main read HQ's stale `payouts` collection (asOf Nov 4)
and told her the Payout Tracker was last updated Nov 4; the real tracker had been updated Dec 10).

The ONLY payout record = docs/payouts/*.csv, published to the Payout Tracker
https://claude.ai/artifact/Q3r6wMhYLqoyJSYnfKmtH2 (slug baa7efe7-9730-4fbe-a016-e5943a8ba34d) as datasets/<id>.
HQ keeps NO payout numbers (old copy: HQ archive/payouts-2026-11-04/docs/*, git docs/payouts/archive/).

FAILs:
  1. HQ has any doc in a `payouts` collection (outside archive/).
  2. The tracker's datasets/brands updated.at (or payments) is older than 192h (its own staleAfterHours).
  3. A PayPal payment logged in docs/payouts/paypal-reads.csv (kind=received) is not in payments.csv
     (same amount to the cent, date within 3 days).
  4. A CSV in git changed after the tracker's last upload of it (written but not published).
  5. The probe (docs/status/payout-source.json) is missing or older than 192h: checks 1+2 would be blind.

This script cannot call the artifact tools. Whoever lists HQ/tracker records what it saw:
  payout_single_source.py --record HQ_PAYOUTS_LIST TRACKER_DATASETS_LIST
(the two files are db_list(as_file) outputs: HQ `payouts` collection and the tracker's `datasets`).
Then plain `payout_single_source.py` (front door, before any money write) checks. Exit 1 on FAIL.
"""
import csv, datetime as dt, json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PROBE = os.path.join(ROOT, 'docs/status/payout-source.json')
PAY = os.path.join(ROOT, 'docs/payouts')
STALE_H = 192
NOW = dt.datetime.now(dt.timezone.utc)

def t(s): return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))

def read_list(p):
    out = []
    for line in open(p):
        if '{' in line:
            try:
                o = json.loads(line[line.find('{'):])
                if 'id' in o: out.append(o)
            except Exception: pass
    return out

def record(hq_list, ds_list):
    hq = read_list(hq_list)
    ds = {o['id']: {'version': o.get('version'), 'updated_at': (o.get('data') or {}).get('updated', {}).get('at'),
                    'url': (o.get('data') or {}).get('source', {}).get('url'), 'file': (o.get('data') or {}).get('source', {}).get('name')}
          for o in read_list(ds_list)}
    if not ds: sys.exit('record: no datasets found in ' + ds_list)
    json.dump({'checked_at': NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), 'hq_payouts_ids': [o['id'] for o in hq],
               'tracker': {'slug': 'baa7efe7-9730-4fbe-a016-e5943a8ba34d', 'url': 'https://claude.ai/artifact/Q3r6wMhYLqoyJSYnfKmtH2', 'datasets': ds}},
              open(PROBE, 'w'), indent=1)
    print('recorded', PROBE)

def git_time(path):
    r = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%cI', '--', path], capture_output=True, text=True).stdout.strip()
    return t(r) if r else None

def check():
    F, I = [], []
    if not os.path.exists(PROBE):
        F.append('no probe docs/status/payout-source.json: list HQ `payouts` + tracker `datasets` and run --record')
        P = None
    else:
        P = json.load(open(PROBE))
        age = (NOW - t(P['checked_at'])).total_seconds() / 3600
        if age > STALE_H: F.append(f'probe is {age:.0f}h old (> {STALE_H}h): HQ payouts + tracker not checked since {P["checked_at"]}')
        if P['hq_payouts_ids']:
            F.append(f'HQ has {len(P["hq_payouts_ids"])} doc(s) in `payouts` ({", ".join(P["hq_payouts_ids"][:5])}...): move them to archive/payouts-<date>/docs/ and delete; payout numbers live only in docs/payouts/*.csv')
        for name in ('brands', 'payments'):
            d = P['tracker']['datasets'].get(name)
            if not d or not d.get('updated_at'): F.append(f'tracker dataset {name} has no updated.at'); continue
            h = (NOW - t(d['updated_at'])).total_seconds() / 3600
            (F if h > STALE_H else I).append(f'tracker {name} updated {d["updated_at"]} ({h:.0f}h ago; limit {STALE_H}h)')
        for name, d in P['tracker']['datasets'].items():
            f = os.path.join('docs/payouts', d.get('file') or name + '.csv')
            gt = git_time(f)
            if gt and d.get('updated_at') and gt > t(d['updated_at']) + dt.timedelta(minutes=30):
                F.append(f'{f} changed in git {gt.astimezone(dt.timezone.utc):%Y-%m-%d %H:%MZ} after the tracker last published it ({d["updated_at"]}): upload_asset + update datasets/{name}')
    pays = list(csv.DictReader(open(os.path.join(PAY, 'payments.csv'))))
    reads = os.path.join(PAY, 'paypal-reads.csv')
    n = 0
    if os.path.exists(reads):
        for r in csv.DictReader(open(reads)):
            if r['kind'] != 'received': continue
            n += 1; a = round(float(r['amount']), 2); d0 = dt.date.fromisoformat(r['date'])
            hit = [p for p in pays if p['amount'] and abs(round(float(p['amount']), 2) - a) < 0.005
                   and p['date'][:10] and abs((dt.date.fromisoformat(p['date'][:10]) - d0).days) <= 3]
            if not hit:  # a receipt split across rows (Dec 14: ShopMy $340.68 = ShopMy 165.74 + Mini Mahjer 174.94): rows within 3 days whose note cites the receipt sum to it
                cite = [p for p in pays if p['amount'] and f'${a:.2f}' in (p.get('note') or '') and p['date'][:10]
                        and abs((dt.date.fromisoformat(p['date'][:10]) - d0).days) <= 3]
                if cite and abs(sum(float(p['amount']) for p in cite) - a) < 0.005: hit = cite
            if not hit: F.append(f'PayPal read {r["read_at"][:10]} logged {r["date"]} {r["payer"]} ${a:.2f}; payments.csv has no matching row')
    I.append(f'{n} PayPal receipts in paypal-reads.csv checked against payments.csv')
    print('PAYOUT SINGLE SOURCE: ' + ('FAIL' if F else 'PASS'))
    for x in F: print('  FAIL ' + x)
    for x in I: print('  ok   ' + x)
    return 1 if F else 0

if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == '--record': record(sys.argv[2], sys.argv[3]); sys.exit(check())
    sys.exit(check())
