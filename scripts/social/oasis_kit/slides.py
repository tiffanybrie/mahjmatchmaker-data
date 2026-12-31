#!/usr/bin/env python3
"""Oasis launch kit, round 1: the dating-profile carousel (1080x1350), its story frames (1080x1920) and the middle post.
Her words are in docs/social/oasis-copy.md (Tiffany, Dec 20 2026 12:00am, FINAL) and are used word for word: the four profile lines, the
interests, and the tile description (her caption's sentence). Card frame, bars, buttons, type, end card and middle post are the approved
Year of the Goat round-4 kit (scripts/social/goat_r2/slides.py). Only what is VISIBLE on Oh My Mahjong's photos is described.
Usage: python3 scripts/social/oasis_kit/slides.py [only,names]   (run assets.py first)"""
import os, sys, json, html, asyncio
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tileprofile')
from common import css, url, R
import swipe_profile as SP
from playwright.async_api import async_playwright
KEY = 'oasis'; B = R + f'assets/social/{KEY}-launch/'; A = B + 'r1/'; CACHE = os.environ.get('OASIS_CACHE', '/home/claude/oasis1/cache/')
TMP = os.environ.get('OASIS_TMP', '/home/claude/oasis1/tmp/'); os.makedirs(TMP, exist_ok=True); FYM = os.environ.get('OASIS_FYM', '/home/claude/oasis1/fym/s00.png')
D = json.load(open(A + 'data.json')); M = {d['n']: d for d in D['mats']}; CNT = D['counts']; e = html.escape
OMM = [M[n] for n in D['omm']]; OTHER = [M[n] for n in D['other']]
u = lambda p: url(A + p); T = lambda n: u(f't/{n}.png'); card = lambda n: 'file://' + CACHE + f'c/{n:02d}.jpg'
LOGO = url('scripts/covers/holiday/omm_live.png'); WM = url('assets/brand/mahjmatchmaker-wordmark-notag.png')
NAVY, PINK, TEAL, JADE, ORCHID, PLUM = '#054689', '#c8325f', '#104344', '#5d6655', '#de98b8', '#75465e'
CW, L = 820, 36; W = CW - 2 * L; NB = 9
# ---- her words (docs/social/oasis-copy.md) ----
INTERESTS = ('Jade jewelry', 'Botanical gardens', 'Orchids', 'Koi ponds')
MY_TYPE = 'Someone who appreciates a rare gem. 💎'; PHILOSOPHY = 'Plenty of fish in the pond. 🐟'; WIN_A, WIN_B = 'Bring out my greens.', 'Make my pinks blush.'
HER_DESC = 'Swirled jade-inspired backs, gorgeous teal, pink, and green layers, and delicate botanical details.'
def EMO(s):
    for ch in ('💎', '🐟'): s = s.replace(ch, f'<span style="font-family:Noto Color Emoji;font-size:.86em">{ch}</span>')
    return s
HEART = lambda n, c=PINK: f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" style="vertical-align:-{round(n*.12)}px"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="{c}"/></svg>'
VER = lambda n: f'<svg width="{n}" height="{n}" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#3b8be8" stroke="#fff" stroke-width="1.6"/><path d="M7.2 12.4l3.2 3.2 6.4-6.6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CREDIT = 'Photo credit Oh My Mahjong'
def head(title, size=78, kick='Oasis · her profile', logo=False, fit=False, wrap='balance'):
    if fit: return (f'<div style="position:relative;flex:none"><div class="caps" style="font-size:17px;color:#5a6b85">{e(kick)}</div>'
                    f'<div class="cap" data-fit style="font-size:{size}px;line-height:1.08;margin-top:10px;white-space:nowrap;overflow:hidden">{title}</div></div>')
    if logo: return (f'<div style="flex:none;display:flex;align-items:center;gap:20px"><img src="{LOGO}" style="height:112px"><div><div class="caps" style="font-size:17px;color:#5a6b85">{e(kick)}</div>'
                     f'<div class="cap" style="font-size:{size}px;line-height:1.0;margin-top:8px">{title}</div></div></div>')
    return (f'<div style="position:relative;flex:none"><div class="caps" style="font-size:17px;color:#5a6b85">{e(kick)}</div>'
            f'<div class="cap" style="font-size:{size}px;line-height:1.0;margin-top:10px;text-wrap:{wrap}">{title}</div></div>')
def leadin(label, line, size=33, wrap='balance'):
    return (f'<div style="flex:none;margin-top:18px"><div class="caps" style="font-size:20px;color:{PINK}">{e(label)} {HEART(22)}</div>'
            f'<div class="pf" style="font-size:{size}px;line-height:1.22;color:#2c3e63;margin-top:8px;text-wrap:{wrap}">{EMO(e(line))}</div></div>')
