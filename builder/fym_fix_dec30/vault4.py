"""Tiffany Dec 30 2026 9:09am: "Yes, I want Shangri-La, Preppy Soiree, Lilac Soiree, and Spring Love in the app. That's crazy that they
weren't in there." Four retired Oh My Mahjong sets that have a live album but were never in Find Your Mat-ch.
Data: config/fym-vault-sets.json (photo = the album's own tile photo; back = the set's colour-card back; m = the album page's matches).
Called from build.py section 2 with its globals; adds each set once, then the normal new-set steps (colour rank, rack rank, groups) run.
Also points config/album-fym-sets.json at the new slugs, only when the sets really are in this build."""
import os


def apply(g):
    D, T, M, R, S, TV, REPO = (g[k] for k in ('D', 'T', 'M', 'R', 'S', 'TV', 'REPO'))
    Image, kmeans, put, webp_uri, key_id = (g[k] for k in ('Image', 'kmeans', 'put', 'webp_uri', 'key_id'))
    V = g['jload'](REPO + 'config/fym-vault-sets.json')['items']; done = []
    todo = {sl: v for sl, v in V.items() if not any(s['slug'] == sl for s in S)}
    for sl, v in todo.items():                       # check everything first: nothing half-added
        assert os.path.exists(REPO + v['photo']), v['photo']; assert 'ret:' + sl not in T, sl
    for sl, v in todo.items():
        full = Image.open(REPO + v['photo']).convert('RGB'); full.thumbnail((1000, 1000), Image.LANCZOS)
        full.save(f"{g['OUT']}/{g['TAG']}/{sl}.jpg", quality=88)
        q = min(full.size); sq = full.crop(((full.width - q) // 2, (full.height - q) // 2, (full.width + q) // 2, (full.height + q) // 2)).resize((170, 170), Image.LANCZOS)
        key = 'ret:' + sl; pk = 'ap' + key_id(key); put(pk, webp_uri(sq, 70), 170, 170)
        T[key] = dict(full=g['PIN'] + f"{g['TAG']}/{sl}.jpg", n=v['name'], bn=v['brand'], u=v['album'], dc='', pa=False, nc=False, rt=True, pile=pk,
                      src=v['photo'], tw=.87, oos=1, so=1, lg=0)
        lm = D.get('lm') or {}                      # gate [36]: her own rack picks for a mat lead, then the album page's racks
        ms = [[k, list(dict.fromkeys([*(lm.get(k) or []), *[r for r in rs if r in R]]))] for k, rs in v['m'] if k in M and not M[k].get('hid')]
        tm = next(s for s in S if s.get('tile') == 'ret:lola')
        s = {k: x for k, x in tm.items() if k not in ('cr', 'fp', 'fz', 'sb', 'hid', 'bsw')}
        s.update(slug=sl, name=v['name'], maker=v['brand'], tile=key, tc=v['back'], m=ms, album=v['album'], tag='', rank=list(tm['rank']), cr=[])
        S.append(s); g['new_sets'].append(len(S) - 1)
        TV['backs'][sl] = {'b': v['back']}
        g['groups'][v['group']].append(v['name'])
        g['CO_SETS'][sl] = {'sw': kmeans(full, 6, .05, (120, 100), .82), 'tone': None, 'src': 'album tile photo (vault set)', 'back': v['back']}
        th = full.copy(); th.thumbnail((240, 240))
        g['SUM']['added'].append({'kind': 'Tile set', 'brand': v['brand'], 'name': v['name'] + ' (retired)', 'key': key, 'url': v['album'],
                                  'change': 'Added to the app (retired set, has an album)', 'cls': None, 'img': g['jpg_uri'](th, 70), 'slug': sl})
        done.append(f"{v['name']} ({len(ms)} matches)")
    if done:
        import sys
        sys.path.insert(0, REPO + 'builder/fym_fix_oct21'); import album_order as _AO
        D['ao'] = _AO.compute(D)[0]                  # gate [16]: her picks follow the live album order
        lp = REPO + 'builder/fym_flags/locks.json'; L = g['jload'](lp)
        for sl, v in todo.items(): L['tiles'].setdefault('ret:' + sl, {'set': v['name'], 'src': v['photo']})   # gate [1]: the album photo is locked
        g['jsave'](lp, L)
        p = REPO + 'config/album-fym-sets.json'; A = g['jload'](p)
        for sl in todo:
            if sl in A['colorcards']: A['colorcards'][sl] = sl
        g['jsave'](p, A)
        X = g['jload'](REPO + 'config/fym-backs-exceptions.json')
        for sl in todo: X['exceptions'][sl] = {'reason': 'retired solid-back set: plain back colour from its colour card', 'by': 'vault4 (Tiffany Dec 30)', 'date': g['TODAY'].isoformat()}
        g['jsave'](REPO + 'config/fym-backs-exceptions.json', X)
    print('HER FIX vault4: ' + (', '.join(done) or 'already in the app'))
