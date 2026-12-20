#!/usr/bin/env python3
"""ALBUM REEL TEMPLATE (brief 2026-12-15, docs/rebuild/PASTE-2026-12-15-retired-assets-and-social-gates.md item 5).
The approved Year of the Goat reel (scripts/social/goat_r2/reel_v10_2.py, Tiffany Dec 11) made reusable for any set, and wired to
registers/current-assets.json so an old cover, an old-style album card or a retired file cannot get in:
  open   the set's CURRENT tall reel cover (current_assets.tall) with the v10.2 slow push. No tall cover -> refuses.
  photo  0..n brand photo scenes from the spec (label pill + Caprasimo headline + Playfair line on a coloured band, the v10.2 faces/backs look)
  match  the v10.2 album flip: the CURRENT album cover page, then real album match cards one per page, page turns on the beat (BPM).
         Cards come from the live album page (register album_url) and EACH one is classified (scripts/lib/asset_style.card_style):
         only 'current' (Find Your Mat-ch) cards are used; the register must say card_style current. Old cards -> refuses.
  cta    "Now you're the matchmaker." + the real Find Your Mat-ch screens from the spec, in the v10.2 white phone, camera push.
  end    the approved end card motion (assets/social/year-of-the-goat-launch/reel/v2/endcard.mp4, measured frame by frame), new branding,
         "Match <Set> with 2,000+ mats & racks across brands"; the code button only when the register says code_applies.
Spec (JSON, the reel's own folder):
  {"set": "year-of-the-goat", "out": "assets/social/<folder>/", "bpm": 131, "pages": [1, 4, 3] (album card numbers; default: first 9 current),
   "photos": [{"img": "path", "label": "My type", "headline": "...", "line": "...", "band": "#d5c0d3", "ink": "#4b2a45", "d": 5.0}],
   "fym": ["path/to/fym-screen.jpg", ...], "title": "Year of the Goat"}
Usage: album_reel.py SPEC.json [--stills t1,t2,...]   (stills only: no encode)  ->  <out>/<set>-reel.mp4 + timeline.json
Then: scripts/checks/social_preflight.py <out folder> must PASS before anything goes to HQ Social.
coquette_restock/reel.py is history only (it used the old cover, old cards and a retired mat: the reason this template exists)."""
import os, sys, io, json, re, math, subprocess as SP, urllib.request
import numpy as np
from PIL import Image
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')) + '/'
sys.path.insert(0, R + 'scripts/lib'); import current_assets as CA, asset_style as S
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
SPEC = json.load(open(sys.argv[1])); KEY = SPEC['set']; E = CA.entry(KEY)
OUT = R + SPEC['out'].rstrip('/') + '/'; os.makedirs(OUT, exist_ok=True)
W = os.environ.get('ALBUM_REEL_TMP', f'/tmp/album_reel/{KEY}/'); os.makedirs(W, exist_ok=True)
F = R + 'scripts/social/tileprofile/fonts'; FPS = 30
fu = lambda p: 'file://' + p
TITLE = SPEC.get('title') or KEY.replace('-', ' ').title()

# ---------- the register: refuse anything not current ----------
TALL = CA.tall(KEY); COVER = CA.cover(KEY)          # raise NotCurrent when missing
if not CA.cards_ok(KEY):
    sys.exit(f'REFUSED {KEY}: album cards are {E.get("card_style")} ({E.get("card_counts")}); rebuild them first (docs/rebuild/ledger-old-style-albums.md)')

def album_cards():
    """same card filter as scripts/checks/album_card_style_check.py cards() (NN-<set>-mahjong-tiles-...-mat|rack), keyed by its place on the album page (1 = first card; an NN- file prefix is not always there)"""
    rq = urllib.request.Request(E['album_url'], headers={'User-Agent': 'Mozilla/5.0'})
    h = urllib.request.urlopen(rq, timeout=40).read().decode('utf-8', 'replace')
    urls = {}
    for u in re.findall(r'https://(?:images\.squarespace-cdn\.com|cdn\.jsdelivr\.net)/[^"\'\s<>)]+?\.(?:jpg|jpeg|png|webp)', h, re.I):
        name = u.rsplit('/', 1)[-1].lower(); u = u.split('?')[0] + ('?format=1500w' if 'squarespace' in u else '')
        if f'{KEY}-mahjong-tiles' not in name or name.startswith('00-') or not re.search(r'-(mat|racks?)\.(jpg|jpeg|png|webp)$', name): continue
        if u not in urls.values(): urls[len(urls) + 1] = u
    return urls