def credit(t=CREDIT): return f'<div style="flex:none;text-align:right;font:400 15px Bit;letter-spacing:.04em;color:#8b93a3;margin-top:8px">{t}</div>'
def chip(n, h, w, sw=56, fs=22, tex=None):
    bg = f'url({tex}) center/cover' if tex else h
    return (f'<div style="width:{w}px;background:#fff;border-radius:14px;box-shadow:0 2px 10px rgba(5,40,90,.13);overflow:hidden"><div style="height:{sw}px;background:{bg}"></div>'
            f'<div style="padding:8px 4px 9px;text-align:center"><div style="font:700 {fs}px/1.1 Bit;color:{NAVY};letter-spacing:.03em">{e(n)}</div><div style="font:500 13px Bit;letter-spacing:.06em;color:#7a879c;margin-top:3px">{h.upper()}</div></div></div>')
def cta(big='Comment MATCH', small='to see every match card', fs=40):
    return (f'<div style="flex:none;display:flex;align-items:center;justify-content:center;gap:18px;margin-top:20px;margin-bottom:16px"><div style="background:{PINK};color:#fff;font:700 {fs}px Bit;padding:16px 34px;border-radius:99px;box-shadow:0 10px 22px rgba(200,50,95,.30);white-space:nowrap">{big}</div>'
            f'<div class="pf" style="font-size:{round(fs*.78)}px;line-height:1.12;color:{NAVY}">{small}</div></div>')
def mat(d, sz, tag=True, r=14):
    t = (f'<div style="position:absolute;left:5px;bottom:5px;background:rgba(5,70,137,.94);color:#fff;font:700 {max(10, round(sz*.085))}px Bit;letter-spacing:.1em;padding:3px 7px;border-radius:99px">RETIRED</div>' if tag and d['retired'] else '')
    return f'<div style="position:relative;width:{sz}px;height:{sz}px;border-radius:{r}px;background:url({u(d["img"])}) center/cover;box-shadow:0 4px 12px rgba(6,40,90,.18)">{t}</div>'
def named(d, sz, fs=21):
    return f'<div style="width:{sz}px">{mat(d, sz, True, 18)}<div style="font:700 {fs}px/1.1 Bit;color:{NAVY};margin-top:9px">{e(d["mat"])}</div><div style="font:400 {fs-4}px Bit;color:#5a6b85;margin-top:2px">{e(d["brand"])}</div></div>'
S = {}
# ---- the profile card (cover): her words ----
box = lambda lab, line: (f'<div style="background:#fbf1ea;border-radius:20px;padding:20px 24px 23px"><div class="caps" style="font-size:18px;color:{PINK}">{HEART(20)} &nbsp;{e(lab)}</div>'
                         f'<div class="cap" style="font-size:30px;line-height:1.2;color:{NAVY};margin-top:9px">{EMO(e(line))}</div></div>')
PROFILE = (f'<div style="position:absolute;left:0;top:0;width:{CW}px;height:%(ph)spx;background:url({u("p/pile.jpg")}) 50%% 46%%/cover">'
           f'<div style="position:absolute;inset:0;background:linear-gradient(rgba(16,45,40,0) 36%%,rgba(16,50,46,.55) 62%%,rgba(12,44,42,.92))"></div>'
           f'<div style="position:absolute;left:{L}px;right:{L}px;bottom:26px;color:#fff">'
           f'<div style="display:flex;align-items:center;gap:14px"><span class="cap" style="font-size:96px;text-shadow:0 2px 12px rgba(10,30,25,.4)">Oasis</span>{VER(54)}</div>'
           f'<div style="font:400 29px Bit;margin-top:8px;display:flex;align-items:center;gap:12px"><i style="width:17px;height:17px;border-radius:50%%;background:#57d06c;display:inline-block"></i>Dating Profile</div>'
           f'<div style="font:400 27px Bit;margin-top:8px;display:flex;align-items:center;gap:12px"><svg width="20" height="24" viewBox="0 0 20 24"><path d="M10 0C4.5 0 0 4.4 0 9.8 0 17 10 24 10 24s10-7 10-14.2C20 4.4 15.5 0 10 0zm0 13.3a3.6 3.6 0 110-7.2 3.6 3.6 0 010 7.2z" fill="#fff"/></svg>Lives at Oh My Mahjong</div>'
           f'<div style="font:700 27px Bit;margin-top:10px">Interests</div>'
           f'<div style="display:flex;gap:10px;margin-top:10px">' + ''.join(f'<span style="border:2px solid rgba(255,255,255,.9);border-radius:99px;padding:6px 17px;font:400 22px Bit;white-space:nowrap">{x}</span>' for x in INTERESTS) + '</div></div></div>'
           f'<div style="position:absolute;left:{L}px;top:%(bt)spx;width:{W}px;display:flex;flex-direction:column;gap:%(gap)spx">' +
           box('My type', MY_TYPE) + box('Dating philosophy', PHILOSOPHY) + box('The way to win me over', WIN_A + ' ' + WIN_B) + '</div>')
