#!/usr/bin/env python3
"""Brand revenue watch (Tiffany Nov 4 2026: "you've got to look at brands' sales performance
as well - that CANNOT be ignored"). Reads HQ money docs exported with
ArtifactData list collection=money out_dir=<dir>, prints per-brand and total flags.
Usage: python3 scripts/money/brand_watch.py <dir-with-money/*.json> [--date YYYY-MM-DD] [--json out.json]
Rules live in docs/REVENUE-WATCH.md."""
import json, glob, os, sys, collections, datetime as dt, argparse

ALIAS = {  # one name per brand (money docs use several spellings)
    'middle and main mahjong': 'Middle & Main', 'middle & main': 'Middle & Main', 'middle and main': 'Middle & Main',
    'middle & main mahjong': 'Middle & Main',
    'anders ruff design co.': 'Anders Ruff', 'anders ruff': 'Anders Ruff',
    'mac + miller': 'Mac + Miller', 'mac+miller mahjong': 'Mac + Miller', 'mac + miller mahjong': 'Mac + Miller',
    'amanda toppe': 'Amanda Toppe Living', 'amanda toppe living': 'Amanda Toppe Living',
    'virora': 'Virora Mahjong', 'virora mahjong': 'Virora Mahjong',
    'amahj line': 'Amahj', 'lets be besties': "Let's Be Besties",
    'hip hip mahjong llc': 'Hip Hip Mahjong', 'britt mills': 'Britt Mills Design',
    'tigre de tartan': 'Tigre de Tartán', 'splash of color': 'Splash of Color Co.', "let's mahj on": "Let's Mahj-On!",
}
# Not a partner since Nov 21 2026 (Tiffany): left out of every comparison, past rows included.
DROPPED = ('mahjong row',)
def norm(n):
    n = n.split(' (')[0].strip()
    return ALIAS.get(n.lower(), n)

ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--date'); ap.add_argument('--json')
a = ap.parse_args()
files = glob.glob(os.path.join(a.dir, '**', '*.json'), recursive=True)
day = {}
for f in files:
    d = os.path.basename(f)[:-5]
    try: dt.date.fromisoformat(d)
    except ValueError: continue
    agg = collections.defaultdict(lambda: [0, 0.0])
    for b in json.load(open(f)).get('brands', []):
        if b['brand'].startswith('ShopMy: Ambassador') or b['brand'].lower().startswith(DROPPED): continue
        k = norm(b['brand']); agg[k][0] += b.get('orders') or 0; c_ = b.get('commission'); agg[k][1] += c_ if isinstance(c_, (int, float)) else 0  # '?' = amount unknown (Nov 8 rule): counts as an order, $0 until her screenshot
    day[d] = agg
end = dt.date.fromisoformat(a.date) if a.date else max(dt.date.fromisoformat(d) for d in day)  # last COMPLETE day
def rng(e, n): return [(e - dt.timedelta(i)).isoformat() for i in range(n)]
def sumd(ds, brand=None):
    o = c = 0
    for d in ds:
        for k, v in day.get(d, {}).items():
            if brand is None or k == brand: o += v[0]; c += v[1]
    return o, round(c, 2)
last7 = rng(end, 7); prev7 = rng(end - dt.timedelta(7), 7); base28 = rng(end - dt.timedelta(7), 28)
T7, P7, B28 = sumd(last7), sumd(prev7), sumd(base28)
peak = max((sumd(rng(dt.date.fromisoformat(d), 7))[1], d) for d in day if dt.date.fromisoformat(d) <= end)
out = {'end': end.isoformat(), 'total': {'last7': T7, 'prev7': P7, 'base28_weekly': (round(B28[0]/4, 1), round(B28[1]/4, 2)),
       'peak7': {'commission': peak[0], 'ending': peak[1]}}, 'flags': [], 'brands': []}