URLS = album_cards(); assert URLS, f'no album cards found on {E["album_url"]}'
want = SPEC.get('pages') or sorted(URLS)[:30]
PAGES_N, CHECK = [], []
for n in want:
    if n not in URLS: sys.exit(f'REFUSED {KEY}: the live album has no card {n} (it has {len(URLS)})')
    p = W + f'card{n:02d}.jpg'
    if not os.path.exists(p):
        raw = urllib.request.urlopen(urllib.request.Request(URLS[n], headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read()
        Image.open(io.BytesIO(raw)).convert('RGB').save(p, quality=94)
    st, tpl, sc = S.card_style(p); CHECK.append({'card': n, 'style': st, 'template': tpl, 'score': sc, 'url': URLS[n]})
    if st != 'current':
        if SPEC.get('pages'): sys.exit(f'REFUSED {KEY}: card {n:02d} is {st}-style ({tpl} {sc})')
        continue
    PAGES_N.append(n)
    if not SPEC.get('pages') and len(PAGES_N) == 9: break
assert PAGES_N, 'no current-style card on the album'
json.dump({'set': KEY, 'register': {k: E.get(k) for k in ('cover', 'reel_cover_tall', 'card_style', 'brand', 'code_applies')}, 'cards': CHECK},
          open(OUT + 'asset-check.json', 'w'), indent=1)

# ---------- look (v10.2) ----------
NAVY, NAV2, YOUR, GROUND, CREAM = '#1f3a6b', '#1d4584', '#d6608c', '#faf9f7', '#fdf8f3'
RB = 'linear-gradient(90deg,#e5534b 0 8.334%,#f28a6a 8.334% 16.667%,#f5a03d 16.667% 25%,#f4cd4b 25% 33.334%,#b9cf5c 33.334% 41.667%,#57b06f 41.667% 50%,#2fb0a2 50% 58.334%,#5fb4e6 58.334% 66.667%,#2f6fc4 66.667% 75%,#7f6bcb 75% 83.334%,#c67cc4 83.334% 91.667%,#f56c8c 91.667% 100%)'
PAIR = ('display:inline-block;background:' + RB + ' left bottom/100% 5px no-repeat,#1d4584;background-color:#1d4584;color:#fff;border:0;'
        'border-radius:9px 999px 999px 9px;padding:14px 32px 19px 28px;font:700 17px/1.2 Bit;white-space:nowrap;box-shadow:0 6px 16px rgba(29,69,132,.18)')
heart = lambda n, c='#fff': f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" style="vertical-align:-{round(n*.14)}px"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="{c}"/></svg>'
label = lambda t, fg=NAVY: f'<div class="a" style="display:inline-block;background:#fff;color:{fg};font:700 30px Bit;letter-spacing:.2em;text-transform:uppercase;padding:13px 30px 12px;border-radius:99px;box-shadow:0 6px 16px rgba(30,10,40,.18)">{t} {heart(28, fg)}</div>'
CSS = f'''@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;font-weight:600;src:url({F}/playfair-display-latin-600-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:{CREAM};position:relative;font-family:Bit}}
.sc{{position:absolute;inset:0;overflow:hidden;display:none}}.h{{font:96px/1.02 Cap}}.q{{font:italic 600 50px/1.2 PF}}
.tx{{position:absolute;left:64px;right:64px;top:268px;text-align:center}}'''

# ---------- timeline ----------
BPM = float(SPEC.get('bpm', 131)); BEAT = 60 / BPM; COVH, PD, FL = 4 * BEAT, 3 * BEAT, BEAT
PH = SPEC.get('photos') or []; FYM = [R + x if not x.startswith('/') else x for x in SPEC.get('fym') or []]
for x in FYM: assert os.path.exists(x), x
SC = [('open', 2.6)] + [(f'ph{i}', float(p.get('d', 5.0))) for i, p in enumerate(PH)]
_M0 = sum(d for _, d in SC); PRE = round(math.ceil((_M0 + 0.3 + COVH) / BEAT) * BEAT - _M0 - COVH, 4)
SC.append(('match', round(PRE + COVH + len(PAGES_N) * PD + 0.4, 3)))
if FYM: SC.append(('cta', 2.4 + 1.4 * len(FYM)))
T = {}; t = 0.0
for k, d in SC: T[k] = (round(t, 3), round(t + d, 3)); t += d
BODY = t
S_ = [f'<div class="sc" id="open" style="background:#fff"><img id="openbg" src="{fu(TALL)}" style="position:absolute;inset:0;width:1080px;height:1920px;transform-origin:50% 50%"></div>']
for i, p in enumerate(PH):
    band, ink = p.get('band', '#d5c0d3'), p.get('ink', '#4b2a45')
    S_.append(f'''<div class="sc" id="ph{i}" style="background:#fff"><div style="position:absolute;left:0;right:0;top:556px;bottom:0;overflow:hidden">
<img class="phimg" src="{fu(R + p['img'])}" style="position:absolute;left:0;top:0;width:1080px;height:1364px;object-fit:cover;transform-origin:50% 40%"></div>
<div style="position:absolute;left:0;right:0;top:0;height:556px;background:{band}"></div>
<div class="tx" style="top:176px">{label(p['label'], ink) if p.get('label') else ''}<div class="h a" style="color:{ink};font-size:70px;line-height:1.06;margin-top:22px">{p['headline']}</div>
<div class="q a" style="color:{ink};margin-top:18px;font-size:44px">{p.get('line', '')}</div></div></div>''')
PGW, PGH, PGX, PGY = 960, 1240, 60, int(SPEC.get("page_top", 300))   # page_top: Dec 20 preflight feed-crop fix (keep the page below y320)
def page(img, cap, i):
    return (f'<div class="pg" style="position:absolute;left:0;top:0;width:{PGW}px;height:{PGH}px;border-radius:26px;background:#fff;transform-origin:0 50%;backface-visibility:hidden;'
            f'box-shadow:0 26px 60px rgba(40,50,80,.20),0 4px 12px rgba(40,50,80,.10);z-index:{100 - i}">'
            f'<div style="position:absolute;left:48px;top:48px;width:864px;height:1080px;border-radius:10px;background:url({img}) center/cover no-repeat"></div>'
            f'<div style="position:absolute;left:0;right:0;top:1150px;text-align:center;font:italic 600 50px/1.2 PF;color:{NAV2};white-space:nowrap">{cap}</div>'
            f'<div class="shade" style="position:absolute;inset:0;border-radius:26px;background:#1d2a44;opacity:0;pointer-events:none"></div></div>')
PG = [page(fu(COVER), f'<span style="color:{YOUR}">our favorites</span>, with rack picks', 0)] + [page(fu(W + f'card{n:02d}.jpg'), '', i + 1) for i, n in enumerate(PAGES_N)]
S_.append(f'<div class="sc" id="match" style="background:#f1f0ee"><div id="book" style="position:absolute;left:{PGX}px;top:{PGY}px;width:{PGW}px;height:{PGH}px;perspective:2600px">{"".join(PG)}</div></div>')
if FYM:
    PW, PHh = 700, 1441; PL = (1080 - PW) // 2
    S_.append(f'''<div class="sc" id="cta" style="background:{GROUND}"><div class="tx" style="top:206px"><div class="h a" style="color:{NAV2};font-size:68px;white-space:nowrap">Now you&rsquo;re the matchmaker.</div></div>
<div style="position:absolute;left:0;right:0;top:320px;height:1280px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 calc(100% - 70px),transparent)">
<div id="ph" style="position:absolute;left:{PL}px;top:22px;width:{PW}px;height:{PHh}px;border-radius:60px;background:#fff;box-shadow:0 0 0 4px #d6d8df,0 0 0 15px #fff,0 0 0 18px #cfd2da,0 30px 60px rgba(30,20,60,.26);transform-origin:50% 31%">
<div style="position:absolute;inset:0;border-radius:60px;overflow:hidden;background:#fff">{''.join(f'<div class="scr" style="position:absolute;inset:0;background:#fff url({fu(s)}) center 46px/100% auto no-repeat"></div>' for s in FYM)}</div>
<div style="position:absolute;left:50%;top:13px;width:124px;height:30px;margin-left:-62px;border-radius:99px;background:#16171c"></div></div></div></div>''')
JS = '''const T=%s,COVH=%s,PD=%s,FL=%s,PRE=%s;const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eo=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},back=x=>{x=cl(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},lerp=(a,b,p)=>a+(b-a)*p;
function txt(id,u,d0,st){$$('#'+id+' .tx .a').forEach((el,i)=>{const p=eo((u-d0-i*st)/.42);el.style.opacity=p;el.style.transform='translateY('+(1-p)*40+'px)'})}
function render(t){for(const k in T){const [a,b]=T[k],el=$('#'+k);if(!el)continue;const on=t>=a-.001&&t<b+.24;el.style.display=on?'block':'none';if(!on)continue;
 const u=t-a,d=b-a,p=u/d;el.style.zIndex=Math.round(a*10)+1;const w=(a==0)?1:eio(u/.36);el.style.clipPath=w<1?'inset('+(1-w)*100+'%% 0 0 0)':'none';
 if(k=='open')$('#openbg').style.transform='scale('+lerp(1.0,1.07,p)+')';
 if(k.startsWith('ph')){el.querySelector('.phimg').style.transform='scale('+lerp(1.12,1.0,eo(p))+')';txt(k,u,.12,.5)}
 if(k=='match'){const x=u-PRE,P=$$('#match .pg'),n=P.length,bq=eo(u/.6);$('#book').style.opacity=cl(u*5);$('#book').style.transform='translateY('+((1-bq)*110).toFixed(2)+'px) scale('+lerp(1,1.035,p).toFixed(4)+')';
  P.forEach((g,i)=>{const t0=COVH+i*PD-FL,f=i<n-1?eio(cl((x-t0)/FL)):0;g.style.display=(i<n-1&&x>=t0+FL)?'none':'block';g.style.transform='rotateY('+(-f*96).toFixed(2)+'deg)';g.querySelector('.shade').style.opacity=(f*.28).toFixed(3)})}
 if(k=='cta'){txt(k,u,.08,.3);const pq=back((u-.5)/.6);$('#ph').style.opacity=cl((u-.5)*5);$('#ph').style.transform='translateY('+(1-pq)*160+'px) scale('+(lerp(1,1.03,cl(u/2.2))*lerp(1,1.2,eio(cl((u-2.0)/.8)))).toFixed(4)+')';
  const sc=$$('#cta .scr'),i=Math.min(sc.length-1,Math.max(0,Math.floor((u-1.0)/1.4)));sc.forEach((s,j)=>s.style.display=j==i?'block':'none')}
}}''' % (json.dumps(T), COVH, PD, FL, PRE)
open(W + 'reel.html', 'w').write(f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(S_)}<script>{JS}</script></body></html>')

# ---------- end card: the approved v2 motion (reel_v10_2.py section 5), set-specific line ----------
END = R + 'assets/social/year-of-the-goat-launch/reel/v2/endcard.mp4'; assert os.path.exists(END), 'approved end card missing'
WORD = R + 'assets/brand/mahjmatchmaker-wordmark-notag.png'
BTN = 'Shop now &middot; use code MAHJMATCH' if E.get('code_applies', True) else 'Comment MATCH for the link'
EH = f'''<html><head><meta charset=utf-8><style>{CSS}
body{{background:transparent!important}} .e{{position:absolute;left:0;right:0;text-align:center}} .w{{display:inline-block;padding:24px}} #e4{{padding:70px;margin:-46px}}</style></head><body>
<div class="e" style="top:306px"><div class="w" id="e0"><img src="{fu(WORD)}" style="width:600px;display:block"></div></div>
<div class="e" style="top:381px"><div class="w" id="e1"><div style="width:582px;height:10px;border-radius:10px;background:{RB}"></div>
 <div style="width:582px;margin-top:10px;font:700 15.5px/1.2 Bit;letter-spacing:.16em;text-transform:uppercase;color:{NAV2};white-space:nowrap">Matching tiles, mats and racks across brands</div></div></div>
<div class="e" style="top:476px"><div class="w" id="e2"><span style="font:104px/1.1 Cap;color:{NAV2};white-space:nowrap;word-spacing:-.07em;position:relative">Find <span style="font:italic 600 108px/1 PF;color:{YOUR};padding:0 .04em">Your</span> Mat-ch<sup style="font:600 26px Bit;position:absolute;top:6px;margin-left:4px">&trade;</sup></span></div></div>
<div class="e" style="top:624px"><div class="w" id="e3"><div style="font:italic 600 52px/1.28 PF;color:{NAV2}">Match {TITLE} with 2,000+ mats<br>&amp; racks across brands</div></div></div>
<div class="e" style="top:840px"><div class="w" id="e4"><span style="{PAIR};zoom:2.6">{BTN}</span></div></div></body></html>'''
def end_layers(pg):
    open(W + 'end.html', 'w').write(EH); pg.goto('file://' + W + 'end.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    out = []
    for i in range(5):
        pg.evaluate('i=>document.querySelectorAll(".w").forEach((e,j)=>e.style.visibility=j==i?"visible":"hidden")', i); el = pg.query_selector(f'#e{i}'); bb = el.bounding_box()
        assert bb['x'] >= 0 and bb['x'] + bb['width'] <= 1080, ('end card element too wide (shorten "title" in the spec)', i, bb)
        out.append((Image.open(io.BytesIO(el.screenshot(omit_background=True))).convert('RGBA'), bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2))
    return out
def frames(mp4):
    p = SP.Popen(['ffmpeg', '-v', 'error', '-i', mp4, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=SP.PIPE)
    while True:
        b = p.stdout.read(1080 * 1920 * 3)
        if len(b) < 1080 * 1920 * 3: break
        yield np.frombuffer(b, np.uint8).reshape(1920, 1080, 3)
def end_card(layers, enc=None, pick=None):
    last = None
    for last in frames(END): pass
    last = last.astype(int); obg = last[5, 5].copy()
    BANDS = [(220, 420), (420, 520), (520, 660), (660, 850), (850, 975)]
    ref = [(np.abs(last[a:b] - obg).sum(2) > 30) for a, b in BANDS]; refy = [np.nonzero(m)[0].mean() for m in ref]
    gnd = np.array([int(GROUND[i:i + 2], 16) for i in (1, 3, 5)]); delta = gnd - obg; CUT = 1068; GATE = [0, 0, 14, 22, 30]; shots = {}
    for fi, f in enumerate(frames(END)):
        f = f.astype(int); ks, dys = [], []
        for j, ((a, b), m) in enumerate(zip(BANDS, ref)):
            mm = np.abs(f[a:b] - obg).sum(2) > 30; ks.append(mm.sum() / m.sum() if fi >= GATE[j] else 0.0)
            dys.append(np.nonzero(mm)[0].mean() - refy[j] if mm.sum() > 50 and fi >= GATE[j] else 0.0)
        wh = ((f[1072:1140] >= 252).all(2)).sum(1); top = next((1072 + i for i, n in enumerate(wh) if n > 300), None)
        cut = max(CUT, top) if top is not None and top < 1140 else CUT
        out = np.empty((1920, 1080, 3), np.uint8); out[:cut] = gnd; out[cut:] = np.clip(f[cut:] + delta, 0, 255)
        im = Image.fromarray(out).convert('RGBA')
        for j, (L, cx, cy) in enumerate(layers):
            k = ks[j]
            if k <= 0.005: continue
            if j in (0, 2, 4): s, al, dy = max(.05, k ** .5), 1.0, 0.0
            else: s, al, dy = 1.0, min(1.0, k), dys[j] * (.35 if j == 1 else 1)
            L2 = L if abs(s - 1) < .002 else L.resize((max(1, round(L.width * s)), max(1, round(L.height * s))), Image.LANCZOS)
            if al < 1: L2 = L2.copy(); L2.putalpha(L2.getchannel('A').point(lambda v: round(v * al)))
            im.alpha_composite(L2, (round(cx - L2.width / 2), round(cy + dy - L2.height / 2)))
        im = im.convert('RGB')
        if enc: enc.add(im)
        if pick and fi in pick: shots[fi] = im
    return shots
class Enc:   # one encode: raw RGB -> libx264 High CRF 17 veryfast 30fps bt709 faststart (v10.2)
    def __init__(self, out):
        self.p = SP.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'veryfast',
                           '-crf', '17', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', out], stdin=SP.PIPE)
    def add(self, im): self.p.stdin.write(im.convert('RGB').tobytes())
    def close(self): self.p.stdin.close(); assert self.p.wait() == 0

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'], **({'executable_path': '/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') and not os.path.isdir('/opt/pw-browsers/chromium') else {})); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + W + 'reel.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(800)
    if arg('--stills'):
        sd = OUT + 'stills/'; os.makedirs(sd, exist_ok=True)
        for s in [float(x) for x in arg('--stills').split(',')]: pg.evaluate('t=>render(t)', s); pg.screenshot(path=f'{sd}{s:06.2f}.jpg', type='jpeg', quality=88)
        pe = b.new_page(viewport={'width': 1080, 'height': 1920}); end_card(end_layers(pe), pick={120})[120].save(sd + 'end120.jpg', quality=88)
        b.close(); print(sd, json.dumps(T)); sys.exit()
    final = OUT + f'{KEY}-reel.mp4'; enc = Enc(final)
    for f in range(round(BODY * FPS)): pg.evaluate('t=>render(t)', f / FPS); enc.add(Image.open(io.BytesIO(pg.screenshot(type='png'))))
    pe = b.new_page(viewport={'width': 1080, 'height': 1920}); lay = end_layers(pe); b.close()
    end_card(lay, enc); enc.close()
json.dump({'set': KEY, 'scenes': T, 'body_s': BODY, 'pages': PAGES_N, 'cover': E['cover'], 'reel_cover_tall': E['reel_cover_tall'],
           'end_button': BTN, 'template': 'scripts/social/reels/album_reel.py (= goat_r2/reel_v10_2.py)'}, open(OUT + 'timeline.json', 'w'), indent=1)
print(final, 'then: python3 scripts/checks/social_preflight.py', os.path.relpath(OUT, R))
