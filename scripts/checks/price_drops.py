"""Price drops at every partner store (Tiffany Jan 1 2027 4:58pm: Miss Mahjong's Winter Berry mat was 50% off and she never heard).
A markdown = the store's own "was" price (compare_at_price / sale price) above today's price on a tile set, mat or rack.
usage: price_drops.py            read every store, print what is NEW since the last run, save config/price-drops.json
       price_drops.py --no-save  print only. A store that does not answer is printed as NOT READ, never as "no sales"."""
import json, re, sys, os, time, urllib.request, concurrent.futures as cf
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'; F = R + 'config/price-drops.json'
CFG = json.load(open(R + 'config/price-drop-stores.json')); OLD = json.load(open(F)) if os.path.exists(F) else {'drops': {}}
WORDS = re.compile(r'\bmats?\b|tile|racks?\b|pusher', re.I); SKIP = re.compile(r'gift card|sticker|\btee\b|shirt|sweatshirt|class\b|lesson', re.I)
def get(u):
    for t in range(2):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read())
        except Exception as e: err = e; time.sleep(3)
    raise err
def shopify(dom):
    out = {}; n = 0
    for pg in range(1, 12):
        ps = get(f'https://{dom}/products.json?limit=250&page={pg}')['products']; n += len(ps)
        for p in ps:
            if SKIP.search(p['title']) or not (WORDS.search(p['title']) or WORDS.search(p.get('product_type') or '')): continue
            for v in p['variants']:
                was, now = float(v.get('compare_at_price') or 0), float(v['price'])
                if was > now > 0 and v.get('available'):
                    t = p['title'] + ('' if v['title'] == 'Default Title' else ' / ' + v['title']); k = f"{dom}/{p['handle']}"
                    if k not in out or now < out[k]['now']: out[k] = {'name': t, 'was': was, 'now': now, 'pct': round(100 * (1 - now / was)), 'url': f"https://{dom}/products/{p['handle']}"}
        if len(ps) < 250: break
    if not n: raise Exception('no products')
    return out
def sqsp(dom, paths):
    out = {}; n = 0
    for c in paths:
        u = f'https://{dom}{c}?format=json'
        for _ in range(12):
            d = get(u); its = d.get('items') or []; n += len(its)
            for p in its:
                for v in (p.get('structuredContent') or {}).get('variants') or []:
                    if v.get('onSale'):
                        was, now = v['price'] / 100, v['salePrice'] / 100
                        if was > now > 0: out[dom + p['fullUrl']] = {'name': p['title'], 'was': was, 'now': now, 'pct': round(100 * (1 - now / was)), 'url': f"https://{dom}{p['fullUrl']}"}
            pg = d.get('pagination') or {}
            if not pg.get('nextPage'): break
            u = f"https://{dom}{pg['nextPageUrl']}" + ('&' if '?' in pg['nextPageUrl'] else '?') + 'format=json'
    if not n: raise Exception('no products')
    return out
def one(s):
    try: return s, (sqsp(s['domain'], s['paths']) if s.get('paths') else shopify(s['domain'])), None
    except Exception as e: return s, None, str(e)[:80]
with cf.ThreadPoolExecutor(6) as ex: res = list(ex.map(one, CFG['stores']))
new, drops, dead = [], {}, []
for s, d, err in res:
    if d is None:
        dead.append(f"{s['brand']} ({err})"); drops.update({k: v for k, v in OLD['drops'].items() if v['brand'] == s['brand']}); continue
    for k, v in d.items():
        v.update(brand=s['brand'], big=bool(s.get('big')), first_seen=OLD['drops'].get(k, {}).get('first_seen') or time.strftime('%Y-%m-%d')); drops[k] = v
        o = OLD['drops'].get(k)
        if not o or v['now'] < o['now']: new.append(v)
new.sort(key=lambda v: (not v['big'], v['brand'], -v['pct']))
for b in dict.fromkeys(v['brand'] for v in new):
    L = [v for v in new if v['brand'] == b]; print(('BIG BRAND, TELL HER TODAY: ' if L[0]['big'] and max(v['pct'] for v in L) >= 20 else '') + f'{b}: {len(L)} new markdown(s)')
    for v in L[:12]: print(f"   ${v['now']:g} (was ${v['was']:g}, {v['pct']}% off)  {v['name']}  {v['url']}")
    if len(L) > 12: print(f'   ... and {len(L) - 12} more')
print('price drops: %d live, %d new, %d stores read' % (len(drops), len(new), len(res) - len(dead))); [print('NOT READ:', x) for x in dead]
if '--no-save' not in sys.argv: json.dump({'read_at': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'not_read': dead, 'drops': drops}, open(F, 'w'), indent=1, ensure_ascii=False)
