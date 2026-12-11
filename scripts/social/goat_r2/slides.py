#!/usr/bin/env python3
"""Year of the Goat launch kit, ROUND 2: the dating-profile carousel (1080x1350), its story frames (1080x1920), the middle post + its story
still, built from Tiffany's Dec 10 voice feedback (docs/social/year-of-the-goat-feedback-dec10.md, PART 1). Every point there is a requirement;
the "Round 2" table in docs/social/year-of-the-goat-kit.md maps her point -> what changed.
Product language = Oh My Mahjong's own page (ohmymahjong.com/products/year-of-the-goat-collection, read Dec 10): birchwood and acrylic,
"dovetail joint", 52 Pantone colors, lavender lacquer chest with gold-tone hinges, rose suede-like lining, four drawers with fitted lined trays,
fluted clear acrylic handles with champagne gold-tone caps, a 12-sided die in a flower-shaped holder; dots = clusters of five-petal blossoms,
bams = slender bamboo groves with a peacock in full display, craks = brushed numerals on misty blue mountains, winds wrapped in sweeping
feathers, flowers = peony, orchid, plum blossom, the soap dragon framed in blue-and-white porcelain, jokers = the Goat crowned with blossoms.
Her words (profile lines, caption, rack note) are used word for word; the only change to them is hers: INTERESTS "Woodworking" for "Fine china".
Story frames: the same cards 1.2x bigger (card 984px wide, top 120 -> bottom 1750), so nothing sits small in the middle of the frame.
ROUND 3 (her Dec 10 10:40pm voice note, same feedback doc, "ROUND 3 FEEDBACK"; table "Round 3" in the kit doc): the profile card is the COVER
(card 1, no bars), then Why she matches everything (bar 1) ... +32 more matches (bar 11); no forced line breaks; arrows back on Her colors;
racks card = three big rack photos (no "wall"); Her soulmate carries the Find Your Mat-ch line; the end card has the standard lockup with its
tagline and a row of five match cards; the middle post comes in two light colourways (lilac, neutral) with no code on the image.
Usage: python3 scripts/social/goat_r2/slides.py [only,names]     (run assets.py first)"""
import os, sys, json, html, asyncio
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tileprofile')
from common import css, url, R
import swipe_profile as SP
from playwright.async_api import async_playwright
KEY = 'year-of-the-goat'; B = R + f'assets/social/{KEY}-launch/'; A = B + 'r2/'; CACHE = os.environ.get('GOAT_CACHE', '/home/claude/goat4/cache/')
TMP = os.environ.get('GOAT_TMP', '/home/claude/goat4/tmp/html/'); os.makedirs(TMP, exist_ok=True)
D = json.load(open(A + 'data.json')); M = {d['n']: d for d in D['mats']}; CNT = D['counts']; e = html.escape
OMM = [M[n] for n in D['omm']]; OTHER = [M[n] for n in D['other']]
u = lambda p: url(A + p); T = lambda n: u(f't/{n}.png'); card = lambda n: 'file://' + CACHE + f'c/{n:02d}.jpg'
LOGO = url('scripts/covers/holiday/omm_live.png'); LOGOW = url('scripts/covers/holiday/omm_white.png'); WM = url('assets/brand/mahjmatchmaker-wordmark-notag.png')
NAVY, PINK, PLUM, LILAC, BIRCH = '#054689', '#c8325f', '#75465e', '#887295', '#bc7e4d'
CW, L = 820, 36; W = CW - 2 * L
NB = 11   # round 3: Why she matches everything is slot 1 ... +32 more matches is slot 11. Was 10:  # profile cards with a progress bar (her note: each card's bar in its own slot)
EMO = lambda s: s.replace('💅', '<span style="font-family:Noto Color Emoji;font-size:.86em">💅</span>')
HEART = lambda n, c=PINK: f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" style="vertical-align:-{round(n*.12)}px"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="{c}"/></svg>'
VER = lambda n: f'<svg width="{n}" height="{n}" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#3b8be8" stroke="#fff" stroke-width="1.6"/><path d="M7.2 12.4l3.2 3.2 6.4-6.6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CREDIT = 'Photo credit Oh My Mahjong'

def head(title, size=78, kick='Year of the Goat · her profile', logo=False, fit=False, wrap='balance'):
    if fit:    # one natural line: the type is sized to the line, never stacked (round 3)
        return (f'<div style="position:relative;flex:none"><div class="caps" style="font-size:17px;color:#5a6b85">{e(kick)}</div>'
                f'<div class="cap" data-fit style="font-size:{size}px;line-height:1.08;margin-top:10px;white-space:nowrap;overflow:hidden">{title}</div></div>')
    if logo:   # the opener: Oh My Mahjong's logo leads, big, with the set name beside it
        return (f'<div style="flex:none;display:flex;align-items:center;gap:20px"><img src="{LOGO}" style="height:112px"><div><div class="caps" style="font-size:17px;color:#5a6b85">{e(kick)}</div>'
                f'<div class="cap" style="font-size:{size}px;line-height:1.0;margin-top:8px">{title}</div></div></div>')
    return (f'<div style="position:relative;flex:none"><div class="caps" style="font-size:17px;color:#5a6b85">{e(kick)}</div>'
            f'<div class="cap" style="font-size:{size}px;line-height:1.0;margin-top:10px;text-wrap:{wrap}">{title}</div></div>')
