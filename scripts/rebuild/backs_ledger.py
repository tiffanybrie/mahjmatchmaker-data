#!/usr/bin/env python3
"""TABLE VIEW WALLS BACKLOG LEDGER + STALL ALARM (Tiffany Dec 11 2026: "OWN THE 301-SET BACKLOG ... batch by brand revenue ... one
ledger row per brand ... an HQ alarm + push if a batch stalls >48h ... DO NOT START IT until the usage reset on Sun Dec 13, 10am ET").

Reads the LIVE build (not config lists) and the walls rule of scripts/checks/fym_backs_check.py (origin/live), counts each brand's sets
that still have flat / tiny / no walls, and updates docs/rebuild/ledger-backs.json + ledger-backs.md:
  one row per brand: batch, baseline (Dec 12 frozen backlog), now (live), last_progress (when the live count last fell), staged (commit)
Batches are fixed in the ledger (order = her named brands first, then commission since Oct 1; inside a brand patterned/sparkle/pearl first).
A batch is ACTIVE from its start (batch 1: Sun Dec 13 15:00Z) until every brand in it reads 0 not-real in the live build.

ALARM (exit 1; the front door shows it; the sweep turns it into ONE hq/now item + ONE push, per her Dec 11 order):
  - the active batch has had no progress (live count fall, or a new 'staged' commit) for more than 48 hours
  - a brand's live not-real count went UP (a new flat set got past the gate)
  - the live build cannot be read (a check that cannot see the live app must not pass)
Usage: backs_ledger.py [--no-write] [--now ISO]   |   backs_ledger.py selftest"""
import datetime as dt, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import live_fym

R = live_fym.R
LJ = R / 'docs/rebuild/ledger-backs.json'
STALL_H = 48


def now_utc(a):
    return dt.datetime.fromisoformat(a[a.index('--now') + 1]).astimezone(dt.timezone.utc) if '--now' in a else dt.datetime.now(dt.timezone.utc)


def P(s): return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def alarms(L, live_counts, now):
    """pure: returns (alarms[], active_batch or None); updates L in place"""
    A = []
    for row in L['brands']:
        n = live_counts.get(row['brand'], 0)
        prev = row.get('now', row['baseline'])
        if n < prev: row['last_progress'] = now.isoformat(timespec='minutes')
        if n > prev: A.append(f"BACKS ALARM: {row['brand']} went from {prev} to {n} sets with flat walls in the live build (a new flat set got past gate [177])")
        row['now'] = n
    active, prev_done = None, None
    for b in L['batches']:
        rows = [r for r in L['brands'] if r['batch'] == b['n']]
        b['left'] = sum(r['now'] for r in rows)
        if b['left'] == 0:
            b.setdefault('done', now.isoformat(timespec='minutes')); prev_done = P(b['done']); continue
        b.pop('done', None)
        if P(b['start']) > now: break
        active = b
        marks = [max(P(b['start']), prev_done or P(b['start']))] + [P(r['last_progress']) for r in rows if r.get('last_progress')] + [P(r['staged_at']) for r in rows if r.get('staged_at')]
        idle = (now - max(marks)).total_seconds() / 3600
        if idle > STALL_H:
            A.append(f"BACKS ALARM: batch {b['n']} ({', '.join(r['brand'] for r in rows if r['now'])}) has {b['left']} sets with flat walls and no progress for {idle:.0f}h (limit {STALL_H}h). Owner: rebuild session. Next: cut patches (builder/table_view/patch_sheet_nov20.py), gate, independent QA, ship.")
        break
    return A, active


