"""Oct 20 (Tiffany): the intro carousel as a dating profile you swipe through.
Slides 1-6 sit inside the SAME profile card (phone-shaped, ~1:1.56 like a Tinder card); slides 2-6 are laid out
natively for the card (big, legible text, no shrunken 1080 slides). Slide 7 is NOT in the card: you've reached the
back of her profile, so it's the plain "She's been MAT-ched" graphic (intro.py's 7.jpg as-is).
Footer on every card: Mahj Matchmaker wordmark + "Dating profile". Buttons: X + heart only (Tinder's look).
Usage: python3 intro_framed.py papaya-spritz   (run intro.py + swipe_profile.py first)
STORY=1 (Tiffany, Oct 21 1:47pm): the same 7 slides as 1080x1920 story frames -> <key>-launch/intro-story/frames/story-N.jpg.
  The card + X/heart row is rendered natively (never a cropped feed slide, so the buttons are always whole), scaled as big as
  the story safe band allows (top 250 / bottom 340 clear) and centered in it. No empty sticker band: stickers go over the
  cream margin. Slide 7 (plain graphic) is rendered at 2x and fitted by story_frames.fit()."""
import sys, os, asyncio, shutil, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from PIL import Image
import swipe_profile as SP
from common import css, url, load, R
key = sys.argv[1]; P, S = load(key); e = html.escape
# Dec 6 (Tiffany 7:15pm: 'I pick an order for a reason'): refuse to build when the profile's mats are not in her album order
if os.path.exists(R + f'assets/cards/{key}/manifest.json'): subprocess.check_call([sys.executable, R + 'scripts/checks/her_order_check.py', key])
SRC = f'{R}assets/social/{key}-launch/intro'; OUT = f'{R}assets/social/{key}-launch/intro-framed' + ('-open' if os.environ.get('OPEN') == '1' else ''); H = f'{R}assets/social/{key}-launch/html'
CARD = f'{R}assets/colorcards/{key}/00-{key}-mahjong-tiles-profile-d-card@2x.png'
os.makedirs(OUT, exist_ok=True); TMP = os.path.dirname(os.path.abspath(__file__)) + '/html'
STORY = os.environ.get('STORY') == '1'
if STORY: OUT = f'{R}assets/social/{key}-launch/intro-story/frames'; os.makedirs(OUT, exist_ok=True)
OPEN = os.environ.get('OPEN') == '1'   # Option B (Tiffany Oct 20): same slides, not in the card from slide 2 on
CX, CY, CW, CH = 130, 22, 820, 1281
VER = lambda n: f'<svg width="{n}" height="{n}" viewBox="0 0 24 24"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="#d6608c" stroke="#fff" stroke-width="1.2"/><path d="M7.6 11.3l3 3 5.8-5.8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HT = lambda n: f'<svg width="{n}" height="{n}" viewBox="0 0 24 24"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="#c8325f"/></svg>'
L = 36; W = CW - 2 * L                                  # content margins inside the card
hdr = lambda t: (f'<div class="caps" style="position:absolute;left:{L}px;top:48px;font-size:17px;color:#5a6b85">{e(P["name"])} · her profile</div>'
                 f'<div class="cap" style="position:absolute;left:{L}px;top:82px;font-size:{t[1]}px;white-space:nowrap">{t[0]}</div>')
ab = lambda x, y, s, w='': f'<div style="position:absolute;left:{x}px;top:{y}px;{("width:%spx;" % w) if w else ""}{s}">'
cl = lambda t, y, extra='': f'{ab(L, y, "")}<span class="caps" style="font-size:19px;color:var(--pink)">{t}</span>{extra}</div>'

# ---- slide 2: her colors
hc = P['her_colors']; bk = {b[0].lower(): b[1] for b in hc['backs']}
cpap, clav, clime = bk.get('papaya', '#de7e30'), bk.get('lavender', '#a8a3e1'), bk.get('light lime', '#c8d7a5')
BACK_CUT = P.get('back_photo', 'assets/tiles/backs/' + key + '-back-and-side-omm.jpg').rsplit('.', 1)[0] + '-cutout.png'
k = .78; tx, ty = 36 - 134 * k, 196 - 268 * k; M = lambda x, y: (tx + x * k, ty + y * k)
diag = (f'<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;transform:translate({tx}px,{ty}px) scale({k});transform-origin:0 0">'
        f'<div style="position:absolute;left:134px;top:268px;width:740px;height:478px;filter:drop-shadow(0 12px 16px rgba(80,40,20,.16))"><div style="position:absolute;inset:0;clip-path:inset(0 380px 0 0);background:url({url(BACK_CUT)}) no-repeat;background-size:858px auto;background-position:-95px -114px"></div></div>'
        f'<div style="position:absolute;left:60px;top:268px;width:740px;height:478px;filter:drop-shadow(0 12px 16px rgba(80,40,20,.16))"><div style="position:absolute;inset:0;clip-path:inset(0 0 0 440px);background:url({url(BACK_CUT)}) no-repeat;background-size:858px auto;background-position:-95px -114px"></div></div>'
        '<svg style="position:absolute;left:0;top:0" width="1080" height="1350">' +
        ''.join(f'<line x1="{x2}" y1="{y}" x2="798" y2="{y}" stroke="#054689" stroke-width="3.5"/><circle cx="{x2}" cy="{y}" r="8" fill="#fff" stroke="#054689" stroke-width="3.5"/>' for y, x2 in ((390, 601), (490, 650), (590, 703))) +
        '</svg></div>')