def leadin(label, line, size=33, wrap='balance'):   # her profile lead-ins as heart labels above her line (her note)
    return (f'<div style="flex:none;margin-top:18px"><div class="caps" style="font-size:20px;color:{PINK}">{e(label)} {HEART(22)}</div>'
            f'<div class="pf" style="font-size:{size}px;line-height:1.22;color:#2c3e63;margin-top:8px;text-wrap:{wrap}">{EMO(e(line))}</div></div>')
def credit(t=CREDIT): return f'<div style="flex:none;text-align:right;font:400 15px Bit;letter-spacing:.04em;color:#8b93a3;margin-top:8px">{t}</div>'
def chip(n, h, w, sw=56, fs=22):
    return (f'<div style="width:{w}px;background:#fff;border-radius:14px;box-shadow:0 2px 10px rgba(5,40,90,.13);overflow:hidden"><div style="height:{sw}px;background:{h}"></div>'
            f'<div style="padding:8px 4px 9px;text-align:center"><div style="font:700 {fs}px/1.1 Bit;color:{NAVY};letter-spacing:.03em">{e(n)}</div><div style="font:500 13px Bit;letter-spacing:.06em;color:#7a879c;margin-top:3px">{h.upper()}</div></div></div>')
def cta(big='Comment MATCH', small='to see every match card', fs=40):
    return (f'<div style="flex:none;display:flex;align-items:center;justify-content:center;gap:18px;margin-top:20px;margin-bottom:16px"><div style="background:{PINK};color:#fff;font:700 {fs}px Bit;padding:16px 34px;border-radius:99px;box-shadow:0 10px 22px rgba(200,50,95,.30);white-space:nowrap">{big}</div>'
            f'<div class="pf" style="font-size:{round(fs*.78)}px;line-height:1.12;color:{NAVY}">{small}</div></div>')
def mat(d, sz, tag=True, r=14):
    t = (f'<div style="position:absolute;left:5px;bottom:5px;background:rgba(117,70,94,.94);color:#fff;font:700 {max(10, round(sz*.085))}px Bit;letter-spacing:.1em;padding:3px 7px;border-radius:99px">RETIRED</div>' if tag and d['retired'] else '')
    return f'<div style="position:relative;width:{sz}px;height:{sz}px;border-radius:{r}px;background:url({u(d["img"])}) center/cover;box-shadow:0 4px 12px rgba(6,40,90,.18)">{t}</div>'

S = {}
# ---- 1. Why she matches everything (FIRST; a picture used nowhere else in the set) ----
S['02-why-she-matches-everything'] = (1, head('Why she matches<br>everything', 60, 'Year of the Goat · Oh My Mahjong', logo=True) +
    f'<div style="flex:1;min-height:0;margin-top:22px;border-radius:22px;background:url({url("assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5@2x.jpg")}) 50% 38%/cover;box-shadow:0 10px 26px rgba(6,40,90,.16);position:relative">'
    f'<div style="position:absolute;left:14px;bottom:14px;background:rgba(255,255,255,.95);border-radius:99px;padding:9px 20px;font:700 21px Bit;color:{NAVY}">52 Pantone colors</div>'
    f'<div style="position:absolute;right:14px;bottom:14px;background:rgba(255,255,255,.95);border-radius:99px;padding:9px 20px;font:700 21px Bit;color:{NAVY}">Natural birchwood backs</div></div>'
    f'<div class="pf" style="flex:none;font-size:31px;line-height:1.26;color:#2c3e63;margin-top:22px;text-wrap:balance">Natural-back tiles are our favorite: they go with nearly any mat. Add the 52 Pantone colors in her faces and there is always something to coordinate with.</div>'
    f'<div style="flex:none;display:flex;align-items:center;gap:10px;margin-top:20px">' + ''.join(mat(OMM[i], 86, False, 12) for i in (1, 2, 3, 9, 7)) +
    f'<div class="hand" style="flex:1;text-align:right;font-size:40px;line-height:1;white-space:nowrap;color:{PINK}">swipe to meet her &rarr;</div></div>')
# ---- 2. All 52 shades of her (slot 1) ----
G52 = ['dot-5', 'dot-6', 'dot-7', 'dot-9', 'flower-1', 'flower-3', 'flower-5', 'flower-6', 'dot-2', 'dot-3', 'dot-4', 'dot-8']
S['03-52-shades'] = (2, head('All 52 shades of her') + leadin('My type', 'Someone who can handle all 52 shades of me.') +
    f'<div style="flex:1;min-height:0;margin-top:20px;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:10px">' +
    ''.join(f'<div style="background:url({T(k)}) center/contain no-repeat;filter:drop-shadow(0 5px 8px rgba(60,40,70,.22))"></div>' for k in G52) + '</div>' + credit())
# ---- 3. the profile card (her words; text lines fill the card, no half-width columns) ----
BAGGAGE = 'Show up with baggage. A lavender and gold lacquered chest, to be precise.'   # round 3: her spoken line (10:40pm) has "and gold"; no forced break
box = lambda lab, line: (f'<div style="background:#fbf1ea;border-radius:20px;padding:20px 24px 23px"><div class="caps" style="font-size:18px;color:{PINK}">{HEART(20)} &nbsp;{e(lab)}</div>'
                         f'<div class="cap" style="font-size:30px;line-height:1.2;color:{NAVY};margin-top:9px">{EMO(line)}</div></div>')