S['01-profile'] = ('profile', PROFILE)
# ---- 1. A rare gem ----
pill = lambda t, side: f'<div style="position:absolute;{side}:14px;bottom:14px;background:rgba(255,255,255,.95);border-radius:99px;padding:9px 20px;font:700 21px Bit;color:{NAVY}">{t}</div>'
S['02-a-rare-gem'] = (1, head('A rare gem', 84, 'Oasis · Oh My Mahjong', logo=True) + leadin('My type', MY_TYPE) +
    f'<div style="flex:1;min-height:0;margin-top:20px;border-radius:22px;background:url({u("p/pile-sq.jpg")}) 50% 40%/cover;box-shadow:0 10px 26px rgba(6,40,90,.16);position:relative">{pill("Swirled jade-inspired backs", "left")}{pill("Teal + pink layers", "right")}</div>'
    f'<div class="pf" style="flex:none;font-size:31px;line-height:1.26;color:#2c3e63;margin-top:20px;text-wrap:balance">{e(HER_DESC)}</div>'
    f'<div class="hand" style="flex:none;text-align:right;font-size:40px;line-height:1;white-space:nowrap;color:{PINK};margin-top:14px">swipe to meet her &rarr;</div>' + credit())
# ---- 2. Her colors: the side view (layers), callouts with arrows ----
def arrow(x1, y1, x2, y2):
    return (f'<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 100 100" preserveAspectRatio="none"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="3.2" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
            f'<div style="position:absolute;left:{x2}%;top:{y2}%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#fff;border:4px solid {NAVY};box-shadow:0 1px 4px rgba(6,40,90,.3)"></div>')
def call(t, x, y, right=False):
    return f'<div style="position:absolute;{"right" if right else "left"}:{x}%;top:{y}%;transform:translateY(-50%);background:rgba(255,255,255,.96);border-radius:99px;padding:8px 18px;font:700 21px Bit;color:{NAVY};box-shadow:0 3px 10px rgba(6,40,90,.18);white-space:nowrap">{t}</div>'
ARROWS = arrow(24, 52, 40, 62) + arrow(76, 66, 61, 74) + arrow(76, 84, 60, 82) + arrow(22, 92, 42, 90.5)
S['03-her-colors'] = (2, head('Her colors', 84) +
    f'<div style="flex:1;min-height:0;margin-top:20px;border-radius:22px;background:#fff url({u("p/side-crop.jpg")}) 50% 50%/cover;box-shadow:0 10px 26px rgba(6,40,90,.16);position:relative;overflow:hidden">'
    + ARROWS + call('White face', 3, 52) + call('Deep teal layer', 3, 66, True) + call('Orchid pink layer', 3, 84, True) + call('Marbled jade back', 3, 92) + '</div>'
    f'<div style="flex:none;margin-top:20px"><span class="caps" style="font-size:19px;color:{PINK}">Her back and layers</span></div>'
    f'<div style="flex:none;display:flex;gap:14px;margin-top:10px">{chip("MARBLED JADE", JADE, 240, 62, 22, url("assets/covers/backs/oasis-marbled-jade.jpg"))}{chip("DEEP TEAL", TEAL, 240, 62, 22)}{chip("ORCHID PINK", ORCHID, 240, 62, 22)}</div>'
    f'<div style="flex:none;margin-top:20px"><span class="caps" style="font-size:19px;color:{PINK}">Supporting colors</span><span style="font:400 21px Bit;color:#5a6b85;margin-left:12px">from her faces</span></div>'
    f'<div style="flex:none;display:flex;gap:12px;margin-top:10px">' + ''.join(chip(n, h, 178, 46, 17) for n, h in (('MAGENTA', '#d63c8c'), ('JADE GREEN', '#1fa981'), ('MINT', '#6ec29e'), ('TEAL', '#167a7a'))) + '</div>' + credit())
# ---- 3. Her faces ----
ROWS = [['dot-1', 'dot-3', 'dot-5', 'dot-7', 'dot-9', 'dragon-soap'], ['bam-1', 'bam-3', 'bam-5', 'bam-7', 'bam-9', 'dragon-green'], ['crak-1', 'crak-3', 'crak-5', 'crak-7', 'crak-9', 'dragon-pink'],
        ['flower-1', 'flower-2', 'flower-3', 'flower-4', 'flower-7', 'flower-8'], ['wind-n', 'wind-e', 'wind-w', 'wind-s', 'joker-1', 'joker-2']]
