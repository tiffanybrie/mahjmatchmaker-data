"""Applied inside scripts/fym/auto/build.py. Tiffany Jan 1 2027:
  3:30pm "that chartreuse ... is far too neon ... why don't we just recut the rack from this photo, from Peace Love Mahjong's own photo"
         -> Peace Love Chartreuse + Red straight racks from the store's own photo; the wavy Chartreuse in its own store photo's colour.
  3:33pm "the way that you render Bird and Bamboo's cream rack makes it look gray" -> Cream, White, Almond in Bird & Bamboo's painted-sample colour.
Small picture, big picture (hd map in the page) and Table view drawing all change together. Pictures: make_racks.py. Idempotent."""
import json, base64, io, os


def apply(G):
    from PIL import Image
    REPO, TV, R, h = G['REPO'], G['TV'], G['R'], G['h']
    C = json.load(open(REPO + 'config/fym-rack-color-jan01.json')); D = REPO + 'builder/fym_fix_jan01/racks/'; n = 0
    def uri(f):
        b = open(D + f, 'rb').read(); w, hh = Image.open(io.BytesIO(b)).size
        return 'data:image/webp;base64,' + base64.b64encode(b).decode(), w, hh
    a = 'x.r=Object.assign(x.r||{},'; i = h.index(a) + len(a); hd, e = json.JSONDecoder().raw_decode(h[i:])
    for key, r in C['racks'].items():
        if key not in R or R[key].get('im') == r['im']: continue
        u, w, hh = uri(r['sm']); G['put'](r['im'], u, w, hh); R[key]['im'] = r['im']; R[key]['hx'] = r.get('hx') or R[key].get('hx')
        hd[key] = 'file:' + (r.get('cdn') or C['cdn']) + r['hd']
        if key in TV.get('ro', {}):
            u, w, hh = uri(r.get('tv') or r['hd']); K = 'xj' + G['key_id'](key); G['put'](K, u, w, hh); TV['ro'][key] = G['tok'](K, w, hh)
        n += 1
    if n: G['h'] = h[:i] + json.dumps(hd, ensure_ascii=False, separators=(',', ':')) + h[i + e:]
    print('racks in true colour (Jan 1):', n); return n