def md(L, A, active, version):
    out = [f"# Table view walls backlog ledger (auto; scripts/rebuild/backs_ledger.py; live {version})", '',
           f"Rule: gate [177] (no new flat walls). Plan: docs/fym/BACKS-BACKLOG-PLAN.md on the live branch. Work starts Sun Dec 13 10am ET (her call).", '',
           ('ALARMS:\n' + '\n'.join('- ' + a for a in A)) if A else 'No alarms.', '',
           f"Active batch: {active['n'] if active else 'none (not started yet)'}", '',
           '| Batch | Brand | Dec 12 | Live now | Patterned first | Last progress | Staged |', '|---|---|---|---|---|---|---|']
    for r in L['brands']:
        out.append(f"| {r['batch']} | {r['brand']} | {r['baseline']} | {r['now']} | {r.get('patterned', 0)} | {r.get('last_progress', '-')} | {r.get('staged', '-')} |")
    out += ['', '| Batch | Starts (UTC) | Sets left | Done |', '|---|---|---|---|']
    out += [f"| {b['n']} | {b['start']} | {b.get('left', '?')} | {b.get('done', '-')} |" for b in L['batches']]
    return '\n'.join(out) + '\n'


def main(a):
    now = now_utc(a)
    L = json.loads(LJ.read_text())
    try:
        D, lj = live_fym.live_D()
        B = live_fym.live_branch_module('scripts/checks/fym_backs_check.py', 'fym_backs_check')
        exc = json.loads(live_fym.live_branch_file('config/fym-backs-exceptions.json'))
        _, info = B.check(D, exc)
        counts = {b: x.get('not_real', 0) for b, x in info['by_brand'].items()}
        # flagged exceptions are decided, not backlog
        for s in B.visible(D):
            if s['slug'] in exc.get('exceptions', {}) and s.get('maker') in counts: counts[s['maker']] -= 1
        version = lj.get('version')
    except Exception as e:
        print(f"BACKS ALARM: cannot read the live build ({e}); the walls backlog is not being watched"); return 1
    A, active = alarms(L, counts, now)
    total = sum(r['now'] for r in L['brands'])
    print(f"BACKS: {total} live sets still on flat walls (Dec 12: {sum(r['baseline'] for r in L['brands'])}); active batch {active['n'] if active else 'none (starts ' + L['batches'][0]['start'] + ')'}; {len(A)} alarm(s)")
    for x in A: print(x)
    if '--no-write' not in a:
        L['checked'] = now.isoformat(timespec='minutes'); L['live_version'] = version
        LJ.write_text(json.dumps(L, indent=1, ensure_ascii=False) + '\n')
        (R / 'docs/rebuild/ledger-backs.md').write_text(md(L, A, active, version))
    return 1 if A else 0


def selftest():
    base = {'batches': [{'n': 1, 'start': '2026-12-13T15:00:00+00:00'}, {'n': 2, 'start': '2026-12-13T15:00:00+00:00'}],
            'brands': [{'brand': 'X', 'batch': 1, 'baseline': 5, 'now': 5}, {'brand': 'Y', 'batch': 2, 'baseline': 3, 'now': 3}]}
    t = lambda s: dt.datetime.fromisoformat(s)
    ok = []
    L = json.loads(json.dumps(base)); A, act = alarms(L, {'X': 5, 'Y': 3}, t('2026-12-12T20:00:00+00:00')); ok.append(not A and act is None)        # before start: quiet
    L = json.loads(json.dumps(base)); A, act = alarms(L, {'X': 5, 'Y': 3}, t('2026-12-15T16:00:00+00:00')); ok.append(not A and act['n'] == 1)   # 49h? no: 49h -> alarm
    ok[-1] = bool(A)  # 15:00Z Dec 13 -> 16:00Z Dec 15 = 49h idle = alarm
    L = json.loads(json.dumps(base)); A, act = alarms(L, {'X': 2, 'Y': 3}, t('2026-12-15T16:00:00+00:00')); ok.append(not A)                  # progress now: quiet
    L = json.loads(json.dumps(base)); A, act = alarms(L, {'X': 0, 'Y': 3}, t('2026-12-15T16:00:00+00:00')); ok.append(act['n'] == 2)           # batch 1 done -> batch 2 active
    L = json.loads(json.dumps(base)); A, act = alarms(L, {'X': 6, 'Y': 3}, t('2026-12-12T20:00:00+00:00')); ok.append(any('went from 5 to 6' in x for x in A))  # count up: alarm
    print('selftest:', 'PASS' if all(ok) else f'FAIL {ok}'); return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(selftest() if sys.argv[1:2] == ['selftest'] else main(sys.argv))
