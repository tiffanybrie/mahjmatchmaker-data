"""hq_albums: every album review page SENT or REPUBLISHED lands on HQ Albums in the same run (Tiffany Dec 10 10:53am:
Year of the Goat round 2 was sent but never showed on her HQ Albums tab; the helpers put it on hq/now only).

HQ Albums = HQ artifact 5f9eff6f-cb0b-483a-a292-78d3967a86ef, db doc hq/albums:
  rows[]  : {name, link, need, date, you:true}          what her Albums tab shows on top
  items[] : {name, link, detail, group:"yes", kind, order, owner:"claude", stage:"review-sent", round, set, updated}
  rowsAt, updatedAt                                       set on every write

Usage (same run that sends the review page, right after publishing it):
  python3 scripts/albumreview/hq_albums.py plan <set>
        prints the row + item to write (from config/album-records/<set>.json) and the steps
  python3 scripts/albumreview/hq_albums.py mark <set> --version <hq/albums version returned by db_write>
        records rec.hq_albums = {at, round, url, version}: the proof album_gate [10g] reads
  python3 scripts/albumreview/hq_albums.py snapshot <db_get as_file output>
        writes docs/status/hq-albums-snapshot.json (rows + items name/link/stage/round), so the gate checks HQ itself
  python3 scripts/albumreview/hq_albums.py check [<set>]
        [10g] PASS/FAIL "review page not on HQ Albums" (also run by album_gate --in-progress and the rebuild sweep)
"""
import json, os, re, sys, glob, datetime as dt
R = os.environ.get('MM_REPO') or ('/home/claude/mahjmatchmaker-data/' if os.path.isdir('/home/claude/mahjmatchmaker-data') else os.getcwd().rstrip('/') + '/')
SNAP = 'docs/status/hq-albums-snapshot.json'


def _t(s):
    try:
        t = dt.datetime.fromisoformat(str(s).replace('Z', '+00:00'))
        return t if t.tzinfo else t.replace(tzinfo=dt.timezone(dt.timedelta(hours=-5)))
    except Exception:
        return None


def last_send(rec):
    """(time, round, url) of the newest review send on record, or None. Reads review.sent (round 1),
    review.round<N>_sent, review.sends[{at, round}], review_sent / review_url (older records)."""
    rv = rec.get('review') if isinstance(rec.get('review'), dict) else {}
    url = rv.get('url') or rec.get('review_url')
    sends = []
    if rv.get('sent'): sends.append((_t(rv['sent']), 1))
    for k, v in rv.items():
        m = re.fullmatch(r'round(\d+)_sent', k)
        if m and v: sends.append((_t(v), int(m.group(1))))
    for s in rv.get('sends') or []:
        if isinstance(s, dict) and s.get('at'): sends.append((_t(s['at']), int(s.get('round') or 1)))
    if rec.get('review_sent'): sends.append((_t(rec['review_sent']), 1))
    sends = [s for s in sends if s[0]]
    if not url or not sends: return None
    t, r = max(sends)
    return t, r, url


def records():
    out = {}
    for f in sorted(glob.glob(R + 'config/album-records/*.json')):
        if 'backup' in f: continue
        try: out[os.path.basename(f)[:-5]] = json.load(open(f))
        except Exception: pass
    return out


def live_sets():
    try: return set(json.load(open(R + 'docs/status/live-albums.json')).get('live', []))
    except Exception: return set()


CLOSED = {'live', 'archived', 'cancelled', 'done', 'launched'}


