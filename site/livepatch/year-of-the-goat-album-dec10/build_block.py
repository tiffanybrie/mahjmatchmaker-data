import sys
"""Year of the Goat (Oh My Mahjong) album page code block, Dec 10 2026, from the Beaumont builder (OMM first, cross-brand, holiday).
Tiffany round 2 DONE Dec 10 11:24am (review db v577): her order = OMM #1-21 (Year of the Goat mat first; #15 LoveShackFancy Fleur is in her OMM
batch), non-OMM #22-59, holiday after. NO mat racks this album (her note); tile racks + her rack disclaimer stay.
UNDATED (Tiffany Dec 9 3:10pm, permanent): no date, year, launch/preorder wording or pill anywhere; launch timing lives in the ledger.
Set section (her Dec 10 round-1 note): what's special about the collection, incl. the lavender lacquered collector's chest + the set photos.
Words of hers used verbatim: the rack disclaimer, and the caption line "52 Pantone colors, exquisite floral details, and a lavender lacquered chest."
Usage: python3 build_block.py <image sha> <fym index.html>  -> year-of-the-goat-codeblock.html + urls.txt"""
import json, sys, re, html as H, urllib.parse as U
R = '/home/claude/mahjmatchmaker-data/'; HERE = R + 'site/livepatch/year-of-the-goat-album-dec10/'
SHA, FYM = sys.argv[1], sys.argv[2]
h = open(FYM, encoding='utf-8').read(); i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8; D, _ = json.JSONDecoder().raw_decode(h[i:])
CDN = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{SHA}/'
e = lambda s: H.escape(s, quote=True)
man = {(c['brand'], c['mat']): c for c in json.load(open(R + 'assets/cards/year-of-the-goat/manifest.json'))['cards']}   # brand+name: two 'Pink Orchids' (Amanda Toppe, Sophie Clima)
_allspec = {(x['brand'], x['name']): x for x in json.load(open(R + 'scripts/albumcard/specs/year-of-the-goat_dec09.json'))['mats']}
_mo = json.load(open(R + 'assets/cards/year-of-the-goat/manifest.json'))['cards']  # Nov 26: page = manifest cards, manifest order
spec = [dict(_allspec[(c['brand'], c['mat'])], holiday=c['holiday']) for c in _mo]
rec = json.load(open(R + 'config/album-records/year-of-the-goat.json'))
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
NEWURL.update({'Year of the Goat': 'https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fyear-of-the-goat-collection', 'Eaton Indigo': 'https://www.ozarkmahjongg.com/product-page/eaton-indigo-mat', 'Dark Blue Art Deco, Gold Geometric Fans': 'https://go.shopmy.us/p-102728926', 'Vegan Leather – Hunter Green': 'https://www.bambirdboutique.com/discount/MAHJMATCH?redirect=%2Fproducts%2Forigami-leather-mat%3Fvariant%3D67732658880821%26sca_ref%3D10069575.cf1ZUJEgbaOpCDgy', 'Pink & Blue Grandmillennial': 'https://www.etsy.com/listing/4527255793',
               'Chinoiserie Pastel Floral': 'https://www.etsy.com/listing/4497703295',
               'The Kerry (Glamourous)': 'https://www.etsy.com/listing/4610692079'})
FIXKEY = {'Deco Dragon (Indigo)': 'www.bambirdboutique.com/deco-neoprene-mahjong-mat-copy-2?v=67663098282293', 'Deco Dragon (Lagoon)': 'www.bambirdboutique.com/deco-neoprene-mahjong-mat-copy-2?v=67663098315061', 'Deco Dragon (Mulberry)': 'www.bambirdboutique.com/deco-neoprene-mahjong-mat-copy-2?v=67663098347829', 'Sunday Sherbert Double-Sided Mahjong Mat – Leatherette 31.5"': 'mahjongregister.com/snowflake-reindeer-lodge-double-sided-leatherette-mahjong-mat-31-5-x-31-5-copy'}
PARTNERS = set(json.load(open(R + 'builder/fym_flags/nonpartner_allow.json'))['partners'])
RN = {v['n']: v for v in D['racks'].values()}
TILE_URL = 'https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fyear-of-the-goat-collection'  # not in Find Your Mat-ch yet (1.25.18 = the rebuild); same code-link form as every OMM set
SET = 'Year of the Goat'
def plain(u):
    p = U.urlparse(u); q = U.parse_qs(p.query)
    return f'{p.scheme}://{p.netloc}' + q['redirect'][0] if '/discount/' in p.path and 'redirect' in q else u