PROFILE = (f'<div style="position:absolute;left:0;top:0;width:{CW}px;height:%(ph)spx;background:url({u("p/tiles-persp.jpg")}) 58%% 40%%/cover">'
           f'<div style="position:absolute;inset:0;background:linear-gradient(rgba(60,35,30,0) 38%%,rgba(74,44,40,.50) 62%%,rgba(74,44,40,.90))"></div>'
           f'<div style="position:absolute;left:{L}px;right:{L}px;bottom:26px;color:#fff">'
           f'<div style="display:flex;align-items:center;gap:14px"><span class="cap" style="font-size:80px;text-shadow:0 2px 12px rgba(40,20,10,.35)">Year of the Goat</span>{VER(50)}</div>'
           f'<div style="font:400 29px Bit;margin-top:8px;display:flex;align-items:center;gap:12px"><i style="width:17px;height:17px;border-radius:50%%;background:#57d06c;display:inline-block"></i>Dating Profile</div>'
           f'<div style="font:400 27px Bit;margin-top:8px;display:flex;align-items:center;gap:12px"><svg width="20" height="24" viewBox="0 0 20 24"><path d="M10 0C4.5 0 0 4.4 0 9.8 0 17 10 24 10 24s10-7 10-14.2C20 4.4 15.500 0 10 0zm0 13.300a3.600 3.600 0 110-7.200 3.600 3.600 0 010 7.200z" fill="#fff"/></svg>Lives at Oh My Mahjong</div>'
           f'<div style="font:700 27px Bit;margin-top:10px">Interests</div>'
           f'<div style="display:flex;gap:10px;margin-top:10px">' + ''.join(f'<span style="border:2px solid rgba(255,255,255,.9);border-radius:99px;padding:6px 17px;font:400 22px Bit;white-space:nowrap">{x}</span>' for x in ('Peacocks', 'Woodworking', 'Botanical gardens', 'Family heirlooms')) + '</div></div></div>'
           f'<div style="position:absolute;left:{L}px;top:%(bt)spx;width:calc({W}px / %(zoom)s);transform-origin:0 0;transform:scale(%(zoom)s);display:flex;flex-direction:column;gap:%(gap)spx">' +
           box('My type', 'Someone who can handle all 52 shades of me.') + box('Relationship status', 'It&rsquo;s complicated. I came with my own mat. 💅') +
           box('Most likely to', BAGGAGE) + '</div>')
S['01-profile'] = ('profile', PROFILE)
# ---- 4. Her baggage (slot 2): the chest, in Oh My Mahjong's words ----
fact = lambda t: f'<div style="display:flex;gap:10px;align-items:baseline"><span style="flex:none">{HEART(17)}</span><span>{t}</span></div>'
dot = lambda img, cap, pos='50% 50%', size='cover': (f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:168px"><div style="width:138px;height:138px;border-radius:50%;background:#fff url({img}) {pos}/{size} no-repeat;box-shadow:0 0 0 5px #fff,0 6px 16px rgba(6,40,90,.18)"></div>'
                                  f'<div style="font:600 17px/1.2 Bit;color:#3c4f73;text-align:center">{cap}</div></div>')
S['04-her-baggage'] = (3, head('Her baggage') + leadin('Most likely to', BAGGAGE, 31, wrap='wrap') +
    f'<div style="flex:1;min-height:0;display:flex;align-items:center;gap:8px;margin-top:10px"><div style="flex:1;align-self:stretch;background:url({u("p/chest-open.png")}) center/contain no-repeat;filter:drop-shadow(0 16px 18px rgba(80,40,60,.20))"></div>'
    f'<div style="flex:none;display:flex;flex-direction:column;gap:14px">{dot(u("p/drawer-1.png"), "Four drawers,<br>fitted lined trays", "50% 78%", "150%")}{dot(u("p/die.png"), "A 12-sided die in a<br>flower-shaped holder", "50% 50%", "82%")}{dot(u("p/chest-goat-side.png"), "A Goat cameo<br>on the side", "72% 72%", "330%")}</div></div>'
    f'<div style="flex:none;font:400 23px/1.3 Bit;color:#2c3e63;display:flex;flex-direction:column;gap:7px;margin-top:14px">'
    + fact('Soft lavender lacquer with a <b>high-gloss shine</b>') + fact('<b>Gold-tone</b> hinges; the lid is lined in <b>rose</b> suede-like fabric')
    + fact('Fluted clear acrylic handles with <b>champagne gold-tone</b> caps') + '</div>' + credit())
# ---- 5. Her colors (slot 3): the SIDE VIEW; back = birchwood + white, joined with a dovetail joint ----
def arrow(x1, y1, x2, y2):   # round 3: the callout arrows are back (navy line from the label to a ringed dot on the part it names); % of the photo box
    return (f'<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 100 100" preserveAspectRatio="none"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="3.2" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
            f'<div style="position:absolute;left:{x2}%;top:{y2}%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#fff;border:4px solid {NAVY};box-shadow:0 1px 4px rgba(6,40,90,.3)"></div>')
