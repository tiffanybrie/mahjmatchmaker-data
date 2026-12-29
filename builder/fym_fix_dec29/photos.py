"""Applied inside scripts/fym/auto/build.py (needs its put/tok/webp_uri): swaps in the corrected mat and tile photos listed in
config/fym-photo-fixes-dec29.json, once (the record is marked fx)."""


def apply(G):
    REPO, M, T = G['REPO'], G['M'], G['T']
    import json, os
    from PIL import Image
    man = json.load(open(REPO + 'config/fym-photo-fixes-dec29.json')); d = REPO + 'config/fym-photo-fixes-dec29/'
    n = [0, 0]
    for key, fn in man['mats'].items():
        o = M.get(key)
        if o is None or o.get('fx') == 'dec29': continue
        big = Image.open(d + fn).convert('RGB'); t150 = big.copy(); t150.thumbnail((150, 150), Image.LANCZOS)
        G['mcmax'] += 1; F = f"m/{G['mcmax']}.webp"; FK = 'xf' + G['key_id'](key); TK = 'xt' + G['key_id'](key)
        G['put'](FK, G['webp_uri'](big, 80), big.width, big.height); G['put'](TK, G['webp_uri'](t150, 74), t150.width, t150.height)
        G['MCSEED'][F] = G['tok'](FK, big.width, big.height)
        o.update(f=F, th=TK, w=big.width, h=big.height, fx='dec29'); n[0] += 1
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
    print('photo fixes dec29: mats', n[0], 'tile photos', n[1])
    return n