S['04-her-faces'] = (3, head('Her faces', 84) +
    f'<div style="flex:1;min-height:0;margin-top:18px;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:repeat(5,1fr);gap:8px 8px">' +
    ''.join(f'<div style="background:url({T(k)}) center/contain no-repeat;filter:drop-shadow(0 4px 6px rgba(20,60,50,.22))"></div>' for row in ROWS for k in row) + '</div>'
    f'<div style="flex:none;font:400 21.5px/1.34 Bit;color:#2c3e63;margin-top:14px;text-wrap:pretty"><b style="color:{NAVY}">Dots</b> are blossoms. <b style="color:{NAVY}">Bams</b> are bamboo in vases, with a hummingbird on the 1. <b style="color:{NAVY}">Craks</b> are lanterns. '
    f'Then <b style="color:{NAVY}">orchids</b>, <b style="color:{NAVY}">dragons</b>, <b style="color:{NAVY}">winds</b>, and a pair of koi on every joker.</div>' + credit())
# ---- 4. Her best features ----
ti = lambda k, w: f'<img src="{T(k)}" style="width:{w}px;display:block;filter:drop-shadow(0 5px 7px rgba(20,60,50,.22))">'
def feat(lab, ks, w, cap, gap=10):
    return (f'<div style="display:flex;flex-direction:column;align-items:center"><div class="caps" style="font-size:20px;color:{PINK}">{lab}</div>'
            f'<div style="display:flex;gap:{gap}px;margin-top:12px">{"".join(ti(k, w) for k in ks)}</div><div class="pf" style="font-size:23px;line-height:1.2;color:#3c4f73;text-align:center;margin-top:10px;text-wrap:balance">{cap}</div></div>')
S['05-her-best-features'] = (4, head('Her best features', 72) +
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-evenly;margin-top:6px">'
    f'<div style="display:flex;justify-content:space-evenly">{feat("The koi", ["joker-1", "joker-2"], 164, "Her jokers: two koi,<br>one green, one pink")}{feat("The hummingbird", ["bam-1"], 164, "Mid-flight,<br>on her 1 Bam")}</div>'
    f'<div style="display:flex;justify-content:center">{feat("The orchids", ["flower-1", "flower-2", "flower-3", "flower-4", "flower-7"], 126, "Potted orchids in pink and teal", 12)}</div>'
    f'<div style="display:flex;justify-content:space-evenly">{feat("The lanterns", ["crak-1", "crak-5", "crak-9"], 112, "A different lantern<br>on every Crak", 8)}{feat("The dragons", ["dragon-green", "dragon-pink", "dragon-soap"], 112, "Green, pink, and a soap<br>with an orchid", 8)}</div></div>' + credit())
# ---- 5. Racks she's into ----
RACKS = [('Oh My Mahjong', 'Pink Quartz', 'assets/racks/card/oh-my-mahjong-pink-quartz.png'), ('Bam Bird Boutique', 'Lagoon Wood', 'assets/racks/card/bam-bird-boutique-lagoon-wood.png')]
rk = lambda b, n, img: (f'<div style="background:#fbf1ea;border-radius:22px;padding:26px 28px 28px"><div class="caps" style="font-size:17px;color:#8a6a80;letter-spacing:.16em">{b}</div>'
                        f'<div class="pf" style="font-size:44px;font-weight:600;line-height:1.08;color:{NAVY};margin-top:6px">{n}</div>'
                        f'<img src="{url(img)}" style="display:block;width:100%;margin-top:22px;filter:drop-shadow(0 8px 10px rgba(6,40,90,.20))"></div>')
S['06-racks'] = (5, head("Racks she&rsquo;s into", 78) +
    f'<div class="pf" style="flex:none;font-size:27px;line-height:1.27;color:#3c4f73;margin-top:14px;text-wrap:pretty">One for her pinks, one for her greens.</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-evenly;margin-top:6px">{"".join(rk(*r) for r in RACKS)}</div>'
    f'<div class="hand" style="flex:none;font-size:39px;line-height:1;white-space:nowrap;margin-top:4px"><span style="color:{NAVY}">both picked for her tiles</span> <span style="color:{PINK}">&hearts;</span> &nbsp;now, who she&rsquo;s dating &rarr;</div>')