def brandpg(m):
    p = U.urlparse((m or {}).get('dc') or '').path
    return p if p.endswith('-discount-code') else None
MISSR = []
OTHERURL = {}
for _k in ('deco-lagoon_nov07', 'deco-mulberry_nov07', 'deco-indigo_nov07', 'sadie-jane_nov21'):
    try: _xs = json.load(open(R + f'scripts/albumcard/specs/{_k}.json'))['mats']
    except Exception: _xs = []
    for _x in _xs:
        if _x.get('url'): OTHERURL.setdefault(_x['name'], _x['url'])

RALIAS = {'Bam Bird Boutique Indigo': 'Bam Bird Boutique Indigo Wood', 'Bam Bird Boutique Olive': 'Bam Bird Boutique Olive Green Wood', 'Peace Love Mahjong Acrylic Burl': 'Peace Love Mahjong Acrylic Burlwood'}
def rack(n):
    v = RN.get(n) or RN.get(RALIAS.get(n, ''))
    if not v: MISSR.append(n); return e(n)
    return f'<a href="{e(v["u"])}" target="_blank" rel="sponsored noopener">{e(n)}</a>'
def figure(n, s, hol):
    c = man[(s['brand'], s['name'])]
    m = D['mats'].get(c.get('fym') or s.get('fym') or '') or D['mats'].get(FIXKEY.get(s['name']) or '') or next((v for v in D['mats'].values() if v.get('n') == s['name'] and v.get('bn') == s['brand']), None)
    brand, mat, retired = s['brand'], s['name'], bool(s.get('retired') or c.get('retired_mat'))
    u = (m.get('u') if m else None) or NEWURL.get(mat) or s.get('url') or OTHERURL.get(mat)
    
    if not u and brand == 'Oh My Mahjong' and (m or s.get('retired')): retired = True; u = 'x'
    if not u: print(f'SET ASIDE (no link): {mat}'); return ''
    partner = brand in PARTNERS or (m and m.get('pa'))
    pg = brandpg(m) if (m and partner) else None
    by = f'<a href="{pg}">{e(brand)}</a>' if pg else e(brand)
    ret = '<span class="mm3-ret">Retired</span>' if retired else ''
    label = mat if mat.lower().endswith(' mat') else mat + ' Mat'
    if brand == 'Mahjong Register': u = plain(u)
    if retired and brand == 'Oh My Mahjong':
        btn = f'<a class="mm3-btn" href="{e(D["mats"]["www.ohmymahjong.com/serendipity-mat-in-tube"]["u"].split("?")[0])}?redirect=%2Fcollections%2Fmats" target="_blank" rel="sponsored noopener">Shop Current OMM Mats</a>'
    else:
        btn = f'<a class="mm3-btn" href="{e(u)}" target="_blank" rel="sponsored noopener">Shop the {e(label)}</a>'
    if not partner: code = f'<span class="mm3-code" style="color:#8a8a8a">No code for {e(brand)}</span>'
    elif brand == 'Mahjong Register': code = '<span class="mm3-code">10% off at Mahjong Register with MAHJMATCH (excludes racks and other brands\' products)</span>'
    else: code = '<span class="mm3-code">code MAHJMATCH</span>'
    take = ('<div class="mm3-take"><p>Her own mat: Oh My Mahjong made it for the Year of the Goat collection.</p></div>'
            if mat == 'Year of the Goat' else '')
    cap = 'Match the tiles: ' + ' · '.join(rack(x) for x in c['racks'])
    if c.get('mat_racks'): cap += '<br>Match the mat: ' + ' · '.join(rack(x) for x in c['mat_racks'])   # none this album (her Dec 10 note)
    alt = f'Oh My Mahjong Year of the Goat mahjong tiles with {brand} {mat} {"holiday " if hol else ""}mahjong mat'
    cls = 'mm3-c mm3-hc' if hol else 'mm3-c'
    return (f'<figure class="{cls}"><div class="mm3-im"><img src="{CDN}assets/cards/year-of-the-goat/{c["file"]}" data-lb="" alt="{e(alt)}" loading="lazy" width="750" height="938">'
            f'<a class="mm3-pin" href="#" target="_blank" rel="noopener" aria-label="Save to Pinterest">Save</a></div><figcaption>'
            f'<span class="mm3-n">{n:02d}</span><h3>{SET} + {e(mat)}</h3><span class="mm3-by">Mat by {by}{ret}</span>{take}'
            f'<div class="mm3-l">{btn}{code}</div><div class="mm3-rk" style="margin-top:8px;font-size:.82em;line-height:1.55">{cap}</div></figcaption></figure>')

