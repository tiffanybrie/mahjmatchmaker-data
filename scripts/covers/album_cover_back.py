"""Album cover with the tile BACK as the panel (Tiffany Dec 19 2026 9:31pm, standing rule): the cover square always uses the
tile back colour; a textured back (marble, tortoise, wood, animal) is CLIPPED from a photo and used as the panel itself, like
Heritage and Emerald. Same layout as album_cover_omm.py (frame3, white OMM logo, Caprasimo title, wordmark, Find Your Mat-ch bar).
Usage: python3 album_cover_back.py <bg photo> <logo png> <logo h> "<Title<br>Tiles>" <panel: r,g,b | texture image path> <out.jpg> [bg pos] [text colour] [shade 0-1] [dark]"""
import sys, os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(HERE, 'holiday')
a = sys.argv[1:]; bg, logo, lh, title, panel, out = a[:6]; pos = a[6] if len(a) > 6 else '50% 50%'; ink = a[7] if len(a) > 7 else '#fbf6ee'; shade = a[8] if len(a) > 8 else '0'
dark = len(a) > 9 and a[9] == 'dark'  # Dec 19: light backs (ivory, cream): frame + wordmark drawn in the ink colour instead of white
tex = os.path.exists(panel)
if tex and not os.environ.get('SOFT_BACK_OK'):
    # Jan 1 2027 (Tiffany, Miss Darling cover: "a soft, low resolution picture of the tile pattern. It needs to be clearer"): one tile back stretched 4x
    # has no fine detail left. Measured at panel size; the blurry one scored 0.47, sharp ones 1.3 to 6. Fix: lay several real backs side by side.
    import cv2 as _cv, numpy as _n
    _i = _cv.imread(panel); _k = max(906 / _i.shape[1], 788 / _i.shape[0])
    _g = _cv.cvtColor(_cv.resize(_i, None, fx=_k, fy=_k, interpolation=_cv.INTER_AREA if _k < 1 else _cv.INTER_CUBIC), _cv.COLOR_BGR2GRAY).astype(float)
    _s = _n.abs(_cv.GaussianBlur(_g, (0, 0), 1) - _cv.GaussianBlur(_g, (0, 0), 3)).mean()
    if _s < .6: sys.exit(f'REFUSED (soft cover panel, sharpness {_s:.2f} < 0.6): {panel} was stretched. Use tile backs at their own size (see scripts/covers/tile_back_panel.py).')
pcss = f'background:linear-gradient(rgba(0,0,0,{shade}),rgba(0,0,0,{shade})),url("{os.path.abspath(panel)}") center/cover' if tex else f'background:rgba({panel},{os.environ.get("PANEL_ALPHA", ".9")})'
fs = (96 if max(len(x) for x in title.split('<br>')) > 10 else 112) if '<br>' in title else 124
html = f'''<html><head><link href="file://{os.path.abspath(os.path.join(HERE, "..", "..", "assets", "fonts", "css", "mm-39787744.css"))}" rel="stylesheet"><style>
body{{margin:0;width:1080px;height:1350px;overflow:hidden;background:#000;position:relative}}
.bg{{position:absolute;inset:0;background:url("{os.path.abspath(bg)}") {pos}/cover no-repeat}}
.p{{position:absolute;left:87px;top:281px;width:906px;height:788px;{pcss};box-shadow:0 10px 40px rgba(0,0,0,.28)}}
.f{{position:absolute;left:87px;top:281px;width:906px;height:788px;background:url({H}/frame3.png)}}
.c{{position:absolute;left:87px;top:300px;height:600px;width:906px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;color:{ink};text-align:center}}
.lg{{display:block;height:{lh}px}}
h1{{font:400 {fs}px/1.0 Caprasimo;margin:14px 0 0;text-shadow:0 2px 10px rgba(0,0,0,.35)}}
.our{{position:absolute;left:50%;transform:translateX(-50%);top:915px;width:560px}}
.bar{{position:absolute;left:50%;transform:translateX(-50%);top:1010px;width:380px}}
.p,.f,.c,.our,.bar{{z-index:1}}{('.f,.our{'+os.environ.get('COVER_DARK_FILTER','filter:brightness(0) invert(16%) sepia(52%) saturate(2400%) hue-rotate(317deg)')+'}h1{text-shadow:none}') if dark else ''}</style></head><body><div class="bg"></div><div class="p"></div><div class="f"></div>
<div class="c"><img class="lg" src="{os.path.abspath(logo)}"><h1>{title}</h1></div>
<img class="our" src="{H}/ourlogo.png"><img class="bar" src="{os.path.join(HERE, 'tagbar_fym.png')}"></body></html>'''
# Jan 1 2027 (Tiffany, Mod French Blue review: "you lost the heart in front inside the flame. You need to fix it so that that never happens"):
# the dark filter painted the WHOLE wordmark one colour, heart included. The wordmark is never filtered now: its letters take the ink, the heart stays pink.
d = tempfile.mkdtemp(); OUR = H + '/ourlogo.png'
if dark:
    import numpy as _np; from PIL import Image as _I, ImageColor as _C
    _w = _np.asarray(_I.open(os.path.join(HERE, '..', '..', 'assets', 'brand', 'mahjmatchmaker-wordmark-notag.png')).convert('RGBA')).copy()
    _h = (_w[..., 0].astype(int) - _w[..., 2] > 40) & (_w[..., 3] > 0); assert _h.sum() > 100, 'no heart in the wordmark file'
    _w[~_h, :3] = _C.getrgb(ink); OUR = os.path.join(d, 'our.png'); _I.fromarray(_w).save(OUR)
html = html.replace(H + '/ourlogo.png', OUR).replace('.f,.our{', '.f{')
hf = os.path.join(d, 'cover.html'); open(hf, 'w').write(html)
NP = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
subprocess.run(['node', os.path.join(HERE, '..', 'albumcard', 'shot.js'), hf, os.path.abspath(out)], check=True, env={**os.environ, 'NODE_PATH': NP, 'SHOT_H': '1350'}, stdout=subprocess.DEVNULL)
print(out)