tot_flags = []
if P7[1] and T7[1] < 0.8 * P7[1]: tot_flags.append(f'7-day commission ${T7[1]} is {round(100*T7[1]/P7[1])}% of the week before (${P7[1]})')
if B28[1] and T7[1] < 0.8 * B28[1] / 4: tot_flags.append(f'7-day commission ${T7[1]} is {round(100*T7[1]/(B28[1]/4))}% of the 4-week weekly average (${round(B28[1]/4,2)})')
if peak[0] and T7[1] < 0.6 * peak[0]: tot_flags.append(f'7-day commission is {round(100*T7[1]/peak[0])}% of the best week (${peak[0]}, week ending {peak[1]})')
# DAY ALARM (added Nov 12 2026: Mon Nov 9 closed at $94 / 7 orders vs $224 / 12 the Monday before and nothing fired,
# because REVENUE-WATCH.md promised a "<60% of the same weekday last week" alarm that was never coded, and the day
# sat 'partial' with '?' amounts). Checks the end day by ORDERS as well as dollars, so unknown amounts can't hide it.
HOL = {'2026-10-31', '2026-11-26', '2026-12-24', '2026-12-25', '2026-12-31', '2027-01-01'}
unk = {}
for f in files:
    d = os.path.basename(f)[:-5]
    if d in day: unk[d] = sum(1 for b in json.load(open(f)).get('brands', []) if not isinstance(b.get('commission'), (int, float)))
def dayflags(e):
    # Tiffany Dec 5 2026 8:18am: day-vs-same-weekday is worthless ("you're just comparing days"). The baseline is the
    # TRAILING 14-DAY DAILY AVERAGE (orders and dollars); a day well under it is the alarm, whatever the brand count.
    fl = []
    prev = [(e - dt.timedelta(i)).isoformat() for i in range(1, 15)]
    prev = [d for d in prev if d in day]
    if len(prev) < 7: return fl
    ro = sum(sumd([d])[0] for d in prev) / len(prev); rc = sum(sumd([d])[1] for d in prev) / len(prev)
    o, c = sumd([e.isoformat()])
    lab = e.strftime("%a %b %-d")
    if ro >= 5 and o < 0.6 * ro: fl.append(f'{lab}: {o} orders vs {ro:.1f}/day average of the last {len(prev)} days ({round(100*o/ro)}%)')
    if rc >= 100 and c < 0.6 * rc and not unk.get(e.isoformat()): fl.append(f'{lab}: ${c:.0f} vs ${rc:.0f}/day average ({round(100*c/rc)}%): a low day, check now')
    elif rc >= 100 and c < 0.6 * rc: fl.append(f'{lab}: ${c:.0f} known so far (+{unk[e.isoformat()]} orders with no amount yet) vs ${rc:.0f}/day average: likely low, check now')
    nb = len(day.get(e.isoformat(), {})); rb = sum(len(day[d]) for d in prev) / len(prev)
    if rb >= 6 and nb < 0.6 * rb: fl.append(f'{lab}: {nb} brands selling vs {rb:.1f}/day average: codes may not be populating, check now')
    return fl
day_flags = dayflags(end)
brands = sorted({k for d in day.values() for k in d})
try:  # every live partner shows on the ladder, zero-order ones as 'never ever sold' (Tiffany Dec 3 2026)
    _ct = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'config', 'code-truth.json')))
    for _k in _ct.get('pct', {}):
        _n = norm(_k)
        if _n not in brands and not any(_n.lower() in b.lower() or b.lower() in _n.lower() for b in brands): brands.append(_n)
    brands.sort()