def CAROUSEL(key, setname, slides):
    imgs = ''.join(f'<img src="{CDN}assets/social/{key}-launch/intro-framed/{s}.jpg" data-lb="" alt="{setname} dating profile, slide {i+1}" loading="lazy">' for i, s in enumerate(slides))
    return ('<style>.mm3-car{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 14px;-webkit-overflow-scrolling:touch}'
            '.mm3-car img{flex:0 0 min(78vw,360px);width:min(78vw,360px);height:auto;border-radius:14px;scroll-snap-align:center;box-shadow:0 8px 22px rgba(6,40,90,.14)}</style>'
            f'<section id="dating-profile" style="max-width:1100px;margin:26px auto 10px;padding:0 16px"><h2>Meet {setname}</h2>'
            f'<p class="mm3-sub">Her dating profile: swipe through to meet her colors, her best features, the racks she is into and her soulmate mat.</p>'
            f'<div class="mm3-car">{imgs}</div></section>')

main = [s for s in spec if not s.get('holiday')]; hol = [s for s in spec if s.get('holiday')]
# Dec 6 7:20pm (Tiffany): an Oh My Mahjong collab (e.g. 'In Full Bloom (Oh My Mahjong x Tuckernuck)') belongs in the OMM section
omm, cross = main[:21], main[21:]   # Tiffany Dec 10: 'OMM matches 1-21. Non OMM Matches 22-58' (her #15 LoveShackFancy Fleur sits in her OMM batch)
assert omm[0]['name'] == 'Year of the Goat' and all(x['brand'] != 'Oh My Mahjong' for x in cross)
assert len(omm) + len(cross) + len(hol) == len(spec) == len(man)

ofigs = ''.join(figure(n, s, False) for n, s in enumerate(omm, 1))
cfigs = ''.join(figure(n, s, False) for n, s in enumerate(cross, 22))   # her numbering continues: 22, 23, ...
hfigs = ''.join(figure(n, s, True) for n, s in enumerate(hol, 1))
nb = len({s['brand'] for s in spec}); top3 = main[:3]
top = (f"My top mat picks for Oh My Mahjong's Year of the Goat tiles are {top3[0]['name']} by {top3[0]['brand']}, "
       f"{top3[1]['name']} by {top3[1]['brand']}, and {top3[2]['name']} by {top3[2]['brand']}.")
tpl = open(R + 'site/livepatch/juniper-album-nov07/juniper-codeblock.html').read()
css = tpl[tpl.index('</style>') + 8:tpl.index('<div class="mm3" id="juniper-album">')]
lb = tpl[tpl.index('<div class="mm3-lb"'):]
HOLCSS = open(R + 'site/livepatch/missed-album-picks-nov07/holcss.html').read().strip()
CC = CDN + 'assets/colorcards/year-of-the-goat/00-year-of-the-goat-mahjong-tiles-'
BG = ''
DISC = ("Racks are not required. If you choose to use Oh My Mahjong's 18.5-inch racks, your walls will extend past the racks, "
        "but you can fit 14 of these tiles onto an 18.5-inch rack.")   # Tiffany's disclaimer, verbatim
PG = CDN + 'assets/albums/year-of-the-goat/page/year-of-the-goat-'
SETPICS = [('collection', 'The Year of the Goat collection: the lavender lacquered chest, the Year of the Goat mat and the tiles'),
           ('chest-open', 'The lavender lacquered collector\'s chest, open, with the tiles in its tray'),
           ('drawer-flowers', 'A drawer of the chest with the flower tiles'),
           ('chest-goat-side', 'The side of the chest with its goat medallion'),
           ('wood-backs', 'Year of the Goat tiles: white faces on natural wood backs'),
           ('SPLIT', 'Year of the Goat tiles: the faces beside the natural wood backs')]