# ---- 6. Her official pair: Starling (Oh My Mahjong's own photo) ----
S['07-her-official-pair'] = (6, head('Her official pair', 80) +
    f'<div class="pf" style="flex:none;font-size:29px;line-height:1.24;color:#3c4f73;margin-top:14px;text-wrap:balance">Oh My Mahjong made her a mat of her own: Starling.</div>'
    f'<div style="flex:1;min-height:0;margin-top:18px;display:flex;justify-content:center;align-items:center;container-type:size"><div style="width:min(100cqw,100cqh);height:min(100cqw,100cqh);border-radius:22px;background:url({u("p/starling-with-oasis.jpg")}) center/cover;box-shadow:0 10px 26px rgba(6,40,90,.18)"></div></div>'
    f'<div style="flex:none;display:flex;align-items:center;justify-content:center;gap:10px;margin-top:14px;white-space:nowrap">{VER(26)}<span class="caps" style="font-size:19px;color:{PINK}">Official pair</span><span style="font:600 21px Bit;color:{NAVY};margin-left:8px">Oasis tiles on the Starling mat</span></div>'
    f'<div data-fit style="flex:none;text-align:center;font:400 22px Bit;color:#3c4f73;margin-top:9px;margin-bottom:8px;white-space:nowrap;overflow:hidden"><b style="color:{PINK}">Comment MATCH</b> for a link to our free mockup tool, <b style="color:{NAVY}">Find <i class="pf" style="font-weight:600">Your</i> Mat-ch&trade;</b></div>' + credit())
# ---- 7. Plenty of fish in the pond: every Oh My Mahjong match, current and retired ----
assert len(OMM) == 10, len(OMM)
block = lambda span, a, b: (f'<div style="grid-column:span {span};border-radius:16px;background:{TEAL};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 4px 12px rgba(6,40,90,.18)">'
                            f'<div class="cap" style="font-size:50px;line-height:1">{a}</div><div style="font:700 14px/1.25 Bit;letter-spacing:.12em;margin-top:6px">{b}</div></div>')
star = next(d for d in OMM if d['mat'] == 'Starling'); rest_omm = [d for d in OMM if d is not star]
GC = 168   # 4 columns: Starling 2x2, the other 9, then a 3-wide count block = 16 cells, the card filled
grid_omm = (f'<div style="display:grid;grid-template-columns:repeat(4,{GC}px);grid-auto-rows:{GC}px;gap:12px;justify-content:space-between">'
            f'<div style="grid-column:span 2;grid-row:span 2;border-radius:20px;background:url({u(star["img"])}) center/cover;box-shadow:0 6px 16px rgba(6,40,90,.2)"></div>' + ''.join(mat(d, GC, True, 16) for d in rest_omm) + block(3, '10', 'OH MY MAHJONG MATCHES') + '</div>')
S['08-plenty-of-fish'] = (7, head('Plenty of fish in the pond', 62, fit=True) + leadin('Dating philosophy', PHILOSOPHY, 33) +
    f'<div class="pf" data-fit style="flex:none;font-size:29px;font-weight:600;line-height:1.2;color:{NAVY};margin-top:16px;white-space:nowrap;overflow:hidden">Our favorite Oh My Mahjong matches, current and retired.</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center">{grid_omm}</div>' + cta(fs=40).replace('margin-top:20px', 'margin-top:8px'))
# ---- 8. The way to win me over: greens and pinks from the other brands, in her order ----
GREENS = [M[n] for n in json.loads(os.environ.get('OASIS_GREENS', '[]'))] or sorted([d for d in OTHER if d['green'] > .25], key=lambda d: d['n'])[:3]
PINKS = [M[n] for n in json.loads(os.environ.get('OASIS_PINKS', '[]'))] or sorted([d for d in OTHER if d['pink'] > .25 and d not in GREENS], key=lambda d: d['n'])[:3]
row3 = lambda ds: f'<div style="display:flex;justify-content:space-between;margin-top:12px">{"".join(named(d, 236, 20) for d in ds)}</div>'
S['09-the-way-to-win-me-over'] = (8, head('The way to win her over', 62, fit=True) +
    f'<div class="caps" style="flex:none;font-size:20px;color:{PINK};margin-top:18px">The way to win me over {HEART(22)}</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-evenly">'
    f'<div><div class="pf" style="font-size:38px;line-height:1.1;color:#1f7a5c;font-weight:600">{e(WIN_A)}</div>{row3(GREENS)}</div>'
    f'<div><div class="pf" style="font-size:38px;line-height:1.1;color:{PINK};font-weight:600">{e(WIN_B)}</div>{row3(PINKS)}</div></div>' + cta(small='for all her match cards', fs=38))