labs = ''.join(f'{ab(M(798, 0)[0] + 12, M(0, y)[1] - 17, "display:flex;align-items:center;gap:10px;font:700 26px/1.05 Bit;color:var(--navy)", 236)}<i style="flex:0 0 24px;height:24px;border-radius:50%;background:{c};box-shadow:0 0 0 3px #fff,0 1px 4px rgba(5,40,90,.25)"></i><span>{t}</span></div>'
               for y, t, c in ((390, 'Papaya', cpap), (490, 'Lavender layer', clav), (590, 'Light lime layer', clime)))
capy = M(0, 760)[1]
LY = P.get('layers') or {}
# Dec 6 7:02pm (Tiffany: the layer shot is ALWAYS cut out from its white background for OMM sets): use the -cutout.png; make it if missing
# Dec 8 (Lagoon + Mulberry 'Her colors' came out empty): a faces|backs SPLIT photo is a full photo with no white background; never cut it out.
if LY.get('img') and not LY['img'].endswith('-cutout.png') and not LY.get('split'):
    _cut = LY['img'].rsplit('.', 1)[0] + '-cutout.png'
    if not os.path.exists(R + _cut): subprocess.check_call([sys.executable, R + 'scripts/colorwheel/layers_cutout.py', R + LY['img']])
    LY = dict(LY, img=_cut)
if LY.get('labels'):   # Juniper-style sets (Nov 10): layer arrows on OMM's own tile photo + wheel notes from the profile, no Papaya text
    sc = 380 / LY.get('img_w', 732); ox, oy = 110, (230 if LY.get('split') else 200)
    pts = [(ox + x * sc, oy + y * sc, t, c) for x, y, t, c in LY['labels']]
    lys = (LY.get('label_y') or [310, 390, 470])[:len(pts)]
    lx = 520 if LY.get('label_y') else 500   # Nov 10: short leaders off the right edge, text beside the layers
    diag = (f'<img src="{url(LY["img"])}" style="position:absolute;left:{ox}px;top:{oy}px;width:380px;filter:drop-shadow(0 12px 16px rgba(80,40,20,.16))">'
            '<svg style="position:absolute;left:0;top:0" width="1080" height="1350">' +
            ''.join(f'<polyline points="{px},{py} {lx-18},{ly} {lx},{ly}" fill="none" stroke="#054689" stroke-width="3"/><circle cx="{px}" cy="{py}" r="6" fill="#fff" stroke="#054689" stroke-width="3"/>' for (px, py, t, c), ly in zip(pts, lys)) + '</svg>')
    labs = ''.join(f'{ab(lx + 8, ly - 15, "display:flex;align-items:center;gap:8px;font:700 24px/1.05 Bit;color:var(--navy)", 330)}<i style="flex:0 0 24px;height:24px;border-radius:50%;background:{c};box-shadow:0 0 0 3px #fff,0 1px 4px rgba(5,40,90,.25)"></i><span>{e(t)}</span></div>' for (px, py, t, c), ly in zip(pts, lys))
    if LY.get('split'):   # Tiffany Nov 26 9:17am: photo centred; the face label points in from the LEFT, palm + back from the RIGHT
        IW = LY.get('iw', 480); oy = LY.get('oy', oy); sc = IW / LY.get('img_w', 732); ox = round((CW - IW) / 2); pts = [(ox + x * sc, oy + y * sc, t, c) for x, y, t, c in LY['labels']]
        rx, lx2 = ox + IW + 20, ox - 20
        def _lab(px, py, t, c, ly):
            if 'face' in t.lower():
                return (f'<polyline points="{px},{py} {lx2+18},{ly} {lx2},{ly}" fill="none" stroke="#054689" stroke-width="3"/><circle cx="{px}" cy="{py}" r="6" fill="#fff" stroke="#054689" stroke-width="3"/>',
                        f'{ab(lx2 - 146, ly - 15, "display:flex;align-items:center;justify-content:flex-end;gap:8px;font:700 21px/1.05 Bit;color:var(--navy);text-align:right", 140)}<span>{e(t)}</span><i style="flex:0 0 24px;height:24px;border-radius:50%;background:{c};box-shadow:0 0 0 3px #fff,0 1px 4px rgba(5,40,90,.25)"></i></div>')
            return (f'<polyline points="{px},{py} {rx-18},{ly} {rx},{ly}" fill="none" stroke="#054689" stroke-width="3"/><circle cx="{px}" cy="{py}" r="6" fill="#fff" stroke="#054689" stroke-width="3"/>',
                    f'{ab(rx + 8, ly - 15, "display:flex;align-items:center;gap:8px;font:700 21px/1.05 Bit;color:var(--navy)", 140)}<i style="flex:0 0 24px;height:24px;border-radius:50%;background:{c};box-shadow:0 0 0 3px #fff,0 1px 4px rgba(5,40,90,.25)"></i><span>{e(t)}</span></div>')
        _ls = LY.get('split_y') or [oy + 70, oy + 60, oy + 170]
        parts = [_lab(px, py, t, c, ly) for (px, py, t, c), ly in zip(pts, _ls)]
        diag = (f'<img src="{url(LY["img"])}" style="position:absolute;left:{ox}px;top:{oy}px;width:{IW}px;filter:drop-shadow(0 12px 16px rgba(80,40,20,.16))">'
                '<svg style="position:absolute;left:0;top:0" width="1080" height="1350">' + ''.join(a for a, b in parts) + '</svg>')
        labs = ''.join(b for a, b in parts)
    notes = '<div style="height:14px"></div>'.join(f'<b style="font-weight:700;color:var(--navy)">{i+1} &nbsp;{e(n)}</b><br>{e(d)}' for i, (n, d) in enumerate(LY.get('wheel_notes', [])))
    s2 = (hdr(('Her colors', 84)) + diag + labs +
          f'<img src="{url(f"assets/colorwheels/{key}-color-wheel-mini.png")}" style="position:absolute;left:100px;top:640px;width:330px;height:330px">'
          f'{ab(450, 640, "", 380)}<div class="caps" style="font-size:19px;color:var(--pink)">On the color wheel</div>'
          f'<div style="font:400 25px/1.28 Bit;color:#2c3e63;margin-top:16px">{notes}</div>'
          f'<div style="margin-top:18px;font:italic 400 23px/1.3 PF;color:#5a6b85">{LY.get("wheel_legend", "")}</div></div>')