def problems(only=None):
    """[10g] For every album whose newest review send is waiting on her (not live, last round not done):
    rec.hq_albums must be at/after that send, same url, same round; and when the HQ snapshot is newer than
    the send, that url must be in rows[] (you:true) and in items[] with stage review-sent and that round."""
    snap = {}
    try: snap = json.load(open(R + SNAP))
    except Exception: pass
    st = _t(snap.get('at')) if snap else None
    live = live_sets(); bad = []
    for s, rec in records().items():
        if only and s != only: continue
        ls = last_send(rec)
        if rec.get('live') or s in live or str(rec.get('status', '')).startswith('CANCELLED'): continue
        if not ls:
            if re.search(r'REVIEW (PAGE )?SENT', str(rec.get('status', ''))):
                bad.append(f"[10g] {s}: status says the review page was sent but the record has no review.url + review.sent: write them so HQ Albums can be checked")
            continue
        t, rnd, url = ls
        rr = rec.get('rounds') or []
        if rr and rr[-1].get('done') and len(rr) >= rnd:
            continue  # her round is answered and no newer round sent: nothing waiting on HQ Albums
        m = re.search(r'ROUND (\d+) REVIEW SENT', str(rec.get('status', '')))
        if m and int(m.group(1)) > rnd:
            bad.append(f"[10g] {s}: status says ROUND {m.group(1)} REVIEW SENT but the record has no review.round{m.group(1)}_sent: write it (ISO time) so HQ Albums can be checked")
            continue
        h = rec.get('hq_albums') or {}
        ht = _t(h.get('at'))
        why = None
        if not ht: why = 'no hq_albums proof on the record'
        elif ht < t: why = f"hq_albums written {h.get('at')} is older than the review send {t.isoformat()}"
        elif h.get('url') != url: why = f"hq_albums url {h.get('url')} is not the review url {url}"
        elif int(h.get('round') or 0) < rnd: why = f"hq_albums says round {h.get('round')}, review is round {rnd}"
        if not why and st and st >= t:
            row = [r for r in snap.get('rows', []) if r.get('link') == url and r.get('you')]
            # Dec 10 1:30pm sweep: Main moved Goat to stage 'launch-ready' at round 3 (album final, round 3 = social OK). Any open
            # stage counts; only a closed one (live/archived/cancelled/done) means the send is not in front of her.
            it = [i for i in snap.get('items', []) if i.get('link') == url and str(i.get('stage') or '') not in CLOSED]
            if not row: why = 'HQ Albums rows[] has no you:true row with this link (snapshot ' + snap.get('at', '?') + ')'
            elif not it: why = 'HQ Albums items[] has no open item with this link (snapshot ' + snap.get('at', '?') + ')'
            elif int(it[0].get('round') or 1) < rnd: why = f"HQ Albums item says round {it[0].get('round') or 1}, review is round {rnd}"
        if why:
            bad.append(f"[10g] {s}: review page not on HQ Albums (round {rnd}, sent {t.strftime('%b %d %H:%M')}): {why}. "
                       f"Fix: python3 scripts/albumreview/hq_albums.py plan {s}")
    return bad


def plan(s):
    rec = records().get(s) or sys.exit(f'no record config/album-records/{s}.json')
    ls = last_send(rec) or sys.exit(f'{s}: no review send on record (review.url + review.sent / round<N>_sent)')
    t, rnd, url = ls
    name = rec.get('name') or s
    print(json.dumps({'row': {'name': f'{name}, round {rnd}', 'link': url, 'need': f'Review page round {rnd}: <what changed>. Look it over, tap Done.', 'date': 'now', 'you': True},
                      'item': {'name': name, 'link': url, 'detail': f'REVIEW PAGE ROUND {rnd} SENT {t.strftime("%b %d %-I:%M%p")} ET: <cards, what changed>. Look it over, tap Done.',
                               'group': 'yes', 'kind': 'tile set album', 'owner': 'claude', 'stage': 'review-sent', 'round': rnd, 'set': s, 'updated': '<now Z>'}}, indent=1))
    print(f"""STEPS (same run, before you report the page as sent):
 1. db_get hq/albums (slug 5f9eff6f-cb0b-483a-a292-78d3967a86ef); replace the row/item with this link (or add them; item matched by set or link);
    rowsAt + updatedAt = now; db_write merge with ifVersion.
 2. python3 scripts/albumreview/hq_albums.py mark {s} --version <the version db_write returned>
 3. commit config/album-records/{s}.json""")


def mark(s, version):
    p = R + f'config/album-records/{s}.json'
    rec = json.load(open(p))
    ls = last_send(rec) or sys.exit(f'{s}: no review send on record')
    rec['hq_albums'] = {'at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z'),
                        'round': ls[1], 'url': ls[2], 'version': int(version)}
    json.dump(rec, open(p, 'w'), indent=1, ensure_ascii=False)
    print(f'{s}: hq_albums = {rec["hq_albums"]}')


def snapshot(path):
    d = None
    for l in open(path):
        l = l.strip()
        if l.startswith('{'):
            o = json.loads(l); d = o.get('data', o)
    keep = lambda x, ks: {k: x.get(k) for k in ks if k in x}
    out = {'at': d.get('updatedAt') or d.get('rowsAt'), 'rowsAt': d.get('rowsAt'),
           'rows': [keep(r, ('name', 'link', 'date', 'you')) for r in d.get('rows', [])],
           'items': [keep(i, ('name', 'link', 'stage', 'round', 'set', 'updated')) for i in d.get('items', []) if i.get('link')]}
    os.makedirs(R + 'docs/status', exist_ok=True)
    json.dump(out, open(R + SNAP, 'w'), indent=1, ensure_ascii=False)
    print(f'wrote {SNAP}: {len(out["rows"])} rows, {len(out["items"])} items, at {out["at"]}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == 'plan': plan(a[1])
    elif a[0] == 'mark': mark(a[1], a[a.index('--version') + 1])
    elif a[0] == 'snapshot': snapshot(a[1])
    elif a[0] == 'check':
        b = problems(a[1] if len(a) > 1 else None)
        print('\n'.join(b) if b else 'HQ ALBUMS PASS [10g]: every review page waiting on her is on HQ Albums')
        sys.exit(1 if b else 0)
    else: sys.exit(__doc__)
