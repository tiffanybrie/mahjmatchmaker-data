#!/usr/bin/env python3
"""Dating-profile carousel in the BRAND SUITE look (white ground, 12 wheel colours, fretwork frame, main logo). First set: Sunday Blues, Jan 1 2027.
Page order follows the Beaumont template: profile, colors, faces, racks (three), soulmate, same-brand matches, play the field, MAT-ched.
Words for page 1 come from Tiffany; without them page 1 is not drawn. Usage: suite_profile.py <data.json> <outdir>"""
import json, sys, os, html
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')) + '/'; D = json.load(open(sys.argv[1])); O = sys.argv[2]; os.makedirs(O, exist_ok=True)
F = R + 'scripts/social/tileprofile/fonts/'; e = html.escape; u = lambda p: 'file://' + (p if p.startswith('/') else R + p)
W12 = ['#e5534b', '#f28a6a', '#f5a03d', '#f4cd4b', '#b9cf5c', '#57b06f', '#2fb0a2', '#5fb4e6', '#2f6fc4', '#7f6bcb', '#c67cc4', '#f56c8c']
NAVY = '#1d4584'; INK = '#1f3a6b'; ACC = D.get('accent', '#2f6fc4'); N = D['pages']
CSS = f"""@font-face{{font-family:Cap;src:url(file://{F}Caprasimo.ttf)}}@font-face{{font-family:Bit;src:url(file://{F}bitter-latin-400-normal.woff2);font-weight:400}}@font-face{{font-family:Bit;src:url(file://{F}bitter-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url(file://{F}playfair-display-latin-400-italic.woff2);font-style:italic}}*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;background:#fff;color:{INK};font-family:Bit;position:relative;overflow:hidden}}
.bars{{position:absolute;top:52px;left:72px;right:72px;display:flex;gap:10px}}.bars i{{flex:1;height:9px;border-radius:9px;background:#eceef2}}
.k{{position:absolute;top:84px;left:72px;right:72px;font:700 21px Bit;letter-spacing:.16em;text-transform:uppercase;color:#5a6b85;display:flex;justify-content:space-between}}
h1{{position:absolute;top:120px;left:72px;right:72px;font:400 92px/1.04 Cap;color:{NAVY};white-space:nowrap}}.s{{position:absolute;left:72px;right:72px;font:italic 36px/1.3 PF;color:{INK}}}
.ft{{position:absolute;bottom:46px;left:0;right:0;text-align:center}}.ft img{{height:74px}}.b{{position:absolute}}.c{{border-radius:22px;overflow:hidden;box-shadow:0 10px 28px rgba(20,40,80,.16)}}.c img,.f{{width:100%;height:100%;object-fit:cover;display:block}}
.lb{{font:700 27px/1.25 Bit;color:{NAVY}}}.sm{{font:400 23px/1.3 Bit;color:#5a6b85}}"""
def page(i, t, body, sub='', size=92):
    bars = ''.join(f'<i style="{"background:" + W12[(j * 12) // (N - 1)] if j < i - 1 else ""}"></i>' for j in range(N - 1))
    return f'<html><head><meta charset=utf8><style>{CSS}</style></head><body><div class=bars>{bars}</div><div class=k><span>{e(D["name"])} · her profile</span><span>{e(D["brand"])}</span></div><h1 style="font-size:{size}px">{t}</h1>{sub}{body}<div class=ft><img src="{u("assets/social/mat-maker/logo-main-no-tagline.png")}"></div></body></html>'
