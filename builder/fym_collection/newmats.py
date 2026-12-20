#!/usr/bin/env python3
"""'New for my tiles' data (docs/fym/MY-COLLECTION-SPEC.md section 5): which mats arrived recently, and when.
A mat is new if it was not in the app at the BASE release; its date is the first later release that has it.
Writes builder/fym_collection/newmats.json {"since": BASE date, "m": {mat id: "YYYY-MM-DD"}}.
The daily auto release adds its own new mats with that day's date (scripts/fym/auto: build.py calls add_today()).

usage: newmats.py <date>=<index.html> ... (oldest first; the first is the BASE; full or split pages)
       e.g. newmats.py 2026-12-02=/tmp/coll/old/old-fym-v125-4.html 2026-12-10=/tmp/fsp/site-app/fym-v125-17/index.html \
                       2026-12-18=/tmp/fsp/site-app/fym-v125-24/index.html 2026-12-19=/tmp/fymauto/build/index.html"""
import os, sys, json, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'newmats.json')
KEEP_DAYS = 60   # older than this stops being "new"


def mats(path):
    sys.path.insert(0, os.path.join(HERE, '..'))
    import fym_dsplit
    h = open(path, encoding='utf-8').read()
    if '/*FYMLAZY*/' in h: h = fym_dsplit.full_html(h)
    i = h.index('const D=') + 8
    D, _ = json.JSONDecoder().raw_decode(h[i:])
    return D['mats']


def load():
    try: return json.load(open(OUT))
    except Exception: return {'since': '', 'm': {}}


def prune(d, today=None):
    t = datetime.date.fromisoformat(today) if today else datetime.date.today()
    d['m'] = {k: v for k, v in d['m'].items() if (t - datetime.date.fromisoformat(v)).days <= KEEP_DAYS}
    return d


def add_today(ids, today=None):
    """the daily release: mats it added today are new as of today"""
    d = load(); today = today or datetime.date.today().isoformat()
    for k in ids:
        d['m'].setdefault(k, today)
    json.dump(prune(d, today), open(OUT, 'w'), indent=0, sort_keys=True)
    return d


def build(pairs):
    sets = [(d, set(k for k, v in mats(p).items())) for d, p in pairs]
    base = sets[0][1]; first = {}
    for k in sets[-1][1]:
        if k in base: continue
        for d, s in sets[1:]:
            if k in s: first[k] = d; break
    d = {'since': pairs[0][0], 'm': first}
    json.dump(d, open(OUT, 'w'), indent=0, sort_keys=True)
    return d


def js():
    """the line the page carries (patch.py): window.COLLNEW = {id: date}"""
    d = prune(load())
    return 'window.COLLNEW=' + json.dumps(d['m'], separators=(',', ':'), sort_keys=True) + ';window.COLLNEWS=' + json.dumps(d['since']) + ';'


if __name__ == '__main__':
    pairs = [a.split('=', 1) for a in sys.argv[1:]]
    d = build(pairs)
    from collections import Counter
    print('NEWMATS', len(d['m']), 'since', d['since'], dict(Counter(d['m'].values())))