ARROWS = arrow(14, 9, 34, 27.500) + arrow(22, 54, 45, 45.500) + arrow(78, 90, 66, 81)
call = lambda x, y, t, w=0, right=False: (f'<div style="position:absolute;{"right" if right else "left"}:{x}px;top:{y}px;background:rgba(255,255,255,.96);border-radius:99px;padding:8px 18px;font:700 21px Bit;color:{NAVY};box-shadow:0 3px 10px rgba(6,40,90,.18);white-space:nowrap">{t}</div>')
S['05-her-colors'] = (4, head('Her colors', 84) +
    f'<div style="flex:1;min-height:0;margin-top:20px;border-radius:22px;background:#fff url({u("p/side-view.jpg")}) 50% 60%/cover;box-shadow:0 10px 26px rgba(6,40,90,.16);position:relative;overflow:hidden">'
    + ARROWS + call(18, 18, 'White acrylic') + call(18, 0, 'Dovetail joint').replace('top:0px', 'top:50%') + call(18, 0, 'Birchwood back', right=True).replace('top:0px', 'bottom:18px;top:auto') + '</div>'
    f'<div style="flex:none;margin-top:20px"><span class="caps" style="font-size:19px;color:{PINK}">Her back</span><span style="font:400 21px Bit;color:#5a6b85;margin-left:12px">birchwood and acrylic, joined with a dovetail joint</span></div>'
    f'<div style="flex:none;display:flex;gap:18px;margin-top:10px">{chip("BIRCHWOOD", BIRCH, 365, 62, 25)}{chip("WHITE", "#ece9e4", 365, 62, 25)}</div>'
    f'<div style="flex:none;margin-top:20px"><span class="caps" style="font-size:19px;color:{PINK}">Supporting colors</span><span style="font:400 21px Bit;color:#5a6b85;margin-left:12px">from her faces</span></div>'
    f'<div style="flex:none;display:flex;gap:12px;margin-top:10px">' + ''.join(chip(n, h, 114, 46, 15) for n, h in (('PINK', '#dd9cb1'), ('LILAC', '#887295'), ('PLUM', '#75465e'), ('SPRING GREEN', '#879b65'), ('BLUE', '#455d93'), ('SKY BLUE', '#a0bbdf'))) + '</div>' + credit())
# ---- 6. Her faces (slot 4): full faces incl. the dragons; one column of birchwood at most ----
ROWS = [['dot-1', 'dot-3', 'dot-5', 'dot-7', 'dot-9'], ['bam-1', 'bam-3', 'bam-5', 'bam-7', 'bam-9'], ['crak-1', 'crak-3', 'crak-5', 'crak-7', 'crak-9'],
        ['flower-1', 'flower-2', 'flower-3', 'flower-5', 'flower-8'], ['dragon-green', 'dragon-red', 'dragon-soap', 'wind-w', 'joker-1']]
S['06-her-faces'] = (5, head('Her faces', 84) +
    f'<div style="flex:1;min-height:0;margin-top:18px;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:repeat(5,1fr);gap:8px 8px">' +
    ''.join(''.join(f'<div style="background:url({T(k)}) center/contain no-repeat;filter:drop-shadow(0 4px 6px rgba(60,40,70,.2))"></div>' for k in row) +
            f'<div style="background:url({T("back-%d" % (i + 1))}) center/contain no-repeat;filter:drop-shadow(0 4px 6px rgba(60,40,70,.2))"></div>' for i, row in enumerate(ROWS)) + '</div>'
    f'<div style="flex:none;font:400 21.5px/1.34 Bit;color:#2c3e63;margin-top:14px;text-wrap:pretty"><b style="color:{NAVY}">Dots</b> are clusters of five-petal blossoms. <b style="color:{NAVY}">Bams</b> are slender bamboo groves. <b style="color:{NAVY}">Craks</b> sit on misty blue mountains. '
    f'Then <b style="color:{NAVY}">flowers</b>, <b style="color:{NAVY}">dragons</b>, <b style="color:{NAVY}">winds</b> wrapped in feathers, and the Goat. Far right: her birchwood back.</div>' + credit())
# ---- 7. Her best features (slot 5): goat, peacock, flowers, dragons, dots, in Oh My Mahjong's descriptions ----
ti = lambda k, w: f'<img src="{T(k)}" style="width:{w}px;display:block;filter:drop-shadow(0 5px 7px rgba(60,40,70,.22))">'
def feat(lab, ks, w, cap, gap=10):
    return (f'<div style="display:flex;flex-direction:column;align-items:center"><div class="caps" style="font-size:20px;color:{PINK}">{lab}</div>'
            f'<div style="display:flex;gap:{gap}px;margin-top:12px">{"".join(ti(k, w) for k in ks)}</div><div class="pf" style="font-size:23px;line-height:1.2;color:#3c4f73;text-align:center;margin-top:10px;text-wrap:balance">{cap}</div></div>')
