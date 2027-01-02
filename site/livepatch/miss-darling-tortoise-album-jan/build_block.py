"""Miss Darling Tortoise (Miss Mahjong) album page, Jan 2 2027. Her final order. From the Miss Darling Tortoise builder. Undated. Profile slides go at <!--PROFILE-CAROUSEL--> once she approves them.
Usage: build_block.py <image sha> <fym index.html>"""
import json, sys, re, html as H, urllib.parse as U
R = '/home/claude/mahjmatchmaker-data/'; HERE = R + 'site/livepatch/miss-darling-tortoise-album-jan/'
SHA, FYM = sys.argv[1], sys.argv[2]
h = open(FYM, encoding='utf-8').read(); i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8; D, _ = json.JSONDecoder().raw_decode(h[i:])
CDN = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{SHA}/'
e = lambda s: H.escape(s, quote=True)
man = {(c['brand'], c['mat']): c for c in json.load(open(R + 'assets/cards/miss-darling-tortoise/manifest.json'))['cards']}   # brand+name: two 'Pink Orchids' (Amanda Toppe, Sophie Clima)
_allspec = {(x['brand'], x['name']): x for x in json.load(open(R + 'scripts/albumcard/specs/miss-darling-tortoise_dec19.json'))['mats']}
_mo = json.load(open(R + 'assets/cards/miss-darling-tortoise/manifest.json'))['cards']  # Nov 26: page = manifest cards, manifest order
spec = [dict(_allspec[(c['brand'], c['mat'])], holiday=c['holiday']) for c in _mo]
for _x in spec:
    if _x['name'] == 'Buttercup Cherie Premium': _x['short'] = 'Buttercup Cherie'
rec = json.load(open(R + 'config/album-records/miss-darling-tortoise.json'))
NEWURL = {}
for v in rec.values() if isinstance(rec, dict) else []:
    pass
def walk(o):
    if isinstance(o, dict):
        if o.get('mat') and o.get('url'): NEWURL.setdefault(o['mat'], o['url'])
        for x in o.values(): walk(x)
    elif isinstance(o, list):
        for x in o: walk(x)
walk(rec)
NEWURL.update({'Northpoint Club': 'https://bougiemahjong.com/products/northpoint-club-mahjong-mat', 'Oxford Stripe': 'https://www.bespokemahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fdouble-sided-mat-double-the-fun-bespoke-x-brooks-brothers-oxford-classic', 'Oxford Classic Navy': 'https://www.bespokemahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fdouble-sided-mat-double-the-fun-bespoke-x-brooks-brothers-oxford-classic', 'Year of the Goat': 'https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fyear-of-the-goat-collection', 'Eaton Indigo': 'https://www.ozarkmahjongg.com/product-page/eaton-indigo-mat', 'Dark Blue Art Deco, Gold Geometric Fans': 'https://go.shopmy.us/p-102728926', 'Vegan Leather – Hunter Green': 'https://www.bambirdboutique.com/discount/MAHJMATCH?redirect=%2Fproducts%2Forigami-leather-mat%3Fvariant%3D67732658880821%26sca_ref%3D10069575.cf1ZUJEgbaOpCDgy', 'Pink & Blue Grandmillennial': 'https://www.etsy.com/listing/4527255793',
               'Chinoiserie Pastel Floral': 'https://www.etsy.com/listing/4497703295',
               'The Kerry (Glamourous)': 'https://www.etsy.com/listing/4610692079'})
