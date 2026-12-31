"""Link templates for partners that have NO product in the app yet (Dec 31 2026).

prep.py and build.py take a store's link form from an existing product of that store. A brand-new partner has none,
so its store was never scanned: Bloomjong (live Dec 22) sat with nothing in Find Your Mat-ch. This builds the same
template from config/partners-pipeline.json (store, code, affiliate link, page slug) so the first release brings the
whole store in, like any other partner.
"""
import json, urllib.parse


def seed_templates(repo, have_hosts, removed=()):
    nh = lambda h: (h or '').lower().removeprefix('https://').removeprefix('http://').split('/')[0].removeprefix('www.')
    out = {}
    try: pp = json.load(open(repo + 'config/partners-pipeline.json'))
    except Exception: return out
    for b in pp.get('brands', []):
        st, code, slug = b.get('store'), b.get('code'), b.get('slug')
        if not (b.get('approved') and st and code and slug) or b.get('brand') in removed: continue
        if 'LIVE' not in str(b.get('stage', '')).upper(): continue          # code page must be live first (code first)
        hh = nh(st)
        if hh in have_hosts: continue
        lk = urllib.parse.urlsplit(b.get('link') or '')
        ref = ('?' + lk.query) if lk.query else ''
        host = 'www.' + hh if st.startswith('www.') else hh
        red = urllib.parse.quote('/products/__seed__' + ref, safe='')
        out[hh] = dict(bn=b['brand'], b=b['brand'], u=f'https://{host}/discount/{code}?redirect={red}',
                       u0=f'https://{host}/products/__seed__', handle='__seed__',
                       dc=f'https://mahjmatchmaker.com/{slug}-discount-code', pa=True, nc=False, host=host, ncn=None, seed=True)
    return out
