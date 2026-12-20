"""Oasis album -> FYM (Main Dec 19 9:55pm, docs/FOR-REBUILD.md): her live album /oasis-mahjong-tile-matches (48 cards, her final order in
assets/cards/oasis/manifest.json, from scripts/albumcard/specs/oasis_nov24.json) becomes the oasis set's Tiffany's-match list (m) in manifest
order, album link set, cat off. Racks per card from the manifest (her Dec 19 1:21pm call: Oh My Mahjong Pink Quartz + Bam Bird Boutique
Lagoon Wood), after the mat's own lead racks (gate [36]). Same method as builder/fym_fix_dec06/beaumont_picks.py; locks.json sets.oasis.m
follows D like every album wiring. apply(h) -> (h, report, m). usage: oasis_album.py <in.html> <out.html> [--locks]"""
import sys, os, json, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
ALBUM = 'https://www.mahjmatchmaker.com/oasis-mahjong-tile-matches'
nz = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower().replace('&', 'and'))
ALBUM_PHOTO = 'assets/tiles/album/oasis.jpg'
BBR = {'Bam Bird Boutique Lagoon Wood': 'www.bambirdboutique.com/wooden-mahjong-rack-pusher-set?v=53275469938997'}


def apply(h):
    i = h.index('const D=') + 8; D, e = json.JSONDecoder().raw_decode(h[i:]); e += i
    M, RK = D['mats'], D['racks']
    RN = {}
    for k, r in RK.items(): RN.setdefault(nz((r.get('bn') or '') + ' ' + (r.get('n') or '')), k); RN.setdefault(nz(r.get('n')), k)
    NB = {}
    for k, o in M.items(): NB.setdefault((nz(o['n']), nz(o.get('bn'))), []).append(k)
    def mat(c):
        if c.get('fym') in M: return c['fym']
        nm = re.sub(r'\s*\(retired\)', '', c['mat'])
        for key in [(nz(nm), nz(c['brand'])), (nz(c['mat']), nz(c['brand']))]:
            if len(NB.get(key, [])) == 1: return NB[key][0]
        cand = [k for k, o in M.items() if nz(o.get('bn')) == nz(c['brand']) and nz(o['n']) and (nz(nm) in nz(o['n']) or nz(o['n']) in nz(nm))]
        return cand[0] if len(cand) == 1 else None
    def rack(n):
        if n in BBR and BBR[n] in RK: return BBR[n]
        return RN.get(nz(n))
    MOK = {(a['set'], a['key']) for a in json.load(open(R + 'builder/fym_flags/m_hidden_ok.json'))['allowed']}
    s = next(x for x in D['sets'] if x['slug'] == 'oasis')
    C = sorted(json.load(open(R + 'assets/cards/oasis/manifest.json'))['cards'], key=lambda c: c.get('order', 0))
    m, seen, rep = [], set(), {'cards': len(C), 'added': 0, 'not_in_app': [], 'hidden': [], 'racks_missing': []}
    for c in C:
        k = mat(c)
        if not k: rep['not_in_app'].append(f"{c['mat']} ({c['brand']})"); continue
        if M[k].get('hid') and ('oasis', k) not in MOK:
            # one card per design (twins12519): a hidden listing points at its design's visible card (the one whose tw lists it,
            # else the same brand's visible mat whose name starts the hidden one's: "Peony Sociale Premium" -> "Peony Sociale")
            kept = [x for x, o in M.items() if not o.get('hid') and any(t[1] == k for t in (o.get('tw') or []))] or \
                   [x for x, o in M.items() if not o.get('hid') and o.get('bn') == M[k].get('bn') and nz(o['n']) and nz(M[k]['n']).startswith(nz(o['n']))]
            if len(kept) != 1: rep['hidden'].append(f"{c['mat']} ({c['brand']})"); continue
            rep.setdefault('twin', []).append(f"{c['mat']} ({c['brand']}) -> {M[kept[0]]['n']}"); k = kept[0]
        if k in seen: continue
        seen.add(k)
        rr = [rack(n) for n in c.get('racks') or []]
        rep['racks_missing'] += [n for n, x in zip(c.get('racks') or [], rr) if not x or x not in RK]
        rk = list(dict.fromkeys(list((D.get('lm') or {}).get(k) or []) + [x for x in rr if x in RK]))
        m.append([k, rk]); rep['added'] += 1
    rep['racks_missing'] = sorted(set(rep['racks_missing']))
    s['m'] = m; s['album'] = ALBUM; s['cat'] = False
    # gate [1]: an album set's tile photo is its album photo, locked. assets/tiles/album/oasis.jpg is byte-identical to the
    # live FYM photo (assets/tiles/v1233/oasis.jpg), so full/pile stay; only src names the album copy.
    t = D['tiles'][s['tile']]; t['src'] = ALBUM_PHOTO
    rep['tile_lock'] = {'set': s['name'], 'src': ALBUM_PHOTO, 'full': t['full'], 'pile': t.get('pile'), '_key': s['tile']}
    return h[:i] + json.dumps(D, separators=(',', ':'), ensure_ascii=False) + h[e:], rep, m


def lock(m, tl=None):
    L = json.load(open(R + 'builder/fym_flags/locks.json')); L.setdefault('sets', {}).setdefault('oasis', {})['m'] = m
    if tl: tl = dict(tl); L['tiles'][tl.pop('_key')] = tl
    json.dump(L, open(R + 'builder/fym_flags/locks.json', 'w'), indent=1, ensure_ascii=False)


if __name__ == '__main__':
    h, rep, m = apply(open(sys.argv[1]).read()); open(sys.argv[2], 'w').write(h)
    if '--locks' in sys.argv: lock(m, rep.get('tile_lock'))
    print(json.dumps(rep, indent=1, ensure_ascii=False))