else:
    capy = M(0, 760)[1]
    s2 = (hdr(('Her colors', 84)) + diag + labs +
          f'{ab(M(153,0)[0], capy, "text-align:center;font:700 19px Bit;letter-spacing:.2em;text-transform:uppercase;color:#5a6b85", 294*k)}the back</div>'
          f'{ab(M(560,0)[0], capy, "text-align:center;font:700 19px Bit;letter-spacing:.2em;text-transform:uppercase;color:#5a6b85", 200*k)}the side</div>'
          f'<img src="{url(f"assets/colorwheels/{key}-color-wheel-mini.png")}" style="position:absolute;left:14px;top:640px;width:430px;height:430px">'
          f'{ab(458, 690, "", 330)}<div class="caps" style="font-size:19px;color:var(--pink)">On the color wheel</div>'
          f'<div style="font:400 30px/1.3 Bit;color:#2c3e63;margin-top:18px"><b style="font-weight:700;color:var(--navy)">1 &nbsp;Papaya</b><br>bright, warm orange<div style="height:18px"></div><b style="font-weight:700;color:var(--navy)">2 &nbsp;Lavender</b><br>soft, cool, blue-leaning<div style="height:18px"></div><b style="font-weight:700;color:var(--navy)">3 &nbsp;Light lime</b><br>soft yellow-green</div>'
          f'<div style="margin-top:20px;font:italic 400 25px/1.3 PF;color:#5a6b85">Outer edge = bright.<br>Toward the center = soft.</div></div>')

# ---- slide 3: her faces
def chip(n, h, w, sw, fs, hs):
    return (f'<div style="width:{w}px;background:#fff;border-radius:14px;box-shadow:0 2px 10px rgba(5,40,90,.13);overflow:hidden"><div style="height:{sw}px;background:{h}"></div>'
            f'<div style="padding:9px 6px 10px;text-align:center"><div style="font:700 {fs}px/1.1 Bit;color:var(--navy)">{e(n)}</div><div style="font:500 {hs}px Bit;letter-spacing:.06em;color:#7a879c;margin-top:4px">{h.upper()}</div></div></div>')
mains = ''.join(chip(n, h, 236, 66, 27, 16) for n, h in ([(b[0].title() if b[0].islower() else b[0], b[1]) for b in hc['backs']][:3] if LY.get('labels') else [('Papaya', cpap), ('Lavender', clav), ('Light lime', clime)]))
_FH = P.get('faces_h', 470); _fd = _FH - 470   # Dec 10 review: the faces photo box can take the photo's own shape (no white bars beside it)
_ns = len(hc["supporting"]) if P.get("supporting_one_row") else (max(4, len(hc["supporting"])) if len(hc["supporting"]) <= 5 else 4); sw = (W - (_ns - 1) * 16) // _ns; sups = [chip(n, h, sw, 40, 23 if sw > 130 else 17, 14 if sw > 130 else 12) for n, h in hc['supporting']]
s3 = (hdr(('Her faces', 84)) +
      f'<div style="position:absolute;left:{L}px;top:192px;width:{W}px;height:{_FH}px;border-radius:20px;background:#fff url({url(P["faces_grid"]) if P.get("faces_grid") else url(H + "/faces-crop.jpg")}) center/{"contain no-repeat" if P.get("faces_grid") else "cover"};box-shadow:0 0 0 8px #fff,0 12px 26px rgba(6,40,90,.16)"></div>'
      + cl('Main colors', 700 + _fd, '<span style="font:400 21px Bit;color:#5a6b85;margin-left:12px">her back + layers</span>') +
      f'{ab(L, 736 + _fd, "display:flex;gap:20px", W)}{mains}</div>'
      + cl('Supporting colors', 900 + _fd, '<span style="font:400 21px Bit;color:#5a6b85;margin-left:12px">from her faces</span>') +
      f'{ab(L, 936 + _fd, "display:flex;gap:16px", W)}{"".join(sups[:_ns])}</div>{ab(L, 1046 + _fd, "display:flex;gap:16px", W)}{"".join(sups[_ns:2*_ns])}</div>')

# ---- slide 4: her best features
FT = R + (P.get('faces_dir') or f'assets/tiles/faces/{key}/clean/')   # Nov 11: shared faces dir (Deco)
FAV = P.get('best_features', {'top': ['The dancing dragons', ['dragon-coral', 'dragon-green'], 'My favorite dragons, and they come as a pair'],
       'singles': [['The crane', 'crane', 'Her gray-crowned<br>crane bird bam'], ['Ginger Lola', 'lola-ginger', 'The redheaded<br>matriarch'], ['The parasols', 'dot3', 'Little umbrellas']]})
# Dec 6 7:02pm (Tiffany: 'the tile shots also are not cut out well'): every face shown is a clean rounded cutout (face_cutout.py), checked
import face_cutout as _FC
for _k in [k for k in (FAV['top'][1] + [x for _, kk, _ in FAV['singles'] for x in (kk if isinstance(kk, list) else [kk])]) if isinstance(k, str)]:
    _p = FT + _k + '.png'
    if Image.open(_p).mode != 'RGBA': subprocess.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'face_cutout.py'), FT, _k])
    assert _FC.cut_ok(_p), ('face cutout has a dark edge', _p)