SPLIT = CDN + 'assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5.jpg'
setgal = ''.join(f'<figure class="mm3-g"><img src="{SPLIT if k == 'SPLIT' else PG + k + '.jpg'}" data-lb="" alt="{e(a)}" loading="lazy"><figcaption><p>{e(a)}</p></figcaption></figure>' for k, a in SETPICS)
SPLIT = CDN + 'assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5.jpg'
body = (
 f'<div class="mm3" id="year-of-the-goat-album"><header class="mm3-hero mm3-hero-2"><div class="mm3-hero-img"><img src="{CDN}assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg" data-lb="" alt="Oh My Mahjong Year of the Goat mahjong tiles" fetchpriority="high"></div>'
 '<div class="mm3-hero-t"><p class="mm3-kicker">Oh My Mahjong</p><h1>Year of the Goat Mahjong Tile Matches</h1><div class="mm3-intro">'
 "<p>Oh My Mahjong's Year of the Goat: 52 Pantone colors, exquisite floral details, and a lavender lacquered chest. White faces with peonies, peacock feathers and a flowered goat joker sit on natural wood backs. "
 'My top Oh My Mahjong matches come first, starting with the Year of the Goat mat from the collection, then matches from more brands and a holiday section. '
 'Tap any photo to see it bigger, and use code MAHJMATCH to save at our partner brands.</p></div>'
 f'<p class="mm3-cta"><a class="mm3-btn mm3-btn-l" href="{e(TILE_URL)}" target="_blank" rel="sponsored noopener">See Year of the Goat at Oh My Mahjong</a>'
 '<span>Save with <a href="/oh-my-mahjong-discount-code">Oh My Mahjong discount code</a> <strong>MAHJMATCH</strong></span></p></div></header>'
 '<section class="mm3-faq" style="max-width:860px;margin:28px auto 8px;padding:0 20px;text-align:center"><h2>What mats match Year of the Goat mahjong tiles?</h2>'
 f'<p>{e(top)} Below are {len(spec)} Year of the Goat mat matches from {nb} brands, and counting: {len(omm)} in my top Oh My Mahjong section, {len(cross)} from other brands and {len(hol)} for the holidays, each with rack picks and a link to shop.</p></section>'
 '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
   {"@type": "Question", "name": "What mats match Year of the Goat mahjong tiles?", "acceptedAnswer": {"@type": "Answer", "text": top + " Save at partner brands with code MAHJMATCH."}},
   {"@type": "Question", "name": "Do Year of the Goat tiles fit on mahjong racks?", "acceptedAnswer": {"@type": "Answer", "text": DISC}}]}) + '</script>'
 '<section class="mm3-guides" id="the-set"><h2>The Year of the Goat collection</h2>'
 '<p class="mm3-sub" style="max-width:860px;margin:0 auto 14px">The tiles come in a lavender lacquered collector&rsquo;s chest with drawers for the tiles, and the collection includes its own Year of the Goat mat. '
 'The faces are white with peonies, peacock feathers, bamboo and a flowered goat joker; the backs are natural wood, so the faces bring the color and the wood goes with almost any mat.</p>'
 f'<div class="mm3-gg">{setgal}</div></section>'
 '<section class="mm3-guides"><h2>Colors &amp; racks</h2><div class="mm3-gg">'
 f'<figure class="mm3-g"><picture><source media="(max-width: 640px)" srcset="{CC}color-guide-mobile.jpg"><img src="{CC}tile-edit-moodboard.jpg" data-lb="" '
 'alt="Oh My Mahjong Year of the Goat mahjong tiles color card: oak wood backs under white faces in pink, lilac, plum, spring green, blue and sky blue, with rack and mat matches" loading="lazy"></picture>'
 '<figcaption><strong>The Tile Edit</strong><p>Natural oak wood backs under white faces in pink, lilac, plum, spring green, blue and sky blue. '
 "My Fair Mahjong's Macaron Purple and Miss Mahjong's Cornflower Blue Scalloped racks pick up the lilac and blue in the faces.</p></figcaption></figure>"
 '<style>.mm3-gg>.mm3-g:has(img[src*="tile-edit-moodboard"]){grid-column:1/-1}.mm3-gg>.mm3-g:has(img[src*="tile-edit-moodboard"]) figcaption{max-width:860px;margin:0 auto;padding:20px 26px 12px;font-size:16px}</style>'
 '</div>'
 f'<p class="mm3-rk-note" style="max-width:860px;margin:18px auto 0;padding:14px 20px;border-radius:14px;background:#fff7f0;text-align:center;font-size:.95em"><strong>About racks:</strong> {e(DISC)}</p></section>\n' +
 f'<section id="top-omm-matches"><h2>Top Oh My Mahjong matches</h2><p class="mm3-sub">My favorite Oh My Mahjong mats for Year of the Goat, starting with her own mat. More matches from other brands are below.</p><div class="mm3-grid">{ofigs}</div></section>'
 f'<section id="cross-brand-matches"><h2>Year of the Goat across more brands</h2><p class="mm3-sub">More mat brands that match Year of the Goat, my top picks first. Tap any photo to see it bigger.</p><div class="mm3-grid">{cfigs}</div></section>'
 f'{HOLCSS}<section class="mm3-hol" id="holiday-matches"><h2>Holiday matches for Year of the Goat</h2><p class="mm3-sub">Christmas and winter mats for Year of the Goat, with rack picks. '
 'See more holiday matches on the <a href="/holiday-mahjong-matches">Holiday Matches</a> page.</p>'
 f'<div class="mm3-grid">{hfigs}</div></section>'
 '<p class="mm3-foot">Shop Year of the Goat at Oh My Mahjong. Save with code <strong>MAHJMATCH</strong>. Try <a href="/find-your-match">Find Your Mat-ch</a>, browse more <a href="/mahjong-tile-matches">tile match albums</a> or see our <a href="/mahjong-discount-codes">mahjong discount codes</a>.</p></div>')