# ---- 9. +N more matches ----
shown = {d['n'] for d in GREENS + PINKS}; rest = [d for d in OTHER if d['n'] not in shown]; NMORE = len(rest)
MS = 126; cells = [mat(d, MS, False, 13) for d in rest]; pad = (-len(cells)) % 5 or 5
blockm = (f'<div style="grid-column:span {pad};border-radius:18px;background:{PINK};color:#fff;display:flex;align-items:center;justify-content:center;gap:14px;box-shadow:0 8px 20px rgba(200,50,95,.32);white-space:nowrap">'
          f'<div><div style="font:700 17px Bit;letter-spacing:.16em">COMMENT</div><div class="cap" style="font-size:{46 if pad > 2 else 34}px;line-height:1;margin-top:2px">MATCH</div></div>' + (f'<div class="pf" style="font-size:25px;line-height:1.12">for the<br>whole album</div>' if pad > 2 else '') + '</div>')
S['10-and-more'] = (9, head(f'+{NMORE} more matches', 60) +
    f'<div class="pf" style="flex:none;font-size:27px;line-height:1.22;color:#3c4f73;margin-top:8px;white-space:nowrap">from {len({d["brand"] for d in rest})} more brands, each on its own match card</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center"><div style="display:grid;grid-template-columns:repeat(5,{MS}px);grid-auto-rows:{MS}px;gap:9px 16px;justify-content:center">{"".join(cells)}{blockm}</div></div>')

