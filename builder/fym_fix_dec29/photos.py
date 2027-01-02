"""Applied inside scripts/fym/auto/build.py (needs its put/tok/webp_uri): swaps in the corrected mat and tile photos listed in
config/fym-photo-fixes-dec29.json, once (the record is marked fx)."""


def apply(G):
    REPO, M, T = G['REPO'], G['M'], G['T']
    import json, os
    from PIL import Image
    man = json.load(open(REPO + 'config/fym-photo-fixes-dec29.json')); d = REPO + 'config/fym-photo-fixes-dec29/'
    n = [0, 0]
    for key, fn in man['mats'].items():
        o = M.get(key); tag = man.get('redo', {}).get(key, 'dec29')   # redo: a later re-cut of a mat already swapped
        if o is None or o.get('fx') == tag: continue
        big = Image.open(d + fn).convert('RGB'); t150 = big.copy(); t150.thumbnail((150, 150), Image.LANCZOS)
        G['mcmax'] += 1; F = f"m/{G['mcmax']}.webp"; FK = 'xf' + G['key_id'](key); TK = 'xt' + G['key_id'](key)
        G['put'](FK, G['webp_uri'](big, 80), big.width, big.height); G['put'](TK, G['webp_uri'](t150, 74), t150.width, t150.height)
        G['MCSEED'][F] = G['tok'](FK, big.width, big.height)
        o.update(f=F, th=TK, w=big.width, h=big.height, fx=tag); n[0] += 1
    # Table view measurements (corner affine cv, peel-corner mirror pf) belong to the OLD photo of every swapped mat: drop them and
    # show the flat photo as a full table. Runs for all listed mats, also ones swapped by an earlier release (idempotent).
    tv = G['TV']; n_tv = 0
    for key in man['mats']:
        if key not in M or not str(M[key].get('fx')).startswith('dec29'): continue
        hit = [tv[x].pop(key, None) for x in ('cv', 'pf') if key in tv.get(x, {})]
        if hit:
            n_tv += 1
            if tv['cls'].get(key) == 'B': tv['cls'][key] = 'A'; tv.get('why', {}).pop(key, None)
    for key in man.get('flat_now', []):   # Jan 2 2027: a mat that had no flat photo has one now, so it joins Table view
        if key in M and tv['cls'].get(key) == 'C': tv['cls'][key] = 'A'; tv.get('why', {}).pop(key, None)
    print('photo fixes dec29: Table view measurements cleared for', n_tv, 'mats')
    for key, fn in man['tiles'].items():
        o = T.get(key)
        if o is None or o.get('fx') == 'dec29': continue
        sq = Image.open(d + fn).convert('RGB'); PK = 'xp' + G['key_id'](key)
        G['put'](PK, G['webp_uri'](sq, 72), sq.width, sq.height); o.update(pile=PK, fx='dec29'); n[1] += 1
    for key, v in man.get('cards', {}).items():   # match card: swipe photo + its circle crop (gate [44], matched by file name)
        o = T.get(key)
        if o is None or str(o.get('cf', '')).endswith(v['cf']): continue
        import shutil
        for f in (v['full'], v['cf']): shutil.copy(d + f, f"{G['OUT']}/{G['TAG']}/{f}")
        o.update(full=G['PIN'] + f"{G['TAG']}/{v['full']}", cf=G['PIN'] + f"{G['TAG']}/{v['cf']}")
    for key, v in man.get('src', {}).items():   # our own tile picture replaced the brand photo: keep the lock's source in step
        if key in T: T[key]['src'] = v
    print('photo fixes dec29: mats', n[0], 'tile photos', n[1])
    return n