S['07-her-best-features'] = (6, head('Her best features', 72) +
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-evenly;margin-top:6px">'
    f'<div style="display:flex;justify-content:space-evenly">{feat("The Goat", ["joker-1", "joker-2"], 164, "Her jokers: the Goat of the year,<br>crowned with flowers")}{feat("The peacock", ["bam-1"], 164, "In full display,<br>on her 1 Bam")}</div>'
    f'<div style="display:flex;justify-content:center">{feat("The flowers", ["flower-1", "flower-2", "flower-3", "flower-4", "flower-5"], 126, "Peony, orchid, plum blossom and more", 12)}</div>'
    f'<div style="display:flex;justify-content:space-evenly">{feat("The dragons", ["dragon-green", "dragon-red", "dragon-soap"], 112, "Two dragons, and a soap framed<br>in blue-and-white porcelain", 8)}{feat("The dots", ["dot-5", "dot-7", "dot-9"], 112, "Clusters of five-petal blossoms in<br>plum, rose, sapphire and jade", 8)}</div></div>' + credit())
# ---- 8. Racks she's into (slot 6): three real racks (the brands' own photos), her disclaimer word for word, the wall = ONE line of tiles ----
RACKS = [('Oh My Mahjong', 'Pink Quartz', '18.5-inch', 'p/rack-omm-pink-quartz.jpg'), ('My Fair Mahjong', 'Macaron Purple', '20-inch', 'p/rack-mfm-macaron-purple.jpg'), ('Miss Mahjong', 'Cornflower Blue Scalloped', '20-inch', 'p/rack-mm-cornflower-blue.jpg')]
rk = lambda b, n, ln, img: (f'<div style="display:flex;align-items:center;gap:26px"><div style="flex:none;width:420px;height:250px;border-radius:18px;background:#fff url({u(img)}) center/cover;box-shadow:0 6px 16px rgba(6,40,90,.16)"></div>'
                            f'<div><div class="caps" style="font-size:17px;color:#8a6a80;letter-spacing:.16em">{b}</div><div class="pf" style="font-size:40px;font-weight:600;line-height:1.08;color:{NAVY};margin-top:6px">{n}</div>'
                            f'<div style="display:inline-block;margin-top:12px;background:{NAVY};color:#fff;font:700 20px Bit;padding:6px 16px;border-radius:99px">{ln} rack</div></div></div>')
# round 3: "her wall" is gone (that photo is a 14-tile hand, not a wall); the three rack photos fill the card
S['08-racks'] = (7, head("Racks she&rsquo;s into", 78) +
    f'<div class="pf" style="flex:none;font-size:25.5px;line-height:1.27;color:#3c4f73;margin-top:14px;text-wrap:pretty">Racks are not required, but you can fit 14 of these onto an 18.5-inch rack, or opt for a larger 20- or 21-inch+ rack if you don&rsquo;t want the tiles to extend past the walls.</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-evenly;margin-top:6px">{"".join(rk(*r) for r in RACKS)}</div>'
    f'<div class="hand" style="flex:none;font-size:39px;line-height:1;white-space:nowrap;margin-top:4px"><span style="color:{NAVY}">all three picked for her tiles</span> <span style="color:#3b6fd6">&hearts;</span> &nbsp;now, who she&rsquo;s dating &rarr;</div>')
# ---- 9. Her soulmate (slot 7): the punchline lands under RELATIONSHIP STATUS; the picture is the real Find Your Mat-ch Table view ----
S['09-her-soulmate'] = (8, head('Her soulmate', 84) + leadin('Relationship status', 'It’s complicated. I came with my own mat. 💅', 35) +
    f'<div style="flex:1;min-height:0;margin-top:18px;display:flex;justify-content:center;align-items:center;container-type:size"><div style="width:min(100cqw,100cqh);height:min(100cqw,100cqh);border-radius:22px;background:url({u("fym/tv-goat.jpg")}) center/cover;box-shadow:0 10px 26px rgba(6,40,90,.18)"></div></div>'
    # round 4 (11:34pm): the mat is NAMED under the photo, then Official pair, then the Comment MATCH line
    f'<div data-fit style="flex:none;text-align:center;font:600 21px Bit;color:{NAVY};margin-top:16px;white-space:nowrap;overflow:hidden">Find <i class="pf" style="font-weight:600">Your</i> Mat-ch&trade; table view: Year of the Goat tiles on the Year of the Goat mat</div>'
    f'<div style="flex:none;display:flex;align-items:center;justify-content:center;gap:10px;margin-top:11px;white-space:nowrap">{VER(26)}<span class="caps" style="font-size:19px;color:{PINK}">Official pair</span></div>'
    f'<div data-fit style="flex:none;text-align:center;font:400 22px Bit;color:#3c4f73;margin-top:9px;margin-bottom:8px;white-space:nowrap;overflow:hidden"><b style="color:{PINK}">Comment MATCH</b> for a link to our free mockup tool, <b style="color:{NAVY}">Find <i class="pf" style="font-weight:600">Your</i> Mat-ch&trade;</b></div>')
# ---- 10. But she likes to play the field: Oh My Mahjong, current and retired, FULL mats (slot 8) ----
more = (f'<div style="border-radius:16px;background:#5f8049;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 4px 12px rgba(6,40,90,.18)">'
        f'<div class="cap" style="font-size:50px;line-height:1">20+</div><div style="font:700 13px/1.25 Bit;letter-spacing:.12em;margin-top:6px">OH MY MAHJONG<br>MATCHES</div></div>')