FIXKEY = {'MCM Geo Bloom Blue': 'bambirdboutique.com/mcm-neoprene-mahjong-mats--geo-bloom-blue', 'Deco Dragon (Indigo)': 'www.bambirdboutique.com/deco-neoprene-mahjong-mat-copy-2?v=67663098282293', 'Deco Dragon (Lagoon)': 'www.bambirdboutique.com/deco-neoprene-mahjong-mat-copy-2?v=67663098315061', 'Deco Dragon (Mulberry)': 'www.bambirdboutique.com/deco-neoprene-mahjong-mat-copy-2?v=67663098347829', 'Sunday Sherbert Double-Sided Mahjong Mat – Leatherette 31.5"': 'mahjongregister.com/snowflake-reindeer-lodge-double-sided-leatherette-mahjong-mat-31-5-x-31-5-copy'}
PARTNERS = set(json.load(open(R + 'builder/fym_flags/nonpartner_allow.json'))['partners'])
RN = {v['n']: v for v in D['racks'].values()}
TILE_URL = 'https://missmahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fmiss-darling-mahjong-tile-set-tortoise%3Fref%3Dmahjmatch'
SET = 'Miss Darling Tortoise'
def plain(u):
    p = U.urlparse(u); q = U.parse_qs(p.query)
    return f'{p.scheme}://{p.netloc}' + q['redirect'][0] if '/discount/' in p.path and 'redirect' in q else u
def brandpg(m):
    p = U.urlparse((m or {}).get('dc') or '').path
    return p if p.endswith('-discount-code') else None
MISSR = []
OTHERURL = {}
for _k in ('deco-lagoon_nov07', 'deco-mulberry_nov07', 'deco-indigo_nov07', 'sunday-blues_nov21', 'sadie-jane_nov21'):
    try: _xs = json.load(open(R + f'scripts/albumcard/specs/{_k}.json'))['mats']
    except Exception: _xs = []
    for _x in _xs:
        if _x.get('url'): OTHERURL.setdefault(_x['name'], _x['url'])

RALIAS = {'Miss Mahjong Scalloped Iridescent Opal': 'Miss Mahjong Iridescent Opal Scalloped', 'Bam Bird Boutique Slate Blue': 'Bam Bird Boutique Slate Blue Wood', 'Bam Bird Boutique Indigo': 'Bam Bird Boutique Indigo Wood', 'Bam Bird Boutique Olive': 'Bam Bird Boutique Olive Green Wood', 'Peace Love Mahjong Acrylic Burl': 'Peace Love Mahjong Acrylic Burlwood'}
def rack(n):
    v = RN.get(n) or RN.get(RALIAS.get(n, ''))
    if not v: MISSR.append(n); return e(n)
    return f'<a href="{e(v["u"])}" target="_blank" rel="sponsored noopener">{e(n)}</a>'
