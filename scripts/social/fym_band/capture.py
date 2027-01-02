#!/usr/bin/env python3
"""Album-page Find Your Mat-ch ad: all per-album pieces from the current app. Built for Beaumont Dec 30 2026.
usage: capture.py <set-slug>   (PAIRS below: add the album's mats + a CONTRASTING rack each; first two become the match cards unless CARDS set)
Renders the SAME pinned build visitors get (site-app/live.json on fym-site-preview) from jsDelivr, so it does not depend on
mahjmatchmaker.com, which answers 429 to cloud browsers. Out: assets/albums/fym-band/<slug>/{card-a,card-b,screen-poster}.jpg + screen.mp4"""
import sys, io, json, base64, subprocess, urllib.request
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[3]; SLUG = sys.argv[1]; OUT = R / 'assets/albums/fym-band' / SLUG; OUT.mkdir(parents=True, exist_ok=True)
PAIRS = {'beaumont': [('Jade', 'Carrara Rack & Pusher Set'), ('Hawthorne', 'Blond Tortoise Rack and Pusher Set'), ('Hampton', 'Oh My Mahjong Tortoise Shell'),
                      ('Palomino', 'Blue Lace Agate Rack and Pusher Set'), ('Serendipity', 'Blond Tortoise Rack and Pusher Set')],
         # Year of the Goat: the round-3 pairs from Dec 10 (album mats only, contrasting racks; the Goat mat keeps her own lilac pick)
         'year-of-the-goat': [('Year of the Goat', 'Macaron Purple'), ('Anastasia', 'Cornflower Blue Scalloped'), ('Flor de Oro', 'Macaron Pink'),
                              ('Chantilly', 'Macaron Purple'), ('Jade', 'Peace Love Mahjong Pink')],
         # her album order from the top, in her album's own racks (never scalloped with Sunday Blues)
         'sunday-blues': [('Highland Heritage Plaid', 'Peace Love Mahjong Oak'), ('Deco Dragon (Indigo)', 'Bird & Bamboo Cream'),
                          ('Porcelain Blue', 'Peace Love Mahjong Oak'), ('Marigold', 'Bird & Bamboo Cream'),
                          ('The Polo Club', 'Peace Love Mahjong Oak')],   # sold out on Jan 2: Carson Vintage (#1) and the three Tala mats (#6 to #8)
         # her album order, top down (Tiffany Jan 2 2027 2:22am)
         'mod-french-blue': [('Mod Squad', 'Peace Love Mahjong Dark Green'), ('MAHJ OH Peace, Love + MOD', 'Peace Love Mahjong Oak'), ('Chartreuse Cherries', 'Peace Love Mahjong French Blue'),
                             ('Cherry Bloom', 'Peace Love Mahjong Oak'), ('Somebody to Love', 'Peace Love Mahjong Dark Green')],
         'miss-darling-tortoise': [('China Cabinet', 'Miss Mahjong Pistachio'), ('Cottage Core', 'Miss Mahjong Peony'), ('Bow Tied', 'Miss Mahjong Peony'),
                                   ('Sloane Floral', 'Miss Mahjong Opal & Brass'), ('Martha & Mae Vintage Quilt', 'Miss Mahjong Pistachio')],   # her order, top down; Saint-Rémy (#5) is sold out
         'oasis': [('Elysium', 'Peace Love Mahjong Pink'), ('Lotus Cove', 'Cornflower Blue Scalloped'), ('Flor de Oro', 'Macaron Pink'),
                   ('Jade', 'Carrara Rack & Pusher Set'), ('Lorelei', 'Macaron Pink')],
         'deco-indigo': [('Deco Dragon (Mulberry)', 'Macaron Pink'), ('Deco Dragon (Indigo)', 'Carrara Rack & Pusher Set'), ('East Meets West', 'Macaron Purple'),
                         ('Deco Dragon (Lagoon)', 'Peace Love Mahjong Pink'), ('Vegan Leather', 'Cornflower Blue Scalloped')],
         'deco-lagoon': [('Deco Dragon (Lagoon)', 'Peace Love Mahjong Pink'), ('Deco Dragon (Mulberry)', 'Macaron Pink'), ('Deco Dragon (Indigo)', 'Carrara Rack & Pusher Set'),
                         ('East Meets West', 'Macaron Purple'), ('Vegan Leather', 'Cornflower Blue Scalloped')],
         'deco-mulberry': [('Deco Dragon (Mulberry)', 'Macaron Pink'), ('Deco Dragon (Lagoon)', 'Peace Love Mahjong Pink'), ('Deco Dragon (Indigo)', 'Macaron Purple'),
                           ('East Meets West', 'Carrara Rack & Pusher Set'), ('Vegan Leather', 'Cornflower Blue Scalloped')],
         'sadie-jane': [('Serendipity', 'Macaron Pink'), ('Heron', 'Carrara Rack & Pusher Set'), ('Vivara', 'Cornflower Blue Scalloped'),
                        ('Chantilly', 'Macaron Purple'), ('Jade', 'Peace Love Mahjong Pink')],
         'juniper': [('Lotus Cove', 'Macaron Pink'), ('Emerald Mirage', 'Carrara Rack & Pusher Set'), ('Cherry Blossom Jade', 'Peace Love Mahjong Pink'),
                     ('Flora Belle', 'Cornflower Blue Scalloped'), ('Palm Royale', 'Macaron Purple')],
         'brownstone-bloom': [('Scarlett', 'Macaron Purple'), ('Walk in the Park', 'Cornflower Blue Scalloped'), ('Autumn Saffron', 'Macaron Pink'),
                              ('Burgundy Grove', 'Peace Love Mahjong Pink'), ('Moss Grove', 'Macaron Pink')]}.get(SLUG)