except Exception: pass
# STATUS LADDER (Tiffany Dec 3 2026 2:47pm: not just 'never sells' - 'never ever sold' vs 'not sold in 7/14/30 days', and a WEEKLY AVERAGE
# of orders that should hold or rise; a falling one must be NOTICED and investigated the same day). Mini Mahjer moved to ShopMy Dec 3:
# its UpPromote rows stop being a sales signal, so it is tracked through ShopMy and never alarms as 'quiet' from UpPromote data.
SHOPMY_FROM = {'Mini Mahjer': '2026-12-03'}
first_day = min(day) if day else None
def weekly(b, n=6): return [sumd(rng(end - dt.timedelta(7 * i), 7), b)[0] for i in range(n)]  # newest week first
def ladder(b, o_ever, gap, wk):
    if b in SHOPMY_FROM and end.isoformat() >= SHOPMY_FROM[b]: return 'ShopMy-tracked (read ShopMy, not UpPromote)'
    if o_ever == 0: return f'never ever sold (since {first_day})'
    if gap is None: return 'never ever sold'
    if gap >= 30: return f'not sold in 30+ days (last {gap}d ago)'
    if gap >= 14: return f'not sold in 14+ days (last {gap}d ago)'
    if gap >= 7: return f'not sold in 7+ days (last {gap}d ago)'
    old = sum(wk[1:5]) / 4 if len(wk) >= 5 else 0
    if old and wk[0] < old * 0.8: return f'DECLINING: {wk[0]} orders this week vs {old:.1f}/week average of the 4 weeks before'
    if old and wk[0] > old * 1.2: return f'growing: {wk[0]} orders vs {old:.1f}/week average'
    return 'holding'
for b in brands:
    o7, c7 = sumd(last7, b); op, cp = sumd(prev7, b); o28, c28 = sumd(base28, b)
    wk = o28 / 4
    lastd = max((d for d in day if day[d].get(b, [0])[0] > 0 and dt.date.fromisoformat(d) <= end), default=None)
    gap = (end - dt.date.fromisoformat(lastd)).days if lastd else None
    rate = o28 / 28  # orders/day baseline
    fl = []
    if wk >= 2 and o7 < 0.5 * wk: fl.append(f'orders {o7} this week vs {wk:.1f}/week baseline ({round(100*o7/wk)}%)')
    if op >= 3 and o7 < 0.5 * op: fl.append(f'orders {o7} vs {op} the week before')
    if rate >= 0.3 and gap is not None and gap >= max(3, round(2.5 / rate)): fl.append(f'no order for {gap} days (usually ~{1/rate:.1f} days apart)')
    if c28/4 >= 40 and c7 < 0.5 * c28/4: fl.append(f'commission ${c7:.0f} this week vs ${c28/4:.0f}/week baseline ({round(100*c7/(c28/4))}%)')
    if cp >= 60 and c7 < 0.5 * cp: fl.append(f'commission ${c7:.0f} vs ${cp:.0f} the week before')
    if fl: out['flags'].append({'brand': b, 'why': fl})
    wk6 = weekly(b); o_ever = sum(v.get(b, [0])[0] for v in day.values()); status = ladder(b, o_ever, gap, wk6)
    if status.startswith('DECLINING'): fl.append(status); out['flags'].append({'brand': b, 'why': [status]}) if not any(f['brand'] == b for f in out['flags']) else None
    out['brands'].append({'status': status, 'weeklyOrders6': wk6, 'avg4wkOrders': round(sum(wk6[1:5]) / 4, 1), 'brand': b, 'last7': [o7, c7], 'prev7': [op, cp], 'base28_weekly': [round(wk, 1), round(c28/4, 2)], 'lastOrder': lastd, 'daysSince': gap})
print(f"BRAND WATCH through {out['end']}: last 7 days {T7[0]} orders / ${T7[1]} · week before {P7[0]} / ${P7[1]} · 4-week weekly avg {out['total']['base28_weekly'][0]} / ${out['total']['base28_weekly'][1]} · best week ${peak[0]} (ending {peak[1]})")
for t in tot_flags: print('TOTAL ALARM:', t)
for t in day_flags: print('DAY ALARM:', t)
for f in sorted(out['flags'], key=lambda f: -next(x['base28_weekly'][1] for x in out['brands'] if x['brand'] == f['brand'])):
    print('BRAND ALARM:', f['brand'], '·', '; '.join(f['why']))
print('STATUS LADDER (weekly orders, newest week first):')
for x in sorted(out['brands'], key=lambda x: (-x['avg4wkOrders'], x['brand'])): print(f"  {x['brand']}: {x['status']} | weeks {x['weeklyOrders6']} | 4-wk avg {x['avg4wkOrders']}")
out['totalFlags'] = tot_flags; out['dayFlags'] = day_flags
if a.json: json.dump(out, open(a.json, 'w'), indent=1)