out = BG + css + body + lb
_vis = re.sub(r'(?:href|src|srcset)="[^"]*"', '', out)   # visible text + alt only (shop URLs keep the brands' handles)
bad = [m.start() for m in re.finditer(r'(?i)juniper|beaumont|\blily\b|neoprene|leatherette', _vis)]
assert not bad, _vis[bad[0] - 80:bad[0] + 80]
from html.parser import HTMLParser as _HP
class _P(_HP):
    V={'img','br','hr','meta','link','input','source','wbr'}
    def __init__(s): super().__init__(); s.n=0
    def handle_starttag(s,t,a): s.n += t=='div'
    def handle_endtag(s,t): s.n -= t=='div'
_p=_P(); _p.feed(out); assert _p.n == 0, ('unbalanced divs', _p.n)  # Nov 23: a missing </div> swallowed the page's button block and hid the whole album
import importlib.util as _iu, html as _H
_src = open(R + 'scripts/checks/album_launch_wording.py').read(); _pat = _src[_src.index('MON = '):_src.index('fails = []')]
_ns = {'re': re}; exec('ALLOW = re.compile(r"December 1994|Shop button are available now", re.I)\n' + _pat, _ns)
_txt = ' '.join(_H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', ' ', re.sub(r'https?://\\S+', ' ', out), flags=re.S))).split())
_hit = next((m for m in _ns['PAT'].finditer(_txt)), None)
assert not _hit, ('DATE / LAUNCH WORDING on the album page (Tiffany Dec 9: never)', _txt[max(0, _hit.start() - 60):_hit.end() + 30])
assert 'mm3-launch' not in out
import sys as _s_eg; _s_eg.path.insert(0, R + 'scripts/albums'); import evergreen as _eg; _eg.guard(out, ('December 1994',))   # Dec 18: album pages are evergreen, refused at build time
open(HERE + 'year-of-the-goat-codeblock.html', 'w').write(out)
urls = sorted(set(re.findall(r'https://cdn\.jsdelivr\.net/gh/[^"\s)]+', out)))
open(HERE + 'urls.txt', 'w').write('\n'.join(urls) + '\n')
print(len(re.findall(r'<figure class="mm3-c', out)), 'cards:', len(omm), 'OMM +', len(cross), 'cross-brand +', len(hol), 'holiday;', nb, 'brands;', len(urls), 'cdn urls;', len(out), 'bytes')
print('racks with no link:', sorted(set(MISSR)))
import subprocess as _sp
_r=_sp.run([sys.executable,'scripts/checks/album_block_urls.py',HERE+'year-of-the-goat-codeblock.html'])
if _r.returncode: print('DO NOT PASTE: some image URLs fail (re-pin to a commit jsDelivr serves)')