def figure(n, s, hol):
    c = man[(s['brand'], s['name'])]
    m = D['mats'].get(c.get('fym') or s.get('fym') or '') or D['mats'].get(FIXKEY.get(s['name']) or '') or next((v for v in D['mats'].values() if v.get('n') == s['name'] and v.get('bn') == s['brand']), None)
    brand, mat, retired = s['brand'], s['name'], bool(s.get('retired') or c.get('retired_mat'))
    u = (m.get('u') if m else None) or NEWURL.get(mat) or s.get('url') or s.get('link') or OTHERURL.get(mat)
    
    if not u and brand == 'Oh My Mahjong' and (m or s.get('retired')): retired = True; u = 'x'
    if not u: print(f'SET ASIDE (no link): {mat}'); return ''
    partner = brand in PARTNERS or (m and m.get('pa'))
    pg = brandpg(m) if (m and partner) else None
    by = f'<a href="{pg}">{e(brand)}</a>' if pg else e(brand)
    ret = '<span class="mm3-ret">Retired</span>' if retired else ''
    _n = s.get('short') or mat
    _n = re.sub(r'(?i)^the\s+', '', _n); _n = re.sub(r'(?i)\s+mat\b(?=\s*-)', '', _n)
    label = _n if _n.lower().endswith(' mat') else _n + ' Mat'
    if brand == 'Mahjong Register': u = plain(u)
    if retired and brand == 'Oh My Mahjong':
        btn = f'<a class="mm3-btn" href="{e(D["mats"]["www.ohmymahjong.com/serendipity-mat-in-tube"]["u"].split("?")[0])}?redirect=%2Fcollections%2Fmats" target="_blank" rel="sponsored noopener">Shop Current OMM Mats</a>'
    else:
        btn = f'<a class="mm3-btn" href="{e(u)}" target="_blank" rel="sponsored noopener">Shop the {e(label)}</a>'
    if not partner: code = f'<span class="mm3-code" style="color:#8a8a8a">No code for {e(brand)}</span>'
    elif brand == 'Mahjong Register': code = '<span class="mm3-code">10% off at Mahjong Register with MAHJMATCH (excludes racks and other brands\' products)</span>'
    else: code = '<span class="mm3-code">code MAHJMATCH</span>'
    take = ''
    cap = 'Match the tiles: ' + ' · '.join(rack(x) for x in c['racks'])
    if c.get('mat_racks'): cap += '<br>Match the mat: ' + ' · '.join(rack(x) for x in c['mat_racks'])   # none this album (her Dec 10 note)
    alt = f'Miss Mahjong Miss Darling Tortoise mahjong tiles with {brand} {s.get("short") or mat} {"holiday " if hol else ""}mahjong mat'
    cls = 'mm3-c mm3-hc' if hol else 'mm3-c'
    return (f'<figure class="{cls}"><div class="mm3-im"><img src="{CDN}assets/cards/miss-darling-tortoise/{c["file"]}" data-lb="" alt="{e(alt)}" loading="lazy" width="750" height="938">'
            f'<a class="mm3-pin" href="#" target="_blank" rel="noopener" aria-label="Save to Pinterest">Save</a></div><figcaption>'
            f'<span class="mm3-n">{n:02d}</span><h3>{SET} + {e(s.get('short') or mat)}</h3><span class="mm3-by">Mat by {by}{ret}</span>{take}'
            f'<div class="mm3-l">{btn}{code}</div><div class="mm3-rk" style="margin-top:8px;font-size:.82em;line-height:1.55">{cap}</div></figcaption></figure>')

def CAROUSEL():   # her approved slides (Jan 2 2027 1:27am), first person, last one made for this page
    L = ['Miss Darling Tortoise dating profile', 'My colors', 'My faces', 'Racks I\'m into', 'My soulmate: China Cabinet', 'More Miss Mahjong matches', 'I like to play the field', '52 more matches', 'I\'ve been MAT-ched']
    F = ['01', '02', '03', '04', '05', '06', '07', '08', '09-album-page']
    imgs = ''.join(f'<img src="{CDN}assets/social/miss-darling-tortoise-launch/slides/{f}.jpg" data-lb="" alt="{e("Miss Darling Tortoise mahjong tiles: " + t)}" loading="lazy" width="1080" height="1350">' for f, t in zip(F, L))
    return ('<style>.mm3-car{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 14px;-webkit-overflow-scrolling:touch}'
            '.mm3-car img{flex:0 0 min(78vw,360px);width:min(78vw,360px);height:auto;border-radius:14px;scroll-snap-align:center;box-shadow:0 8px 22px rgba(6,40,90,.14)}</style>'
            '<section id="dating-profile" style="max-width:1100px;margin:26px auto 10px;padding:0 16px"><h2>Meet Miss Darling Tortoise</h2>'
            f'<p class="mm3-sub">The dating profile. Swipe to read all 9.</p><div class="mm3-car">{imgs}</div></section>')