grid_omm = (f'<div style="display:grid;grid-template-columns:repeat(5,140px);grid-auto-rows:140px;gap:12px;justify-content:space-between">'
            f'<div style="grid-column:span 2;grid-row:span 2;border-radius:20px;background:url({u(OMM[0]["img"])}) center/cover;box-shadow:0 6px 16px rgba(6,40,90,.2)"></div>' + ''.join(mat(d, 140, True, 16) for d in OMM[1:]) + more + '</div>')
S['10-play-the-field-omm'] = (9, head('But she likes to play the field', 58, fit=True) +
    f'<div class="pf" data-fit style="flex:none;font-size:32px;font-weight:600;line-height:1.2;color:{NAVY};margin-top:12px;white-space:nowrap;overflow:hidden">Our favorite Oh My Mahjong matches, current and retired.</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center">{grid_omm}</div>' + cta(fs=40).replace('margin-top:20px', 'margin-top:8px'))
# ---- 11. more brands (slot 9) ----
m6 = OTHER[:6]
S['11-play-the-field-more'] = (10, head('And our favorite non-OMM matches across brands', 54, wrap='wrap').replace('line-height:1.0', 'line-height:1.06') +
    f''
    f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,236px);justify-content:space-between;align-content:space-evenly;margin-top:6px">' +
    ''.join(f'<div>{mat(d, 236, False, 18)}<div style="font:700 21px/1.1 Bit;color:{NAVY};margin-top:9px">{e(d["mat"])}</div><div style="font:400 17px Bit;color:#5a6b85;margin-top:2px">{e(d["brand"])}</div></div>' for d in m6) + '</div>' + cta(small='for all her match cards', fs=38))
# ---- 12. ...and N more (slot 10) ----
rest = OTHER[6:]; NMORE = len(rest)
assert NMORE == 32, NMORE
# round 4 (11:34pm): 5 columns (bigger mats), one more row, ONE count line. 7 x 5 = 35 cells = all 32 mats + a 3-wide Comment MATCH block,
# so "+32 more" is exactly what is shown. No "38", no holiday count.
MS = 126; cells = [mat(d, MS, False, 13) for d in rest]
block = (f'<div style="grid-column:3/span 3;border-radius:18px;background:{PINK};color:#fff;display:flex;align-items:center;justify-content:center;gap:14px;box-shadow:0 8px 20px rgba(200,50,95,.32);white-space:nowrap">'
         f'<div><div style="font:700 17px Bit;letter-spacing:.16em">COMMENT</div><div class="cap" style="font-size:46px;line-height:1;margin-top:2px">MATCH</div></div><div class="pf" style="font-size:25px;line-height:1.12">for the<br>whole album</div></div>')
assert len(cells) + 3 == 35
S['12-and-more'] = (11, head(f'+{NMORE} more matches', 60) +
    f'<div class="pf" style="flex:none;font-size:27px;line-height:1.22;color:#3c4f73;margin-top:8px;white-space:nowrap">from {CNT["other_brands"]} more brands, each on its own match card</div>'
    f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center"><div style="display:grid;grid-template-columns:repeat(5,{MS}px);grid-auto-rows:{MS}px;gap:9px 16px;justify-content:center">{"".join(cells)}{block}</div></div>')

FIT = '<script>document.fonts.ready.then(()=>document.querySelectorAll("[data-fit]").forEach(el=>{let f=parseFloat(getComputedStyle(el).fontSize);while(el.scrollWidth>el.clientWidth&&f>12){f-=.5;el.style.fontSize=f+"px"}}))</script>'
BARS = lambda n: ''.join(f'<i style="background:{"#054689" if j == n else "rgba(5,70,137,.16)"}"></i>' for j in range(1, NB + 1))
def page(name, story):
    bar, inner = S[name]; CH = 1460 if story else 1281; T0 = 78 if story else 48; HC = (1297 if story else CH - 150) - T0   # story: card y 84..1836; round 3 (FYM-REEL-RULES rule 30, Dec 10 10:52pm): words start at y ~175 (was 250), composed from the top down
    if bar == 'profile':
        ph = 838 if story else 690; body = inner % {'ph': ph, 'bt': ph + (34 if story else 26), 'gap': 26 if story else 17, 'zoom': 1}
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

# ---- 13. the end card (plain graphic): 5 match cards + an obvious Find Your Mat-ch phone ----
def phone(screen, w, rot=0, extra=''):
    h = round(w * 2.06); r = round(w * .135)
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{r}px;background:#fff;box-shadow:0 0 0 3px #d9dbe2,0 0 0 {round(w*.035)}px #fff,0 0 0 {round(w*.035)+3}px #cfd2da,0 30px 50px rgba(30,20,60,.35);transform:rotate({rot}deg);{extra}">'
            f'<div style="position:absolute;inset:0;border-radius:{r}px;overflow:hidden;background:#fff url({screen}) top center/100% auto no-repeat"></div>'
            f'<div style="position:absolute;left:50%;top:{round(w*.03)}px;width:{round(w*.30)}px;height:{round(w*.075)}px;margin-left:-{round(w*.15)}px;border-radius:99px;background:#16171c"></div></div>')
