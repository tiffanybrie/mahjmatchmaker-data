"""Applied inside scripts/fym/auto/build.py (needs its put/tok): swaps the Table view rack drawing (D.tv.ro, what the saved match
card draws) for the 1500px cuts listed in config/fym-rack-sharp-dec30.json (made by sharp_bb.py). Idempotent."""


def apply(G):
    import json, base64, io
    from PIL import Image
    REPO, TV, R = G['REPO'], G['TV'], G['R']
    n = 0
    for key, fn in json.load(open(REPO + 'config/fym-rack-sharp-dec30.json')).items():
        K = 'xs' + G['key_id'](key)
        if key not in R or key not in TV.get('ro', {}) or ("data-fym=%27" + K + "%27") in TV['ro'][key] or "data-fym=%27xj" in TV['ro'][key]: continue  # xj = her Jan 1 picture, newer: never go back
        b = open(REPO + fn, 'rb').read(); w, h = Image.open(io.BytesIO(b)).size
        G['put'](K, 'data:image/webp;base64,' + base64.b64encode(b).decode(), w, h)
        TV['ro'][key] = G['tok'](K, w, h); n += 1
    # Tiffany Dec 30 11:45am: blonde tortoise & brass rack toned down to the beige and brown of the Miss Darling backs
    for key, fn in json.load(open(REPO + 'config/fym-rack-tone-dec30.json')).items():
        K = 'xt' + G['key_id'](key)
        if key not in R or key not in TV.get('ro', {}) or ("data-fym=%27" + K + "%27") in TV['ro'][key] or "data-fym=%27xj" in TV['ro'][key]: continue  # xj = her Jan 1 picture, newer: never go back
        b = open(REPO + fn, 'rb').read(); w, h = Image.open(io.BytesIO(b)).size
        G['put'](K, 'data:image/webp;base64,' + base64.b64encode(b).decode(), w, h)
        TV['ro'][key] = G['tok'](K, w, h); n += 1; print('rack re-toned (Dec 30):', key)
    print('sharp rack drawings (Dec 30):', n)
    return n