main = [s for s in spec if not s.get('holiday')]; hol = [s for s in spec if s.get('holiday')]
assert len(main) + len(hol) == len(spec) == len(man)
SBCSS = """<style>
#miss-darling-tortoise-album .sb-note{font-size:15px;margin:14px 0 0}#miss-darling-tortoise-album .sb-note a{color:#b0466b;text-decoration:underline}
#miss-darling-tortoise-album .sb-top{max-width:980px;margin:56px auto 8px;padding:0 20px;text-align:center}
#miss-darling-tortoise-album .sb-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin:22px 0 18px}
#miss-darling-tortoise-album .sb-3 figure{margin:0}#miss-darling-tortoise-album .sb-3 img{width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 6px 18px rgba(31,58,107,.16)}
#miss-darling-tortoise-album .sb-3 figcaption{font-size:15px;line-height:1.3;margin-top:10px;color:#4a5a78}#miss-darling-tortoise-album .sb-3 b{display:block;color:#1f3a6b}
#miss-darling-tortoise-album .mm3-car{scrollbar-width:thin}
@media (max-width:767px){
#miss-darling-tortoise-album .mm3-hero{display:block!important;text-align:center!important;padding:0!important;margin:0!important}
#miss-darling-tortoise-album .mm3-hero-img{width:100%!important;margin:0 0 20px!important}
#miss-darling-tortoise-album .mm3-hero-img img{width:100%!important;height:auto!important;aspect-ratio:1/1;object-fit:cover!important;border-radius:18px!important;box-shadow:0 10px 26px rgba(31,58,107,.20)!important}
#miss-darling-tortoise-album .mm3-hero-t,#miss-darling-tortoise-album .mm3-hero .mm3-kicker,#miss-darling-tortoise-album .mm3-hero h1,#miss-darling-tortoise-album .mm3-hero .mm3-intro p,#miss-darling-tortoise-album .mm3-hero .mm3-cta{text-align:center!important}
#miss-darling-tortoise-album .mm3-hero .mm3-kicker{font-size:13px!important}
#miss-darling-tortoise-album .mm3-hero h1{font-size:34px!important;line-height:1.08!important;margin:6px 0 10px!important;text-wrap:balance}
#miss-darling-tortoise-album .mm3-hero .mm3-intro p{font-size:17px!important;line-height:1.45!important;margin:0 0 18px!important;text-wrap:pretty}
#miss-darling-tortoise-album .mm3-hero .mm3-cta{display:block!important;margin:0 0 12px!important}
#miss-darling-tortoise-album .mm3-hero .mm3-cta a.mm3-btn{display:block!important;width:100%!important;box-sizing:border-box;text-align:center!important;font-size:18px!important;line-height:1.2!important;padding:17px 12px!important;border-radius:999px!important;white-space:nowrap}
#miss-darling-tortoise-album .mm3-hero .mm3-cta a.sb-2{background:#fff!important;color:#1f3a6b!important;border:2px solid #1f3a6b!important;padding:15px 12px!important}
#miss-darling-tortoise-album .sb-note{font-size:15px;line-height:1.4;margin:4px 0 0}
#miss-darling-tortoise-album h2{font-size:28px!important;line-height:1.14!important;text-wrap:balance}
#miss-darling-tortoise-album .sb-top{margin:44px auto 0!important;padding:0!important}
#miss-darling-tortoise-album .sb-3{gap:10px;margin:16px 0 14px}#miss-darling-tortoise-album .sb-3 figcaption{font-size:13px;margin-top:8px}#miss-darling-tortoise-album .sb-3 img{border-radius:9px}
#miss-darling-tortoise-album .sb-top>p{font-size:16px!important;line-height:1.5!important}
#miss-darling-tortoise-album #dating-profile{margin:44px -4px 0!important;padding:0!important}
#miss-darling-tortoise-album .mm3-car img{flex:0 0 88%!important;width:88%!important}
}</style>"""
mfigs = ''.join(figure(n, s, False) for n, s in enumerate(main, 1)); hfigs = ''.join(figure(n, s, True) for n, s in enumerate(hol, 1))
nb = len({s['brand'] for s in spec}); t3 = main[:3]
top = f"My top mat picks for Miss Mahjong's Miss Darling Tortoise tiles are {t3[0]['name']} by {t3[0]['brand']}, {t3[1]['name']} by {t3[1]['brand']}, and {t3[2]['name']} by {t3[2]['brand']}."
tpl = open(R + 'site/livepatch/juniper-album-nov07/juniper-codeblock.html').read()
css = tpl[tpl.index('</style>') + 8:tpl.index('<div class="mm3" id="juniper-album">')]; lb = tpl[tpl.index('<div class="mm3-lb"'):]
HOLCSS = open(R + 'site/livepatch/missed-album-picks-nov07/holcss.html').read().strip()
CC = CDN + 'assets/colorcards/miss-darling-tortoise/00-miss-darling-tortoise-mahjong-tiles-'
rk = "Miss Mahjong's Blonde Tortoise & Brass racks match the backs, and their Opal & Brass racks pick up the pearls. Pistachio Scalloped brings out the green, and Peony Scalloped matches the blush bows."
body = (SBCSS + f'<div class="mm3" id="miss-darling-tortoise-album"><header class="mm3-hero mm3-hero-2"><div class="mm3-hero-img"><img src="{CDN}assets/covers/drafts-dec19/miss-darling-tortoise-cover.jpg" data-lb="" alt="Miss Mahjong Miss Darling Tortoise mahjong tiles" fetchpriority="high" width="1080" height="1350"></div>'
 '<div class="mm3-hero-t"><p class="mm3-kicker">Miss Mahjong</p><h1>Miss Darling Tortoise Mahjong Tile Matches</h1><div class="mm3-intro">'
 "<p>Blonde tortoise backs and soft white faces, with bows, bangles, horses and cross-stitch in red, cobalt, green and blush.</p></div>"
 f'<p class="mm3-cta"><a class="mm3-btn mm3-btn-l sb-2" href="{e(TILE_URL)}" target="_blank" rel="sponsored noopener">Shop the Miss Darling Tortoise tiles</a></p>'
 '<p class="sb-note">Code <strong>MAHJMATCH</strong> saves at <a href="/miss-mahjong-discount-code">Miss Mahjong</a>. Other brands\' codes are on the cards.</p></div></header>'
 '<section class="mm3-faq sb-top"><h2>What mats match Miss Darling Tortoise mahjong tiles?</h2>'
 + '<div class="sb-3">' + ''.join(f'<figure><img src="{CDN}assets/cards/miss-darling-tortoise/{man[(x["brand"], x["name"])]["file"]}" data-lb="" alt="{e("Miss Darling Tortoise mahjong tiles with " + x["brand"] + " " + x["name"] + " mat")}" width="750" height="938"><figcaption><b>{e(x["name"])}</b>{e(x["brand"])}</figcaption></figure>' for x in t3) + '</div>'
 + f'<p>{e(top)} See all {len(spec)} matches from {nb} brands below, each with rack picks.</p></section>'
 '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
   {"@type": "Question", "name": "What mats match Miss Darling Tortoise mahjong tiles?", "acceptedAnswer": {"@type": "Answer", "text": top}},
   {"@type": "Question", "name": "What racks match Miss Darling Tortoise mahjong tiles?", "acceptedAnswer": {"@type": "Answer", "text": rk}}]}) + '</script>'
 '<!--PROFILE-CAROUSEL-->'
 '<section class="mm3-guides"><h2>Colors &amp; racks</h2><div class="mm3-gg">'
 f'<figure class="mm3-g"><picture><source media="(max-width: 640px)" srcset="{CC}color-guide-mobile.jpg"><img src="{CC}tile-edit-moodboard.jpg" data-lb="" alt="Miss Darling Tortoise mahjong tiles color card: blonde tortoise backs, white faces, and red, cobalt, green and blush artwork, with rack and mat matches" loading="lazy"></picture>'
 f'<figcaption><strong>The Tile Edit</strong><p>Blonde tortoise backs, a blue-gray middle layer and white faces, with artwork in red, cobalt, green, blush, sage gray and brown. {e(rk)}</p></figcaption></figure>'
 '<style>.mm3-gg>.mm3-g:has(img[src*="tile-edit-moodboard"]){grid-column:1/-1}.mm3-gg>.mm3-g:has(img[src*="tile-edit-moodboard"]) figcaption{max-width:860px;margin:0 auto;padding:20px 26px 12px;font-size:16px}</style></div></section>\n'
 f'<section id="mat-matches"><h2>Mat matches for Miss Darling Tortoise</h2><p class="mm3-sub">My favorite mats for Miss Darling Tortoise, top picks first. Tap any photo to see it bigger.</p><div class="mm3-grid">{mfigs}</div></section>'
 f'{HOLCSS}<section class="mm3-hol" id="holiday-matches"><h2>Holiday matches for Miss Darling Tortoise</h2><p class="mm3-sub">Christmas, Hanukkah and winter mats for Miss Darling Tortoise, with rack picks. See more on the <a href="/holiday-mahjong-matches">Holiday Matches</a> page.</p><div class="mm3-grid">{hfigs}</div></section>'
 '<p class="mm3-foot">Code <strong>MAHJMATCH</strong> saves at our partner brands. Try <a href="/find-your-match">Find Your Mat-ch</a>, browse more <a href="/mahjong-tile-matches">tile match albums</a> or see our <a href="/mahjong-discount-codes">mahjong discount codes</a>.</p></div>')