FAN = [2, 1, 3]   # round 4: THREE big match cards (her #1 the Goat mat in the middle, Anastasia, Flor de Oro) so they can be read
def lockup(w, tag_col='#f56c8c'):   # the standard Mahj Matchmaker lockup: wordmark + the pink tagline ribbon (assets/brand/mahjmatchmaker-wordmark.png, redrawn sharp at any size)
    return (f'<div style="width:{w}px"><img src="{WM}" style="width:{w}px;display:block"><div style="margin-top:{round(w*.022)}px;background:{tag_col};color:#fff;text-align:center;font:700 {w*.0345:.1f}px Bit;letter-spacing:.2em;'
            f'padding:{w*.019:.1f}px 0 {w*.017:.1f}px;white-space:nowrap">MATCHING MAHJONG TILES, MATS &amp; RACKS</div></div>')
def endcard(story):
    """Round 3: the five match cards sit in ONE ROW (each card ~90% visible; the old fan hid four of them behind the first), the phone label
    and its handwritten line run parallel, and the sign-off is the standard lockup with its tagline, centred."""
    Hh = 1920 if story else 1350
    G = (dict(top=172, lg=108, kick=24, ts=128, fy=636, cw=312, step=336, pw=212, px=806, py=1090, pill=60, by=1104, txt=38, bw=690, lab=24, lk=400, ly=1548, sv=29) if story else
         dict(top=40, lg=80, kick=19, ts=92, fy=372, cw=312, step=336, pw=176, px=842, py=812, pill=54, by=826, txt=32, bw=720, lab=21, lk=360, ly=1246, sv=27))
    cw = G['cw']; ch = round(cw * 1.25); rots = [-3, 0, 3]; ys = [.03, 0, .03]; order = [0, 2, 1]; x0 = (1080 - cw - 2 * G['step']) // 2
    fan = ''.join(f'<div style="position:absolute;left:{x0 + i * G["step"]}px;top:{G["fy"] + round(ys[i] * ch)}px;width:{cw}px;height:{ch}px;border-radius:{round(cw*.055)}px;background:url({card(FAN[i])}) center/cover;transform:rotate({rots[i]}deg);box-shadow:0 12px 26px rgba(30,20,60,.28);z-index:{order.index(i) + 1}"></div>' for i in range(3))
    ph = round(G['pw'] * 2.06)
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, Hh, PLUM)} html,body{{background:#f6e9df}}</style></head><body>
<div style="position:absolute;right:-200px;top:-200px;width:700px;height:700px;border-radius:50%;background:#f9dccf"></div><div style="position:absolute;left:-220px;bottom:-240px;width:680px;height:680px;border-radius:50%;background:#efdccd"></div>
<div style="position:absolute;left:0;right:0;top:{G['top']}px;text-align:center"><img src="{LOGO}" style="height:{G['lg']}px;display:block;margin:0 auto"><div class="caps" style="font-size:{G['kick']}px;color:#5a6b85;margin-top:12px">Year of the Goat · her profile</div>
<div class="cap" style="font-size:{G['ts']}px;line-height:.96;margin-top:8px">She&rsquo;s been<br><span style="color:{LILAC}">MAT-ched!</span></div></div>
{fan}
<div style="position:absolute;left:{G['px']}px;top:{G['py']}px;z-index:9">{phone(u("fym/screen-00.jpg"), G['pw'], 5)}</div>
<div style="position:absolute;left:{G['px'] - 50}px;width:{G['pw'] + 100}px;top:{G['py'] + ph - 26}px;text-align:center;z-index:9;transform:rotate(-3deg)"><span style="display:inline-block;background:{NAVY};color:#fff;border-radius:99px;padding:9px 18px;font:700 {G['lab']}px Bit;white-space:nowrap;box-shadow:0 8px 18px rgba(5,40,90,.3)">Find <i class="pf" style="font-weight:600">Your</i> Mat-ch&trade;</span></div>
<div style="position:absolute;left:60px;top:{G['by']}px;width:{G['bw']}px">
<div style="display:inline-block;background:{PINK};color:#fff;font:700 {G['pill']}px Bit;padding:{round(G['pill']*.33)}px {round(G['pill']*.8)}px;border-radius:99px;white-space:nowrap;box-shadow:0 12px 26px rgba(200,50,95,.32)">Comment MATCH</div>
<div class="pf" style="font-size:{G['txt']}px;line-height:1.24;color:{NAVY};margin-top:{round(G['txt']*.6)}px;text-wrap:pretty">for TWO links: her album of <b style="color:{PINK};font-weight:600">{CNT["non_holiday"]}&nbsp;match&nbsp;cards</b> and <span style="white-space:nowrap">Find <i>Your</i> Mat&#8209;ch&trade;</span>.</div>
<div style="font:700 {G['sv']}px Bit;color:{NAVY};margin-top:{round(G['txt']*.55)}px;white-space:nowrap">Save 10% at Oh My Mahjong with code <span style="color:{PINK}">MAHJMATCH</span></div></div>
<div style="position:absolute;left:{(1080 - G['lk']) // 2}px;top:{G['ly']}px">{lockup(G['lk'])}</div></body></html>"""

# ---- middle post: "Year of the Goat by Oh My Mahjong: current and retired Oh My Mahjong matches" (full mats, no album numbers, full frame) ----
# Round 3 (10:40pm + 10:41pm): the plum ground "makes all the mats look awful": NO dark ground anywhere. Two light colourways for her to pick:
# LILAC (soft lilac, ties to the lavender chest) and NEUTRAL (warm cream, brand "Warm cream"/"Paper cream"). The code line is OFF the image (caption has it).
# 10:55pm: peach + green make the purples pop: lilac = lilac ground with PEACH accents; neutral = warm cream with PEACH + GREEN accents. No lilac-on-lilac, grey or plum.
# ROUND 4 (11:34pm): her pick = NEUTRAL with NO green: off-white + peach only ("green fights the mats"). Lilac version retired. Our logo stays.
WAYS = {'neutral': dict(bg='#f8f1e6', b1='#f9d9c8', b2='#fbe6da', sub='#3c4f73', cap=PINK, sh='rgba(90,60,30,.20)')}
def middle(way):
    C = WAYS[way]; cell, gap = 160, 12; gw = 6 * cell + 5 * gap
    g = (f'<div style="position:absolute;left:{(1080-gw)//2}px;top:316px;display:grid;grid-template-columns:repeat(6,{cell}px);grid-auto-rows:{cell}px;gap:{gap}px">'
         f'<div style="grid-column:span 2;grid-row:span 2;border-radius:20px;background:url({u("fym/tv-goat.jpg")}) center/cover;box-shadow:0 8px 20px {C["sh"]};position:relative"></div>' + ''.join(mat(d, cell, True, 14).replace('rgba(117,70,94,.94)', 'rgba(5,70,137,.94)').replace('rgba(6,40,90,.18)', C['sh']) for d in OMM[1:]) + '</div>')
    return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1350, LILAC)} html,body{{background:{C['bg']}}}</style></head><body>
<div style="position:absolute;right:-240px;top:-260px;width:760px;height:760px;border-radius:50%;background:{C['b1']}"></div><div style="position:absolute;left:-260px;bottom:-300px;width:800px;height:800px;border-radius:50%;background:{C['b2']}"></div>
<img src="{LOGO}" style="position:absolute;left:{(1080-gw)//2}px;top:56px;height:212px">
<div style="position:absolute;left:372px;right:40px;top:58px"><div class="cap" style="font-size:80px;line-height:.98;color:{NAVY};white-space:nowrap">Year of the Goat</div>
<div class="pf" style="font-size:41px;line-height:1.16;color:{C['sub']};margin-top:16px">Current and retired<br>Oh My Mahjong matches</div></div>
{g}
<div style="position:absolute;left:0;right:0;top:1024px;text-align:center;font:700 21px Bit;letter-spacing:.16em;text-transform:uppercase;color:{C['cap']}">Our favorite Oh My Mahjong matches &nbsp;·&nbsp; 20+ and counting</div>
<div style="position:absolute;left:40px;right:40px;top:1076px;display:flex;align-items:center;justify-content:center;gap:26px"><div style="background:{PINK};color:#fff;font:700 56px Bit;padding:20px 48px;border-radius:99px;box-shadow:0 12px 26px rgba(200,50,95,.30);white-space:nowrap">Comment MATCH</div>
<div class="pf" style="font-size:40px;line-height:1.12;color:{NAVY}">to see every<br>match card</div></div>
<div style="position:absolute;left:{(1080-440)//2}px;top:1218px">{lockup(440)}</div>
</body></html>"""

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import textfit
AUDIT = '--audit' in sys.argv
async def main():
    only = ([a for a in sys.argv[1:] if not a.startswith('--')] or [None])[0]; only = only.split(',') if only else None
    jobs = []
    for name in S:
        jobs.append((name, False, page(name, False), B + f'intro-framed/{name}.jpg', (1080, 1350)))
        jobs.append((name, True, page(name, True), B + f'intro-story/frames/story-{name}.jpg', (1080, 1920)))
    jobs.append(('13-shes-been-matched', False, endcard(False), B + 'intro-framed/13-shes-been-matched.jpg', (1080, 1350)))
    jobs.append(('13-shes-been-matched', True, endcard(True), B + 'intro-story/frames/story-13-shes-been-matched.jpg', (1080, 1920)))
    for way in WAYS: jobs.append(('middle-' + way, False, middle(way), B + f'middle/omm-current-and-retired-{way}.jpg', (1080, 1350)))
    os.makedirs(B + 'intro-framed', exist_ok=True); os.makedirs(B + 'intro-story/frames', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox'])
        for name, story, h, out, (w, hh) in jobs:
            if only and not any(o in name for o in only): continue
            pg = await b.new_page(viewport={'width': w, 'height': hh}, device_scale_factor=2)
            hp = f'{TMP}{"s-" if story else ""}{name}.html'; open(hp, 'w').write(h)
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            if AUDIT:   # scripts/social/textfit.py: line boxes -> sidecar for layout_lint.py. REPORT ONLY: nothing is re-set and no image is written (approved cards stay as they are)
                await pg.evaluate(textfit.FIT_JS); json.dump(await pg.evaluate('textfit(false)'), open(out + '.lines.json', 'w'), indent=0); await pg.close(); continue
            png = hp[:-5] + '.png'; await pg.screenshot(path=png); await pg.close()
            Image.open(png).convert('RGB').resize((w, hh), Image.LANCZOS).save(out, quality=93); os.remove(png); print(out[len(R):])
        await b.close()
SP_VER = VER
if __name__ == '__main__': asyncio.run(main())