MATS = sys.argv[2].split(';') if len(sys.argv) > 2 else None
assert PAIRS or MATS, 'add PAIRS or pass "Mat;Mat;..." from the album page'
RACKS = ['Macaron Pink', 'Cornflower Blue Scalloped', 'Macaron Purple', 'Peace Love Mahjong Pink', 'Carrara Rack & Pusher Set']
ALLBRANDS = {'juniper', 'brownstone-bloom', 'papaya-spritz', 'sunday-tile-set', 'sunday-blues', 'mod-french-blue', 'miss-darling-tortoise', 'coquette', 'seabreeze', 'talulah'}
APPSET = {'sunday-tile-set': 'sunday-mahjong-sunday', 'sunday-blues': 'sunday-mahjong-sunday-blues', 'mod-french-blue': 'peace-love-mahjong-mod-french-blue', 'miss-darling-tortoise': 'miss-miss-darling-tortoise', 'deco-indigo': 'bam-bird-boutique-deco-indigo', 'deco-lagoon': 'bam-bird-boutique-deco', 'deco-mulberry': 'bam-bird-boutique-deco-mulberry'}.get(SLUG, SLUG)
live = json.loads(subprocess.check_output(['gh', 'api', 'repos/tiffanybrie/mahjmatchmaker-data/contents/site-app/live.json?ref=fym-site-preview', '-H', 'Accept: application/vnd.github.raw']))
HTML = urllib.request.urlopen(live['index']).read().decode()
def app(p):
    b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3).new_page(); pg.route('https://script.google.com/**', lambda r: r.abort())
    pg.route('https://fym.local/**', lambda r: r.fulfill(content_type='text/html; charset=utf-8', body=HTML))
    pg.goto(f'https://fym.local/find-your-match?set={APPSET}'); pg.wait_for_timeout(10000)
    # 'Same brand as my tiles' hides every other brand's mat; albums with other brands' mats (Juniper) leave it off
    if SLUG not in ALLBRANDS and not MATS and pg.locator('button.sameb:visible').count(): pg.locator('button.sameb').first.click(); pg.wait_for_timeout(2500)
    return b, pg
def pick(pg, tab, q):
    pg.locator(f'button.r2b[data-r2open={tab}]').first.click(); pg.wait_for_timeout(1200); pg.locator(f'[data-tvtab={tab}]').first.click(); pg.wait_for_timeout(600)
    pg.locator('#tvq').fill(q); pg.wait_for_timeout(1500)
    ids = pg.evaluate("()=>[...document.querySelectorAll('#tvpanel button.tvit')].filter(x=>x.offsetParent).map(x=>[x.dataset.tvi,x.className,x.innerText])")
    hit = [i for i in ids if q in i[2] and 'off' not in i[1].split()]
    if tab == 'mat':  # the exact mat name, and never a sold-out one ('Jade' must not pick 'Cherry Blossom Jade')
        hit = [i for i in hit if q in [l.strip() for l in i[2].split('\n')] and 'Sold out' not in i[2]]
    assert hit, (q, ids[:4])
    pg.locator(f'#tvpanel button.tvit[data-tvi="{hit[0][0]}"]').first.click(); pg.wait_for_timeout(1500)
    if pg.locator('[data-tvclose]:visible').count(): pg.locator('[data-tvclose]:visible').first.click(); pg.wait_for_timeout(900)
def uri(im):
    f = io.BytesIO(); im.save(f, 'JPEG', quality=92); return 'data:image/jpeg;base64,' + base64.b64encode(f.getvalue()).decode()