ft = lambda kk, w: f'<img src="file://{FT}{kk}.png" style="width:{w}px;display:block">'
fl = lambda t: f'<div class="caps" style="font-size:21px;color:var(--pink);text-align:center;white-space:nowrap">{t}</div>'
fc = lambda t, s: f'<div class="pf" style="font-size:{s}px;line-height:1.22;color:#3c4f73;text-align:center">{t}</div>'
t0 = FAV['top']
_NS = len(FAV['singles']); _TW = FAV.get('singles_w') or (212 if _NS <= 3 else 150)   # Nov 11 (Deco): 4 singles + a pair (her irises) fit too
def _fts(kk):   # a single can be one face or a pair of faces
    if isinstance(kk, list): return '<div style="display:flex;gap:6px">' + ''.join(ft(k, _TW * 2 // 3) for k in kk) + '</div>'
    return ft(kk, _TW)
sing = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;width:{W//_NS}px">{fl(n) if _NS <= 3 else fl(n).replace('font-size:21px', 'font-size:16px')}<div style="margin-top:14px">{_fts(kk)}</div><div style="margin-top:14px">{fc(c, 27 if _NS <= 3 else 22)}</div></div>' for n, kk, c in FAV['singles'])
if FAV.get('flowers'):   # Tiffany Nov 23 10:25pm: show HER face picks from the review page (winds, one panda, crane, crak, her flowers)
    _tw = FAV.get('top_w', 170); _fw = FAV.get('flowers_w', 138)
    s4 = (hdr(('Her best features', 72)) +
          f'{ab(0, 176, "", CW)}{fl(t0[0])}<div style="display:flex;justify-content:center;gap:26px;margin-top:14px">{"".join(ft(kk, _tw) for kk in t0[1])}</div><div style="margin-top:10px">{fc(t0[2], 28)}</div></div>'
          f'{ab(L, 500, "display:flex;justify-content:space-between", W)}{sing}</div>'
          f'{ab(0, 860, "", CW)}{fl(FAV["flowers"][0])}<div style="display:flex;justify-content:center;gap:22px;margin-top:14px">{"".join(ft(kk, _fw) for kk in FAV["flowers"][1])}</div><div style="margin-top:10px">{fc(FAV["flowers"][2], 26)}</div></div>')
else:
  s4 = (hdr(('Her best features', 72)) +
      f'{ab(0, 196, "", CW)}{fl(t0[0])}<div style="display:flex;justify-content:center;gap:44px;margin-top:16px">{"".join(ft(kk, 250) for kk in t0[1])}</div><div style="margin-top:14px">{fc(t0[2], 31)}</div></div>'
      f'{ab(L, 676, "display:flex;justify-content:space-between", W)}{sing}</div>')

# ---- slide 5: racks she's into
RACK = {'Oh My Mahjong White Acrylic': 'assets/racks/card/oh-my-mahjong-white-acrylic-matched.png', 'Oh My Mahjong Clear Acrylic': 'assets/racks/card/oh-my-mahjong-clear-acrylic-matched.png', 'Bird & Bamboo Ballet Pink': 'assets/racks/card/bird-and-bamboo-ballet-pink.png', 'Bird & Bamboo French Blue': 'assets/racks/card/bird-and-bamboo-french-blue.png', 'Oh My Mahjong Pink Quartz': 'assets/racks/card/oh-my-mahjong-pink-quartz-matched.png', 'Oh My Mahjong Hot Pink': 'assets/racks/card/oh-my-mahjong-hot-pink.png', 'Oh My Mahjong Agate': 'assets/racks/card/oh-my-mahjong-agate.png', 'Bird & Bamboo Lavender': 'assets/colorcards/papaya-spritz/racks/bird-and-bamboo-lavender.png', 'Peace Love Mahjong Chartreuse': 'assets/racks/card/peace-love-mahjong-chartreuse.png',
        'Peace Love Mahjong Oak': 'assets/racks/card/peace-love-mahjong-oak.png', 'Middle & Main Scalloped Beechwood': 'assets/racks/card/middle--main-scalloped-beechwood.png',
        'Mahjong Row & Co. Scalloped Tortoise': 'assets/racks/card/mahjong-row--co-scalloped-tortoise.png'}
RACK.update({k: v for k, v in S.get('rack_imgs', {}).items() if k not in RACK})   # Nov 11: colour-card rack photos (as carousel.py)
for _r in P['racks'] + P.get('racks_social_extra', []):   # Nov 11 (Deco): fall back to assets/racks/card/<slug>.png
    _f = 'assets/racks/card/' + __import__('re').sub(r'[^a-z0-9]+', '-', _r['name'].lower()).strip('-') + '.png'
    if _r['name'] not in RACK and os.path.exists(R + _f): RACK[_r['name']] = _f
BRANDS = ('Oh My Mahjong', 'Bird & Bamboo', 'Peace Love Mahjong', 'Middle & Main', 'Miss Mahjong', 'Mahjong Row & Co.', 'Bam Bird Boutique', 'My Fair Mahjong', 'Mahjong Register', 'Virora Mahjong', 'Virora', 'Anders Ruff', 'Britt Mills')  # Dec 10: 'My Fair Mahjong' was split as brand 'My'
def rrow(r):   # same as the APPROVED carousel slide (carousel.py): brand + name on one line, racks at real proportions
    b = next((x for x in BRANDS if r['name'].startswith(x)), r['name'].split()[0]); c = r['name'][len(b) + 1:]
    return (f'<div style="margin-top:{P.get("rack_gap", 32)}px"><div style="display:flex;align-items:baseline;gap:14px"><span class="caps" style="font-size:17px;color:#8a6a80">{e(b)}</span><span class="pf" style="font-size:40px;font-weight:600">{e(c)}</span></div>'
            f'<img src="{url(RACK[r["name"]])}" style="display:block;width:{W}px;height:{"auto" if P.get("rack_natural") else "84px"};object-fit:fill;margin-top:8px;filter:drop-shadow(0 8px 10px rgba(6,40,90,.18))"></div>')
grp = lambda g: ''.join(rrow(r) for r in P['racks'] + P.get('racks_social_extra', []) if r.get('group', 'color') == g)  # extra = social-only racks (Nov 10 3:47pm)
# Nov 10 3:46pm (Tiffany): the framed version is the APPROVED slide put in the frame. Same text, same racks, same
# proportions as carousel.py s4. Never rewrite copy or reshape images when re-framing an approved graphic.
_ver = grp("versatile")
if _ver:
    _body = (f'<div class="caps" style="font-size:19px;color:var(--pink);margin-top:30px">Match her layers</div>{grp("color")}'
             f'<div style="margin-top:34px;display:flex;align-items:center;gap:14px"><span class="hand" style="font-size:52px;color:var(--navy);line-height:1">super versatile</span>'
             f'<svg width="62" height="40" viewBox="0 0 70 44"><path d="M4 8 C 28 4, 46 14, 58 34" fill="none" stroke="#c8325f" stroke-width="4" stroke-linecap="round"/><path d="M46 30 L 59 37 L 62 22" fill="none" stroke="#c8325f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
             f'<span class="pf" style="font-size:27px;color:#3c4f73">my go-tos with any set</span></div>{_ver}'
             f'<div class="hand" style="font-size:40px;margin-top:22px;color:var(--pink)">now, who she&rsquo;s dating &rarr;</div>')
else:
    _photo = ((f'<div class="caps" style="font-size:19px;color:var(--pink);margin-top:26px">{e(P.get("racks_photo_head", ""))}</div>'
               f'<img src="{url(P["racks_photo"])}" style="display:block;width:{int(W*0.62)}px;margin:4px auto 0;filter:drop-shadow(0 10px 14px rgba(6,40,90,.18))">'
               f'<div class="pf" style="font-size:21px;color:#5a6b85;margin-top:0;text-align:right">{e(P.get("racks_photo_caption", ""))}</div>') if P.get('racks_photo') else '')
    _body = (grp("color") + _photo + f'<div class="hand" style="font-size:44px;margin-top:8px;color:var(--navy)">{P.get("racks_hand_framed") or P.get("racks_hand", "all three picked for her, not just any rack")} &hearts;</div>'
             f'<div class="hand" style="font-size:40px;margin-top:6px;color:var(--pink)">now, who she&rsquo;s dating &rarr;</div>')
s5 = (hdr(("Racks she's into", 80)) +
      f'{ab(L, 180, "", W)}<div class="pf" style="font-size:29px;line-height:1.25;color:#3c4f73">{e(P.get("racks_sub", "A color from her layers, or a rack that goes with everything."))}</div>'
      + _body + '</div>')

# ---- slide 6: made for each other (text UNDER the photo row, Tiffany Oct 20)
pr = P['omm_launch']['pair']
cap = pr.get('together_caption') or f"{P['name']} on {pr['mat']}, in {pr['brand']}’s own photo"
s6 = (hdr(('Her soulmate', 84)) +   # Tiffany Nov 10 3:49pm: fits 'Her colors / Her faces / Racks she's into'
      f'{ab(L, 166, "", W)}<div class="pf" style="font-size:{31 if len(pr["mat"]) < 16 else 26}px;color:#3c4f73;white-space:nowrap">Her official {e(pr["brand"])} mat pair: <b style="font-weight:600;color:var(--navy)">{e(pr["mat"])}</b></div></div>'
      f'<div style="position:absolute;left:{L}px;top:226px;width:{W}px;height:470px;border-radius:22px;background:url({url(pr["together"])}) 52% 42%/150%;box-shadow:0 10px 26px rgba(6,40,90,.16)">'
      f'<div style="position:absolute;left:16px;bottom:16px;background:rgba(255,255,255,.93);border-radius:99px;padding:8px 18px;font:600 20px Bit;color:var(--navy)">{e(cap)}</div></div>'
      f'{ab(0, 730, "display:flex;justify-content:center;align-items:center;gap:26px", CW)}'
      f'<div style="width:190px;height:190px;border-radius:50%;background:#fff url({url(pr["circle"]) if pr.get("circle") else url(S["tile"])}) center/{"112%" if pr.get("circle") else "cover"} no-repeat;box-shadow:0 0 0 6px #fff,0 8px 20px rgba(6,40,90,.16)"></div>{HT(60)}'
      f'<div style="width:212px;height:212px;border-radius:18px;background:url({url(pr["img"])}) center/114%;box-shadow:0 8px 22px rgba(6,40,90,.16)"></div></div>'
      f'{ab(L, 984, "", W)}<div style="display:flex;align-items:center;gap:10px">{VER(34)}<span class="caps" style="font-size:20px;color:var(--pink)">Official pair</span></div>'
      f'<div style="font:400 29px/1.35 Bit;margin-top:10px;color:#2c3e63;text-wrap:balance">{e(pr["why"]).replace("light lime", "light&nbsp;lime")}</div></div>')
# no white box around the photo (her rule): trim a near-white border off the pair photo before showing it whole
import numpy as _np
_TI = Image.open(R + pr['together']).convert('RGB'); _a = _np.asarray(_TI).astype(int); _nw = ~((_a.min(2) > 235) & ((_a.max(2) - _a.min(2)) < 14))
_ys, _xs = _np.where(_nw)
if len(_ys):
    _TI = _TI.crop((max(0, _xs.min() - 4), max(0, _ys.min() - 4), min(_TI.width, _xs.max() + 5), min(_TI.height, _ys.max() + 5)))
    _tp = R + 'assets/social/' + key + '-launch/html/soulmate-pair-trim.jpg'; os.makedirs(os.path.dirname(_tp), exist_ok=True); _TI.save(_tp, quality=93)
    pr = dict(pr, together=_tp[len(R):])
_BH = min(740, round(W * _TI.height / _TI.width))   # whole photo, never cropped
if True:   # Dec 6 7:03pm (Tiffany: 'should never have the small circle and mat photo anymore, it should be a full shot of the pair mat'); was: if pr.get('big'):   # Tiffany Nov 23 8:25pm: one big photo of the tiles on the mat, no circle tile + mat thumbnails
    s6 = (hdr(('Her soulmate', 84)) +
          f'{ab(L, 166, "", W)}<div class="pf" style="font-size:{31 if len(pr["mat"]) < 16 else 26}px;color:#3c4f73;white-space:nowrap">Her official {e(pr["brand"])} mat pair: <b style="font-weight:600;color:var(--navy)">{e(pr["mat"])}</b></div></div>'
          f'<div style="position:absolute;left:{L}px;top:226px;width:{W}px;height:{_BH}px;border-radius:22px;background:url({url(pr["together"])}) center/100% 100%;box-shadow:0 10px 26px rgba(6,40,90,.16)">'
          f'<div style="position:absolute;left:16px;bottom:16px;background:rgba(255,255,255,.93);border-radius:99px;padding:8px 18px;font:600 20px Bit;color:var(--navy)">{e(cap)}</div></div>'
          f'{ab(L, 1000, "", W)}<div style="display:flex;align-items:center;gap:10px">{VER(34)}<span class="caps" style="font-size:20px;color:var(--pink)">Official pair</span></div>'
          f'<div style="font:400 29px/1.35 Bit;margin-top:10px;color:#2c3e63;text-wrap:balance">{e(pr["why"])}</div></div>')
NATIVE = {2: s2, 3: s3, 4: s4, 5: s5, 6: s6}
# ---- card 8 (sits after 'Her soulmate'): "But she likes to play the field" (Tiffany Nov 10 3:56pm): her matches across brands,
# shown in Find Your Mat-ch's own Table view, so the profile ends in the tool, not on one mat.
FL = P.get('field')
if FL:
    import json as _j
    _m = _j.load(open(R + 'config/fym-mats-snapshot.json'))['mats']; depth = f"{(sum(1 for v in _m.values() if not v.get('hid')) // 100) * 100:,}"
    tiles = ''.join(f'<div><div style="width:330px;height:330px;border-radius:18px;background:url({url(f["img"])}) center/cover;box-shadow:0 8px 20px rgba(6,40,90,.16)"></div>'
                    f'<div style="margin-top:10px;font:700 23px/1.1 Bit;color:var(--navy)">{e(f["mat"])}</div><div style="font:400 19px Bit;color:#5a6b85;margin-top:3px">{e(f["brand"])}</div></div>'
                    for f in FL['mats'][:4])
    NATIVE[8] = (f'<div class="caps" style="position:absolute;left:{L}px;top:48px;font-size:17px;color:#5a6b85">{e(P["name"])} · her profile</div>'
                 f'<div class="cap" style="position:absolute;left:{L}px;top:80px;font-size:66px;line-height:1">{FL.get("title") or "But she likes to<br>play the field"}</div>'
                 f'{ab(L, 228, "", W)}<div class="pf" style="font-size:29px;line-height:1.25;color:#3c4f73">{FL.get("sub") or f'Try {e(P["name"])} on {depth}+ mats in Find <span style="font-style:italic">Your</span> Mat-ch&trade;'}</div></div>'
                 f'{ab(L, 292, "display:grid;grid-template-columns:330px 330px;gap:18px 40px;justify-content:center", W)}{tiles}</div>')
    if FL.get('mats2'):   # Tiffany Nov 23 8:17pm: another round of her OMM mats
        tiles2 = ''.join(f'<div><div style="width:330px;height:330px;border-radius:18px;background:url({url(f["img"])}) center/cover;box-shadow:0 8px 20px rgba(6,40,90,.16)"></div>'
                         f'<div style="margin-top:10px;font:700 23px/1.1 Bit;color:var(--navy)">{e(f["mat"])}</div><div style="font:400 19px Bit;color:#5a6b85;margin-top:3px">{e(f["brand"])}</div></div>'
                         for f in FL['mats2'][:4])
        NATIVE[9] = (f'<div class="caps" style="position:absolute;left:{L}px;top:48px;font-size:17px;color:#5a6b85">{e(P["name"])} · her profile</div>'
                     f'<div class="cap" style="position:absolute;left:{L}px;top:80px;font-size:66px;line-height:1">But she likes to<br>play the field</div>'
                     f'{ab(L, 228, "", W)}<div class="pf" style="font-size:29px;line-height:1.25;color:#3c4f73">{FL.get("sub2", FL.get("sub", ""))}</div></div>'
                     f'{ab(L, 292, "display:grid;grid-template-columns:330px 330px;gap:18px 40px;justify-content:center", W)}{tiles2}</div>')

# Dec 10 2026 (Tiffany, Year of the Goat creative direction 11:52am: "SHOW what the joke means"): profile 'extra_slides' = native cards in the
# same frame, each {file, bar, head, quote (her words, verbatim), img, fit, pos, cap}. Written to <file>.jpg (feed) and story-<file>.jpg.
EXTRA, EXTRA_BAR = {}, {}
for _i, _x in enumerate(P.get('extra_slides', [])):
    _n = 20 + _i; EXTRA[_n] = _x; EXTRA_BAR[_n] = _x.get('bar', 1)
    NATIVE[_n] = (f'<div class="caps" style="position:absolute;left:{L}px;top:48px;font-size:17px;color:#5a6b85">{e(P["name"])} · her profile</div>'
                  f'<div class="cap" style="position:absolute;left:{L}px;top:80px;font-size:{_x.get("head_px", 72)}px;line-height:1">{e(_x["head"]).replace("|", "<br>")}</div>'
                  + (f'{ab(L, 176, "", W)}<div class="pf" style="font-size:31px;line-height:1.25;color:#3c4f73">&ldquo;{e(_x["quote"])}&rdquo;</div></div>' if _x.get('quote') else f'{ab(L, _x.get("note_top", 176), "", W)}<div class="pf" style="font-size:{_x.get("note_px", 31)}px;line-height:1.25;color:#3c4f73">{e(_x.get("note", ""))}</div></div>')   # Dec 10 review: 'note' = a plain line (not her quote, so no quote marks)
                  + f'<div style="position:absolute;left:{L}px;top:{_x.get("img_top", 300)}px;width:{W}px;height:{_x.get("img_h", 760)}px;border-radius:22px;'
                  f'background:{"transparent" if _x.get("cutout") else "#fff"} url({url(_x["img"])}) {_x.get("pos", "50% 50%")}/{_x.get("fit", "cover")} no-repeat;{"filter:drop-shadow(0 14px 18px rgba(80,40,60,.18))" if _x.get("cutout") else "box-shadow:0 10px 26px rgba(6,40,90,.16)"}"></div>'
                  + (f'{ab(L, _x.get("img_top", 300) + _x.get("img_h", 760) + 14, "text-align:center", W)}<div class="pf" style="font-size:23px;color:#5a6b85">{e(_x["cap"])}</div></div>' if _x.get('cap') else ''))
def page(n):
    bars = ''.join(f'<i style="background:{"#054689" if j == EXTRA_BAR.get(n, 7 if n in (8, 9) else n) else "rgba(5,70,137,.16)"}"></i>' for j in range(1, 8))
    if n == 1:
        inner = f'<img src="file://{CARD}" style="position:absolute;inset:0;width:100%;height:100%"><div style="position:absolute;left:0;right:0;bottom:0;height:60px;background:#fff"></div>'
    else:
        inner = f'<div style="position:absolute;inset:0;background:var(--cream)"></div>{NATIVE[n]}<div class="bars">{bars}</div>'
    if STORY: return story_page(n, inner)
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1350, S['col'])}
html,body{{background:{'var(--cream)' if OPEN else '#f6e9df'}}}
.card{{position:absolute;left:{CX}px;top:{CY}px;width:{CW}px;height:{CH}px;background:{'var(--cream)' if OPEN else '#fff'};border-radius:{0 if OPEN else 38}px;overflow:{'visible' if OPEN else 'hidden'};
  box-shadow:{'none' if OPEN else '0 26px 60px rgba(5,40,90,.18),0 4px 12px rgba(5,40,90,.09)'}}}
.bars{{position:absolute;left:24px;right:24px;top:20px;display:flex;gap:9px;z-index:3}}
.bars i{{flex:1;height:7px;border-radius:4px}}
/* Nov 24 12:30am (Tiffany: X + heart kept landing half off the card and getting cut off, Juniper too): the X, the heart and the
   wordmark sit together INSIDE the card, on one row at its bottom edge: X left, Mahj Matchmaker + 'Dating profile' centre, heart right */
.btns{{position:absolute;left:34px;right:34px;bottom:26px;height:112px;z-index:4}}
.b1{{position:absolute;inset:0;display:flex;justify-content:space-between;align-items:center}}
.sign{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px}}
.sign img{{width:200px}}
.sign span{{font:700 15px Bit;letter-spacing:.22em;text-transform:uppercase;color:#c8325f}}
</style></head><body>
{'' if OPEN else '''<div style="position:absolute;right:-190px;top:-170px;width:650px;height:650px;border-radius:50%;background:#f9dccf"></div>
<div style="position:absolute;left:-170px;bottom:-200px;width:530px;height:530px;border-radius:50%;background:#efdccd"></div>'''}
<div class="card">{inner}
 <div class="btns"><div class="b1">{SP.buttons(112, 50, 54)}</div><div class="sign"><img src="{url('assets/brand/mahjmatchmaker-wordmark-notag.png')}"><span>Dating profile</span></div></div>
</div>
</body></html>"""

# STORY: group = card (y 22..1303) + X/heart row (centre on the card's bottom edge, 112px) = y 22..1359 in slide px.
SK = 0.975; GH = CH;   # Nov 24: buttons now sit inside the card
GTOP = round(915 - GH * SK / 2)   # centre of the safe band 250..1580 is y 915
def story_page(n, inner):
    tx = 540 - 540 * SK; ty = GTOP - CY * SK
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1920, S['col'])}
html,body{{background:#f6e9df}}
.card{{position:absolute;left:{CX}px;top:{CY}px;width:{CW}px;height:{CH}px;background:#fff;border-radius:38px;overflow:hidden;
  box-shadow:0 26px 60px rgba(5,40,90,.18),0 4px 12px rgba(5,40,90,.09)}}
.bars{{position:absolute;left:24px;right:24px;top:20px;display:flex;gap:9px;z-index:3}}
.bars i{{flex:1;height:7px;border-radius:4px}}
/* Nov 24 12:30am (Tiffany: X + heart kept landing half off the card and getting cut off, Juniper too): the X, the heart and the
   wordmark sit together INSIDE the card, on one row at its bottom edge: X left, Mahj Matchmaker + 'Dating profile' centre, heart right */
.btns{{position:absolute;left:34px;right:34px;bottom:26px;height:112px;z-index:4}}
.b1{{position:absolute;inset:0;display:flex;justify-content:space-between;align-items:center}}
.sign{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px}}
.sign img{{width:200px}}
.sign span{{font:700 15px Bit;letter-spacing:.22em;text-transform:uppercase;color:#c8325f}}
</style></head><body>
<div style="position:absolute;right:-230px;top:-250px;width:720px;height:720px;border-radius:50%;background:#f9dccf"></div>
<div style="position:absolute;left:-220px;bottom:-260px;width:640px;height:640px;border-radius:50%;background:#efdccd"></div>
<div id=grp style="position:absolute;left:0;top:0;width:1080px;height:1350px;transform:translate({tx}px,{ty}px) scale({SK});transform-origin:0 0">
<div class="card">{inner}
 <div class="btns"><div class="b1">{SP.buttons(112, 50, 54)}</div><div class="sign"><img src="{url('assets/brand/mahjmatchmaker-wordmark-notag.png')}"><span>Dating profile</span></div></div>
</div>
</div>
</body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920 if STORY else 1350}, device_scale_factor=2)
        if STORY:
            for n in [*range(1, 7), *[k for k in (8, 9) if k in NATIVE], *EXTRA]:   # Nov 24: play-the-field cards get story frames too; Dec 10: extra slides
                hp = f'{TMP}/story-{n}.html'; open(hp, 'w').write(page(n))
                await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
                png = f'{TMP}/story-{n}@2x.png'; await pg.screenshot(path=png)
                Image.open(png).convert('RGB').resize((1080, 1920), Image.LANCZOS).save(f'{OUT}/story-{EXTRA[n]["file"] if n in EXTRA else n}.jpg', quality=93)
            # slide 7: intro.py's plain graphic, rendered at 2x and fitted into the safe band
            await pg.set_viewport_size({'width': 1080, 'height': 1350})
            # Oct 21 (story QA): the story's slide 7 swaps in (a) 10%-band versions of any peek card in <key>-launch/intro-story/src/
            # (card-<slug>-10pct.jpg; card bands always say 10%) and (b) the album cover without the old "FIND YOUR MATCH" line
            # (src/cover-no-tagline.jpg, scripts/covers/uniform_v2.py with TAGLINE=''). The feed html is left untouched.
            import glob as _g, re as _re
            S7 = f'{R}assets/social/{key}-launch/intro-story/src'; h7 = open(H + '/intro-7.html').read()
            for f in _g.glob(S7 + '/card-*-10pct.jpg'):
                slug = os.path.basename(f)[5:-10]
                h7 = _re.sub(r'file://[^)]*/' + _re.escape(key) + r'-mahjong-tiles-' + _re.escape(slug) + r'-mat\.jpg', 'file://' + f, h7)
            if os.path.exists(S7 + '/cover-no-tagline.jpg'):
                h7 = _re.sub(r'file://[^)]*/00-' + _re.escape(key) + r'-mahjong-tiles-cover[^)]*\.jpg', 'file://' + S7 + '/cover-no-tagline.jpg', h7)
            assert '10pct' in h7 or not _g.glob(S7 + '/card-*-10pct.jpg')
            open(f'{TMP}/story-7-src.html', 'w').write(h7)
            await pg.goto('file://' + TMP + '/story-7-src.html'); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
            png = f'{TMP}/story-7-src@2x.png'; await pg.screenshot(path=png); await b.close()
            sys.path.insert(0, R + 'scripts/social/its_a_match'); import story_frames as SF
            SF.fit(png, f'{OUT}/story-7.jpg', 'intro'); return
        for n in range(2 if OPEN else 1, 7):
            hp = f'{TMP}/framed-{n}.html'; open(hp, 'w').write(page(n))
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
            png = f'{TMP}/framed-{n}@2x.png'; await pg.screenshot(path=png)
            Image.open(png).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(f'{OUT}/{n}.jpg', quality=93)
        if 8 in NATIVE:   # the play-the-field card, after 'Her soulmate'
            hp = f'{TMP}/framed-8.html'; open(hp, 'w').write(page(8))
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
            png = f'{TMP}/framed-8@2x.png'; await pg.screenshot(path=png)
            Image.open(png).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(f'{OUT}/6b-play-the-field.jpg', quality=93)
        if 9 in NATIVE:
            hp = f'{TMP}/framed-9.html'; open(hp, 'w').write(page(9))
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
            png = f'{TMP}/framed-9@2x.png'; await pg.screenshot(path=png)
            Image.open(png).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(f'{OUT}/6c-play-the-field-2.jpg', quality=93)
        for n in EXTRA:
            hp = f'{TMP}/framed-{n}.html'; open(hp, 'w').write(page(n))
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
            png = f'{TMP}/framed-{n}@2x.png'; await pg.screenshot(path=png)
            Image.open(png).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(f'{OUT}/{EXTRA[n]["file"]}.jpg', quality=93)
        await b.close()
    shutil.copy(f'{SRC}/7.jpg', f'{OUT}/7.jpg')
    if OPEN: shutil.copy(OUT.replace('-open', '') + '/1.jpg', f'{OUT}/1.jpg')   # slide 1 = the same profile card   # slide 7 = plain graphic, not in the card
asyncio.run(main()); print(OUT)