FIT = '<script>document.fonts.ready.then(()=>document.querySelectorAll("[data-fit]").forEach(el=>{let f=parseFloat(getComputedStyle(el).fontSize);while(el.scrollWidth>el.clientWidth&&f>12){f-=.5;el.style.fontSize=f+"px"}}))</script>'
BARS = lambda n: ''.join(f'<i style="background:{"#054689" if j == n else "rgba(5,70,137,.16)"}"></i>' for j in range(1, NB + 1))
def page(name, story):
    bar, inner = S[name]; CH = 1460 if story else 1281; T0 = 78 if story else 48; HC = (1297 if story else CH - 150) - T0
    if bar == 'profile':
        ph = 838 if story else 690; body = inner % {'ph': ph, 'bt': ph + (34 if story else 26), 'gap': 26 if story else 17}
    else:
        body = (f'<div style="position:absolute;inset:0;background:var(--cream)"></div><div class="bars" style="top:{50 if story else 20}px">{BARS(bar)}</div>'
                f'<div style="position:absolute;left:{L}px;top:{T0}px;width:{W}px;height:{HC}px;display:flex;flex-direction:column">{inner}</div>')
    k = 1.2 if story else 1; cx = (1080 - CW * k) / 2; cy = 84 if story else 22
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1920 if story else 1350, PLUM)}
html,body{{background:#f6e9df}} b{{font-weight:700}}
.card{{position:absolute;left:0;top:0;width:{CW}px;height:{CH}px;background:#fff;border-radius:38px;overflow:hidden;transform-origin:0 0;transform:translate({cx}px,{cy}px) scale({k});box-shadow:0 26px 60px rgba(5,40,90,.18),0 4px 12px rgba(5,40,90,.09)}}
.bars{{position:absolute;left:24px;right:24px;display:flex;gap:7px;z-index:3}} .bars i{{flex:1;height:7px;border-radius:4px}}
.btns{{position:absolute;left:34px;right:34px;bottom:26px;height:112px;z-index:4}} .b1{{position:absolute;inset:0;display:flex;justify-content:space-between;align-items:center}}
.sign{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px}} .sign img{{width:200px}} .sign span{{font:700 15px Bit;letter-spacing:.22em;text-transform:uppercase;color:#c8325f}}
</style></head><body>
<div style="position:absolute;right:-190px;top:-170px;width:650px;height:650px;border-radius:50%;background:#f9dccf"></div>
<div style="position:absolute;left:-170px;bottom:-200px;width:530px;height:530px;border-radius:50%;background:#efdccd"></div>
<div class="card">{body}<div class="btns"><div class="b1">{SP.buttons(112, 50, 54)}</div><div class="sign"><img src="{WM}"><span>Dating profile</span></div></div></div>
{FIT}</body></html>"""
# ---- the end card ----
def phone(screen, w, rot=0):
    h = round(w * 2.06); r = round(w * .135)
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{r}px;background:#fff;box-shadow:0 0 0 3px #d9dbe2,0 0 0 {round(w*.035)}px #fff,0 0 0 {round(w*.035)+3}px #cfd2da,0 30px 50px rgba(30,20,60,.35);transform:rotate({rot}deg)">'
            f'<div style="position:absolute;inset:0;border-radius:{r}px;overflow:hidden;background:#fff url({screen}) top center/100% auto no-repeat"></div>'
            f'<div style="position:absolute;left:50%;top:{round(w*.03)}px;width:{round(w*.30)}px;height:{round(w*.075)}px;margin-left:-{round(w*.15)}px;border-radius:99px;background:#16171c"></div></div>')
FAN = [2, 1, 3]   # her #1 (Rosalie) in the middle, Reba left, The Dahlia right
def lockup(w, tag_col='#f56c8c'):
    return (f'<div style="width:{w}px"><img src="{WM}" style="width:{w}px;display:block"><div style="margin-top:{round(w*.022)}px;background:{tag_col};color:#fff;text-align:center;font:700 {w*.0345:.1f}px Bit;letter-spacing:.2em;'
            f'padding:{w*.019:.1f}px 0 {w*.017:.1f}px;white-space:nowrap">MATCHING MAHJONG TILES, MATS &amp; RACKS</div></div>')
def endcard(story):
    Hh = 1920 if story else 1350
    G = (dict(top=172, lg=108, kick=24, ts=128, fy=636, cw=312, step=336, pw=212, px=806, py=1090, pill=60, by=1104, txt=38, bw=690, lab=24, lk=400, ly=1548, sv=29) if story else
         dict(top=40, lg=80, kick=19, ts=92, fy=372, cw=312, step=336, pw=176, px=842, py=812, pill=54, by=826, txt=32, bw=720, lab=21, lk=360, ly=1246, sv=27))
    cw = G['cw']; ch = round(cw * 1.25); rots = [-3, 0, 3]; ys = [.03, 0, .03]; order = [0, 2, 1]; x0 = (1080 - cw - 2 * G['step']) // 2
    fan = ''.join(f'<div style="position:absolute;left:{x0 + i * G["step"]}px;top:{G["fy"] + round(ys[i] * ch)}px;width:{cw}px;height:{ch}px;border-radius:{round(cw*.055)}px;background:url({card(FAN[i])}) center/cover;transform:rotate({rots[i]}deg);box-shadow:0 12px 26px rgba(30,20,60,.28);z-index:{order.index(i) + 1}"></div>' for i in range(3))
    ph = round(G['pw'] * 2.06)
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, Hh, PLUM)} html,body{{background:#f6e9df}}</style></head><body>
<div style="position:absolute;right:-200px;top:-200px;width:700px;height:700px;border-radius:50%;background:#f9dccf"></div><div style="position:absolute;left:-220px;bottom:-240px;width:680px;height:680px;border-radius:50%;background:#efdccd"></div>
<div style="position:absolute;left:0;right:0;top:{G['top']}px;text-align:center"><img src="{LOGO}" style="height:{G['lg']}px;display:block;margin:0 auto"><div class="caps" style="font-size:{G['kick']}px;color:#5a6b85;margin-top:12px">Oasis · her profile</div>
<div class="cap" style="font-size:{G['ts']}px;line-height:.96;margin-top:8px">She&rsquo;s been<br><span style="color:#1f7a5c">MAT-ched!</span></div></div>
{fan}
<div style="position:absolute;left:{G['px']}px;top:{G['py']}px;z-index:9">{phone('file://' + FYM, G['pw'], 5)}</div>
<div style="position:absolute;left:{G['px'] - 50}px;width:{G['pw'] + 100}px;top:{G['py'] + ph - 26}px;text-align:center;z-index:9;transform:rotate(-3deg)"><span style="display:inline-block;background:{NAVY};color:#fff;border-radius:99px;padding:9px 18px;font:700 {G['lab']}px Bit;white-space:nowrap;box-shadow:0 8px 18px rgba(5,40,90,.3)">Find <i class="pf" style="font-weight:600">Your</i> Mat-ch&trade;</span></div>
<div style="position:absolute;left:60px;top:{G['by']}px;width:{G['bw']}px">
<div style="display:inline-block;background:{PINK};color:#fff;font:700 {G['pill']}px Bit;padding:{round(G['pill']*.33)}px {round(G['pill']*.8)}px;border-radius:99px;white-space:nowrap;box-shadow:0 12px 26px rgba(200,50,95,.32)">Comment MATCH</div>
<div class="pf" style="font-size:{G['txt']}px;line-height:1.24;color:{NAVY};margin-top:{round(G['txt']*.6)}px;text-wrap:pretty">for TWO links: her album of <b style="color:{PINK};font-weight:600">{CNT["all"]}&nbsp;match&nbsp;cards</b> and <span style="white-space:nowrap">Find <i>Your</i> Mat&#8209;ch&trade;</span>.</div>
<div style="font:700 {G['sv']}px Bit;color:{NAVY};margin-top:{round(G['txt']*.55)}px;white-space:nowrap">Save 10% at Oh My Mahjong with code <span style="color:{PINK}">MAHJMATCH</span></div></div>
<div style="position:absolute;left:{(1080 - G['lk']) // 2}px;top:{G['ly']}px">{lockup(G['lk'])}</div></body></html>"""
# ---- middle post: Oasis by Oh My Mahjong, current and retired Oh My Mahjong matches (neutral ground, peach accents, no code on the image) ----
def middle():
    bg, b1, b2, sh = '#f8f1e6', '#f9d9c8', '#fbe6da', 'rgba(90,60,30,.20)'; cell, gap = 190, 14; gw = 5 * cell + 4 * gap
    g = (f'<div style="position:absolute;left:{(1080-gw)//2}px;top:316px;display:grid;grid-template-columns:repeat(5,{cell}px);grid-auto-rows:{cell}px;gap:{gap}px">'
         f'<div style="grid-column:span 2;grid-row:span 2;border-radius:20px;background:url({u(star["img"])}) center/cover;box-shadow:0 8px 20px {sh}"></div>' + ''.join(mat(d, cell, True, 14).replace('rgba(6,40,90,.18)', sh) for d in rest_omm) +
         f'<div style="grid-column:span 2;border-radius:16px;background:{TEAL};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"><div class="cap" style="font-size:64px;line-height:1">10</div><div style="font:700 17px/1.25 Bit;letter-spacing:.12em;margin-top:6px">OH MY MAHJONG<br>MATCHES</div></div></div>')
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1350, PLUM)} html,body{{background:{bg}}}</style></head><body>
<div style="position:absolute;right:-240px;top:-260px;width:760px;height:760px;border-radius:50%;background:{b1}"></div><div style="position:absolute;left:-260px;bottom:-300px;width:800px;height:800px;border-radius:50%;background:{b2}"></div>
<img src="{LOGO}" style="position:absolute;left:{(1080-gw)//2}px;top:56px;height:212px">
<div style="position:absolute;left:372px;right:40px;top:58px"><div class="cap" style="font-size:108px;line-height:.98;color:{NAVY};white-space:nowrap">Oasis</div>
<div class="pf" style="font-size:41px;line-height:1.16;color:#3c4f73;margin-top:14px">Current and retired<br>Oh My Mahjong matches</div></div>
{g}
<div style="position:absolute;left:40px;right:40px;top:1084px;display:flex;align-items:center;justify-content:center;gap:26px"><div style="background:{PINK};color:#fff;font:700 56px Bit;padding:20px 48px;border-radius:99px;box-shadow:0 12px 26px rgba(200,50,95,.30);white-space:nowrap">Comment MATCH</div>
<div class="pf" style="font-size:40px;line-height:1.12;color:{NAVY}">to see every<br>match card</div></div>
<div style="position:absolute;left:{(1080-440)//2}px;top:1222px">{lockup(440)}</div></body></html>"""
async def main():
    only = ([a for a in sys.argv[1:] if not a.startswith('--')] or [None])[0]; only = only.split(',') if only else None
    jobs = []
    for name in S:
        jobs.append((name, False, page(name, False), B + f'intro-framed/{name}.jpg', (1080, 1350))); jobs.append((name, True, page(name, True), B + f'intro-story/frames/story-{name}.jpg', (1080, 1920)))
    jobs.append(('13-shes-been-matched', False, endcard(False), B + 'intro-framed/13-shes-been-matched.jpg', (1080, 1350))); jobs.append(('13-shes-been-matched', True, endcard(True), B + 'intro-story/frames/story-13-shes-been-matched.jpg', (1080, 1920)))
    jobs.append(('middle', False, middle(), B + 'middle/omm-current-and-retired.jpg', (1080, 1350)))
    for d in ('intro-framed', 'intro-story/frames', 'middle'): os.makedirs(B + d, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox'])
        for name, story, h, out, (w, hh) in jobs:
            if only and not any(o in name for o in only): continue
            pg = await b.new_page(viewport={'width': w, 'height': hh}, device_scale_factor=2)
            await pg.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
            hp = f'{TMP}{"s-" if story else ""}{name}.html'; open(hp, 'w').write(h)
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            png = hp[:-5] + '.png'; await pg.screenshot(path=png); await pg.close()
            Image.open(png).convert('RGB').resize((w, hh), Image.LANCZOS).save(out, quality=90); os.remove(png); print(out[len(R):])
        await b.close()
    print('greens', [d['mat'] for d in GREENS], 'pinks', [d['mat'] for d in PINKS], 'more', NMORE)
if __name__ == '__main__': asyncio.run(main())