old = Image.open(R / 'assets/albums/fym-band/beaumont/screen-poster.jpg').convert('RGB'); BAR = old.crop((0, 0, 468, 68))  # the 9:41 status bar
screens = []
with sync_playwright() as p:
    b, pg = app(p)
    if not PAIRS:  # album mats in page order, first five in stock, each with a rack the app does not call too short
        PAIRS = []
        for m in MATS:
            if len(PAIRS) == 5: break
            try: pick(pg, 'mat', m)
            except AssertionError: print('skipped, not in stock in the app:', m); b.close(); b, pg = app(p); continue
            if pg.get_by_text('close-up photo of this mat').locator('visible=true').count(): print('skipped, only a close-up photo in the app:', m); continue
            if not pg.get_by_text(m, exact=True).locator('visible=true').count(): print('skipped, the app did not put it on the table:', m); continue
            n = len(PAIRS)
            for r in RACKS[n:] + RACKS[:n]:
                pick(pg, 'racks', r)
                if not pg.get_by_text('Too short for this tile set').locator('visible=true').count(): PAIRS.append((m, r)); break
        assert len(PAIRS) >= 3, PAIRS
        print('PAIRS', PAIRS); b.close(); b, pg = app(p)
    for m, r in PAIRS:
        pick(pg, 'mat', m); pick(pg, 'racks', r)
        assert pg.get_by_text(m, exact=True).locator('visible=true').count(), ('the table is not showing this mat', m)
        pg.evaluate("()=>{const s=[...document.querySelectorAll('.deck')].filter(x=>x.offsetParent)[0];window.scrollBy(0,s.getBoundingClientRect().top-52)}"); pg.wait_for_timeout(2000)
        # a rack the app itself flags as too short for this tile set must never be on an album page
        assert not pg.get_by_text('Too short for this tile set').locator('visible=true').count(), ('rack too short', m, r)
        # ALBUM PAGES: NO DATES EVER, so the app's 'Stock checked <date>' line is hidden before the shot
        assert pg.evaluate("()=>{let n=0;document.querySelectorAll('body *').forEach(e=>{if(!e.children.length&&/Stock checked/i.test(e.textContent)){e.style.visibility='hidden';n++}});return n}")
        shot = Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((468, 1012), Image.LANCZOS)
        c = Image.new('RGB', (468, 1012), 'white'); c.paste(shot.crop((0, 0, 468, 944)), (0, 68)); c.paste(BAR, (0, 0)); screens.append(c)
    b.close()
    for k, (m, r) in zip('ab', PAIRS[:2]):
        b, pg = app(p); pick(pg, 'mat', m); pick(pg, 'racks', r); pg.locator('button.r2make:visible').first.click(); pg.wait_for_timeout(7000)
        d = pg.evaluate("()=>{const i=[...document.querySelectorAll('img')].filter(x=>x.offsetParent&&x.naturalHeight>1200&&x.src.startsWith('data:'))[0];return i?i.src:null}"); assert d
        Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((480, 853), Image.LANCZOS).save(OUT / f'card-{k}.jpg', quality=86); b.close()
    screens[0].save(OUT / 'screen-poster.jpg', quality=88)
    U = [uri(s) for s in screens]; n = len(U); HOLD, SD = 1.3, 1.4
    PG = f'''<html><head><style>*{{margin:0}}body{{width:468px;height:1012px;overflow:hidden;position:relative;background:#fff}}.s{{position:absolute;inset:0}}</style></head><body>
{''.join(f'<img class="s" src="{u}">' for u in U)}<div id="fly" style="position:absolute;left:12px;top:129px;width:444px;height:508px;border-radius:24px;overflow:hidden;box-shadow:0 10px 24px rgba(30,20,60,.3);transform-origin:50% 120%"><img id="fi" style="position:absolute;left:-12px;top:-129px"></div>
<script>const S=[...document.querySelectorAll('.s')],cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eio=x=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
function render(t){{t=Math.max(0,t-{HOLD});const i=Math.floor(t/{SD})%{n},fr=(t/{SD})%1,nx=(i+1)%{n},sw=eio(cl((fr-.55)/.4));S.forEach((s,j)=>s.style.display=j==(sw>0?nx:i)?'block':'none');
const f=document.getElementById('fly');document.getElementById('fi').src=S[i].src;f.style.display=(sw>0&&sw<1)?'block':'none';f.style.transform='translateX('+sw*660+'px) rotate('+sw*20+'deg)'}}render(0)</script></body></html>'''
    b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 468, 'height': 1012}); pg.set_content(PG); pg.wait_for_timeout(800)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-movflags', '+faststart', '-an', str(OUT / 'screen.mp4')], stdin=subprocess.PIPE)
    for f in range(round((HOLD + SD * n) * 24)): pg.evaluate('t=>render(t)', f / 24); ff.stdin.write(pg.screenshot(type='jpeg', quality=93))
    ff.stdin.close(); assert ff.wait() == 0; b.close()
print('ok', live['version'], (OUT / 'screen.mp4').stat().st_size)