S = lambda t, y=232: f'<div class=s style="top:{y}px">{t}</div>'
P = {}
c = D['colors']
sw = lambda n, h, big: f'<div style="flex:1"><div style="height:{170 if big else 118}px;border-radius:18px;background:{h};{"border:2px solid #e6dfcc" if n == "Ivory" else ""}"></div><div class=lb style="margin-top:12px;font-size:{31 if big else 25}px">{e(n)}</div></div>'
P[2] = page(2, 'Her colors', f'<div class="b c" style="top:304px;left:72px;width:936px;height:452px"><img src="{u(c["photo"])}" style="object-position:{c["pos"]}"></div><div class=b style="top:790px;left:72px;right:72px;display:flex;gap:22px">{"".join(sw(n, h, 1) for n, h in c["backs"])}</div><div class=b style="top:1034px;left:72px;right:72px;display:flex;gap:18px">{"".join(sw(n, h, 0).replace("118px", "96px") for n, h in c["faces"])}</div>', S(c['line']))
f = D['faces']
P[3] = page(3, 'Her faces', f'<div class="b c" style="top:304px;left:72px;width:936px;height:560px"><img src="{u(f["photo"])}" style="object-position:{f["pos"]}"></div><div class=b style="top:898px;left:72px;right:72px;display:grid;grid-template-columns:1fr 1fr;gap:20px 34px">' + ''.join(f'<div style="display:flex;gap:18px;align-items:flex-start"><i style="flex:none;width:14px;height:78px;border-radius:9px;background:{W12[(6 + k) % 12]}"></i><div><div class=lb style="font-size:33px">{e(a)}</div><div class=sm style="font-size:27px">{e(b)}</div></div></div>' for k, (a, b) in enumerate(f['list'])) + '</div>', S(f['line']))
rk = ''.join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div style="display:flex;align-items:baseline;gap:14px;margin-bottom:14px"><span class=lb style="font-size:46px">{e(n)}</span><span class=sm style="font-size:28px">{e(b)}</span></div><img src="{u(p)}" style="width:936px;filter:drop-shadow(0 8px 12px rgba(20,40,80,.22))"><div style="font:italic 43px/1.2 PF;margin-top:18px">{e(w)}</div></div>' for n, b, p, w in D['racks'])
P[4] = page(4, 'Racks she’s into', f'<div class=b style="top:296px;left:72px;width:936px;height:900px;display:flex;flex-direction:column">{rk}</div>', S(D['racks_line']))
m = D['soulmate']
pill = '<div style="display:inline-flex;align-items:center;gap:10px;border:3px solid #1d4584;border-radius:99px;padding:10px 24px;font:700 26px Bit;color:#1d4584"><span>Made with Find <i style="font-style:italic;color:#d6608c">Your</i> Mat-ch™</span></div>'
P[5] = page(5, 'Her soulmate', f'<div class="b c" style="top:300px;left:140px;width:800px;height:803px"><img src="{u(m["img"])}" style="object-position:50% 100%"></div><div class=b style="top:1126px;left:72px;right:72px;text-align:center">{pill}</div>', S(f'<b style="font:700 34px Bit;color:{NAVY}">{e(m["mat"])}</b> by {e(m["brand"])}'))
def grid(L): return '<div class=b style="top:296px;left:72px;width:936px;display:grid;grid-template-columns:380px 380px;justify-content:center;gap:16px 84px">' + ''.join(f'<div><div class=c style="height:378px"><img src="{u(p)}" style="object-position:50% 100%"></div><div class=lb style="margin-top:8px;font-size:26px;line-height:1.2;white-space:nowrap">{e(n)}</div>' + (f'<div class=sm style="font-size:20px;line-height:1.2">{e(b)}</div>' if b else '') + '</div>' for n, b, p in L) + '</div>'
P[6] = page(6, D['own']['title'], grid(D['own']['mats']), S(D['own']['line']), D['own'].get('size', 72)); P[7] = page(7, 'She likes to play the field', grid(D['field']['mats']), S(D['field']['line']), 69)
z = D['end']
fan = ''.join(f'<div style="position:absolute;width:330px;height:412px;left:{x}px;top:{y}px;transform:rotate({r}deg);border:10px solid #fff;border-radius:20px;overflow:hidden;box-shadow:0 10px 26px rgba(20,40,80,.28)"><img class=f src="{u(p)}"></div>' for p, x, y, r in zip(z['cards'], (72, 210), (372, 330), (-11, -5)))
ph = f'<div style="position:absolute;left:640px;top:296px;width:372px;height:748px"><div style="position:absolute;left:3%;right:3%;top:1.6%;bottom:1.6%;border-radius:44px;overflow:hidden"><img src="{u(z["screen"])}" style="width:100%;height:100%;object-fit:cover;object-position:top"></div><img src="{u("assets/albums/fym-band/sunday-blues/frame.webp")}" style="position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 14px 24px rgba(20,40,80,.25))"></div>'
P[8] = page(8, 'She’s been MAT-ched!', f'{fan}<div style="position:absolute;width:420px;height:525px;left:200px;top:420px;border:12px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 14px 34px rgba(20,40,80,.34)"><img class=f src="{u(z["cover"])}"></div>{ph}<div class=b style="left:72px;width:540px;top:972px;text-align:center"><div class=lb style="font-size:34px">{e(z["left"])}</div></div><div class=b style="left:72px;right:72px;top:1074px;text-align:center"><div class=lb style="font-size:38px">Comment <span style="color:#c8325f">MATCH</span> for both links</div><div class=sm style="font-size:29px;margin-top:10px">{z["code"]}</div></div>', S(z['line']), 84)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files']); g = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    for k, h in P.items():
        t = f'{O}/_{k}.html'; open(t, 'w').write(h); g.goto('file://' + os.path.abspath(t)); g.wait_for_timeout(700)
        bad = g.evaluate("[...document.images].filter(i=>!i.naturalWidth).length"); ov = g.evaluate("(()=>{const h=document.querySelector('h1');return h.scrollWidth>h.clientWidth})()"); print(k, 'broken', bad, 'title too wide', ov)
        g.screenshot(path=f'{O}/{k:02d}.png'); os.remove(t)
