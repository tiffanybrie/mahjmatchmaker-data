#!/usr/bin/env python3
"""NEW MUST BE PROVEN (Tiffany Dec 18 6:10am, Bespoke Dragon Periwinkle shown as new: "You've got to be able to understand the
difference between something that's new and something that's a restock"; Dec 18 errors B5).
An item may render in a New section of Brand Watch (Today / New this week / Just dropped) only with a recorded new_proof:
  {"kind": "store", "dates": {"<handle>": "YYYY-MM-DD"}}   the store's own published date (created if none), each within
                                                            WINDOW days of the item's date (a relisting is old, so it is a restock)
  {"kind": "email", "ref": "<the brand email: sender + date>"}   the brand's own launch email
  {"kind": "post", "link": "<the brand's own post URL>"}          the brand's own Instagram / Facebook post
  {"kind": "story", "link": ..., "screenshot": "<our saved copy>"} the brand's own story, only with the screenshot we saved
This only RECORDS proof where the store, the email or the post proves it; it never marks a restock (OLDLISTING in
site_brand_watch.py decides that). An item that cannot be proven keeps no proof and site_brand_watch.py leaves it out of the New sections.
usage: new_proof.py [--dry]      (scripts/checks/brand_watch_gate.py [13] fails a New-section item with no proof)"""
import json, re, sys, os, datetime, urllib.request, urllib.parse, concurrent.futures as cf
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
F = R + 'config/brand-watch-curated.json'; WINDOW = 21   # same 21 days as site_brand_watch.py OLDLISTING
NEWISH = lambda x: bool(x.get('new') or re.search(r'\bnew\b', x.get('what', ''), re.I))


def store_dates(url):
    """{handle: earliest created/published date} for a Shopify product URL, or None when the store cannot be read"""
    import urllib.parse as up
    u = up.unquote(url or ''); q = up.urlparse(u); path = up.parse_qs(q.query).get('redirect', [q.path])[0]
    m = re.search(r'/products/([^/?#&]+)', path)
    if not q.netloc or not m: return None
    h = q.netloc; hd = m.group(1); alt = h[4:] if h.startswith('www.') else 'www.' + h
    for H in (h, alt):
        try:
            p = json.loads(urllib.request.urlopen(urllib.request.Request(f'https://{H}/products/{hd}.json', headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read())['product']
            # published_at = when shoppers could first see it (a listing drafted weeks before launch is still new at launch);
            # a relisted / restocked product keeps its old published_at. created_at only when published_at is missing.
            v = p.get('published_at') or p.get('created_at')
            nv = max([x.get('created_at') or '' for x in p.get('variants', [])] or [''])
            return {hd: v[:10], '_newest_variant': nv[:10]} if v else None
        except Exception: continue
    return None


def proof_for(x):
    """(proof or None, 'restock' if the store's own dates say it is old)"""
    sk = (x.get('source_kind') or x.get('source') or '').lower(); src = x.get('source') or ''
    link = x.get('source_link') or ''
    for u in (link, x.get('url') or ''):
        if re.search(r'instagram\.com/(p|reel)/|facebook\.com/.+/(posts|videos)/', u): return {'kind': 'post', 'link': u}, None
    # a brand's own story disappears in 24 h: it proves the launch only with the screenshot we saved of it
    if re.search(r'instagram\.com/stories/', link) and re.search(r'/assets/launches/', x.get('img') or ''):
        return {'kind': 'story', 'link': link, 'screenshot': x['img']}, None
    if 'email' in sk and re.search(r'\d{1,2}/\d{1,2}|\d{4}-\d\d-\d\d', src): return {'kind': 'email', 'ref': src}, None
    if 'store' in sk or x.get('handles') or '/products/' in urllib.parse.unquote(x.get('buy') or x.get('url') or ''):
        day = (x.get('date') or x.get('found') or '')[:10]
        urls = [x.get('buy') or x.get('url')]
        if x.get('handles') and urls[0]:
            base = re.match(r'(https?://[^/?]+)', urls[0]); urls = [f'{base.group(1)}/products/{h}' for h in x['handles']] if base else urls
        got, nvs = {}, []
        for u in urls:
            s = store_dates(u)
            if s is None: return None, None
            nvs.append(s.pop('_newest_variant')); got.update(s)
        if not got or not day: return None, None
        lim = (datetime.date.fromisoformat(day) - datetime.timedelta(days=WINDOW)).isoformat()
        if all(v >= lim for v in got.values()): return {'kind': 'store', 'dates': got}, None
        # a new colourway added to an older listing: the variant's own created date is the proof
        if re.search(r'colou?rway|now (?:also )?in|new colou?r|edition', x.get('what', ''), re.I) and nvs and max(nvs) >= lim:
            return {'kind': 'store', 'dates': got, 'new_variant': max(nvs)}, None
        return None, None   # old listing: not proven new (site_brand_watch.py OLDLISTING decides restock)
    return None, None


if __name__ == '__main__':
    d = json.load(open(F)); todo = [x for s in ('this_week', 'just_dropped', 'coming_soon') for x in d[s] if NEWISH(x) and not x.get('new_proof') and not x.get('restock')]
    with cf.ThreadPoolExecutor(12) as ex: res = list(ex.map(proof_for, todo))
    n_p = n_u = 0
    for x, (p, _) in zip(todo, res):
        if p: x['new_proof'] = p; n_p += 1
        else: n_u += 1
    print(f'NEW PROOF: {n_p} proven, {n_u} not proven (left out of the New sections)')
    if '--dry' not in sys.argv: json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
