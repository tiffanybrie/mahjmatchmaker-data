"""REEL COVER 1080x1920 (panel in the 4:5 centre, clear of Instagram top/bottom UI). Same as album_cover_back.py, taller. Album cover with the tile BACK as the panel (Tiffany Dec 19 2026 9:31pm, standing rule): the cover square always uses the
tile back colour; a textured back (marble, tortoise, wood, animal) is CLIPPED from a photo and used as the panel itself, like
Heritage and Emerald. Same layout as album_cover_omm.py (frame3, white OMM logo, Caprasimo title, wordmark, Find Your Mat-ch bar).
Usage: python3 album_cover_back.py <bg photo> <logo png> <logo h> "<Title<br>Tiles>" <panel: r,g,b | texture image path> <out.jpg> [bg pos] [text colour] [shade 0-1] [dark]"""
import sys, os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(HERE, 'holiday')
a = sys.argv[1:]; bg, logo, lh, title, panel, out = a[:6]; pos = a[6] if len(a) > 6 else '50% 50%'; ink = a[7] if len(a) > 7 else '#fbf6ee'; shade = a[8] if len(a) > 8 else '0'
dark = len(a) > 9 and a[9] == 'dark'  # Dec 19: light backs (ivory, cream): frame + wordmark drawn in the ink colour instead of white
tex = os.path.exists(panel)
pcss = f'background:linear-gradient(rgba(0,0,0,{shade}),rgba(0,0,0,{shade})),url("{os.path.abspath(panel)}") center/cover' if tex else f'background:rgba({panel},.9)'
fs = (96 if max(len(x) for x in title.split('<br>')) > 10 else 112) if '<br>' in title else 124
html = f'''<html><head><link href="file://{os.path.abspath(os.path.join(HERE, "..", "..", "assets", "fonts", "css", "mm-39787744.css"))}" rel="stylesheet"><style>
body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;position:relative}}
.bg{{position:absolute;inset:0;background:url("{os.path.abspath(bg)}") {pos}/cover no-repeat}}
.p{{position:absolute;left:87px;top:566px;width:906px;height:788px;{pcss};box-shadow:0 10px 40px rgba(0,0,0,.28)}}
.f{{position:absolute;left:87px;top:566px;width:906px;height:788px;background:url({H}/frame3.png)}}
.c{{position:absolute;left:87px;top:585px;height:600px;width:906px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;color:{ink};text-align:center}}
.lg{{display:block;height:{lh}px}}
h1{{font:400 {fs}px/1.0 Caprasimo;margin:14px 0 0;text-shadow:0 2px 10px rgba(0,0,0,.35)}}
.our{{position:absolute;left:50%;transform:translateX(-50%);top:1200px;width:560px}}
.bar{{position:absolute;left:50%;transform:translateX(-50%);top:1295px;width:380px}}
.p,.f,.c,.our,.bar{{z-index:1}}{'.f,.our{filter:brightness(0) invert(16%) sepia(52%) saturate(2400%) hue-rotate(317deg)}h1{text-shadow:none}' if dark else ''}</style></head><body><div class="bg"></div><div class="p"></div><div class="f"></div>
<div class="c"><img class="lg" src="{os.path.abspath(logo)}"><h1>{title}</h1></div>
<img class="our" src="{H}/ourlogo.png"><img class="bar" src="{os.path.join(HERE, 'tagbar_fym.png')}"></body></html>'''
d = tempfile.mkdtemp(); hf = os.path.join(d, 'cover.html'); open(hf, 'w').write(html)
NP = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
subprocess.run(['node', os.path.join(HERE, '..', 'albumcard', 'shot.js'), hf, os.path.abspath(out)], check=True, env={**os.environ, 'NODE_PATH': NP, 'SHOT_H': '1920'}, stdout=subprocess.DEVNULL)
print(out)