body = body.replace('<!--PROFILE-CAROUSEL-->', CAROUSEL(), 1)
band = open(R + 'site/livepatch/album-fym-band-dec08/band-sunday-tile-set.html').read()
band = re.sub(r'mahjmatchmaker-data@[0-9a-f]{40}/assets/albums/fym-band/sunday-tile-set', f'mahjmatchmaker-data@{SHA}/assets/albums/fym-band/miss-darling-tortoise', band)
band = band.replace('match Sunday</p>', 'match Miss Darling Tortoise</p>').replace('Now match <span class="mmx-nw">Sunday yourself</span>', 'Now match Miss Darling Tortoise <span class="mmx-nw">yourself</span>').replace('A Sunday on', 'A Miss Darling Tortoise on').replace('Another Sunday match', 'Another Miss Darling Tortoise match').replace('Sunday tiles in', 'Miss Darling Tortoise tiles in').replace('see Sunday on', 'see Miss Darling Tortoise on').replace('Match Sunday in', 'Match them in').replace('href="https://www.mahjmatchmaker.com/find-your-match"', 'href="https://www.mahjmatchmaker.com/find-your-match?set=miss-miss-darling-tortoise"')
if 'ALBUM-FYM-BAND' not in band: band = '<!-- ALBUM-FYM-BAND START -->\n' + band + '\n<!-- ALBUM-FYM-BAND END -->\n'
body = body.replace('<section id="mat-matches">', band + '<section id="mat-matches">', 1)
FLIP = open(R + 'site/livepatch/album-flip-dec18/album-flip-layer.html').read()
out = css + body + lb + '\n' + FLIP
_vis = re.sub(r'(?:href|src|srcset)="[^"]*"', '', out)
bad = [m.start() for m in re.finditer(r'(?i)juniper|beaumont|year of the goat|oasis|\bpremium\b|neoprene|leatherette', _vis)]
for b in bad: print('WORD:', _vis[max(0,b-60):b + 50].replace('\n',' '))
from html.parser import HTMLParser as _HP
class _P(_HP):
    def __init__(s): super().__init__(); s.n=0
    def handle_starttag(s,t,a): s.n += t=='div'
    def handle_endtag(s,t): s.n -= t=='div'
_p=_P(); _p.feed(css + body + lb); assert _p.n == 0, ('unbalanced divs', _p.n)
sys.path.insert(0, R + 'scripts/albums'); import evergreen as _eg; _eg.guard(css + body, ())
open(HERE + 'miss-darling-tortoise-codeblock.html', 'w').write(out)
urls = sorted(set(re.findall(r'https://cdn\.jsdelivr\.net/gh/[^"\s)]+', css + body))); open(HERE + 'urls.txt', 'w').write('\n'.join(urls) + '\n')
print(len(re.findall(r'<figure class="mm3-c', out)), 'cards:', len(main), '+', len(hol), 'holiday;', nb, 'brands;', len(urls), 'urls;', len(out), 'bytes'); print('racks with no link:', sorted(set(MISSR)))
