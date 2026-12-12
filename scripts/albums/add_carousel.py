#!/usr/bin/env python3
"""Put an album's approved dating-profile CAROUSEL on its album page code block (Tiffany Dec 12, after Year of the Goat launched
without it: "Why do I have to come in here and ask that?"). Same markup, CSS and place as Deco Indigo / Lagoon / Mulberry: right
after the "Colors" section, before the first matches section. Slides = assets/social/<key>-launch/intro-framed/*.jpg at <sha>
(the framed slides that were posted), in file order. Alt text "<Set> dating profile, slide N" is what album_ledger.py reads on the
live page (carousel_on_album_page; launch_gate shows CAROUSEL MISSING by name on the front door).
Usage: add_carousel.py <codeblock.html> <launch-key> "<Set name>" <sha>     (edits in place; refuses if a carousel is already there)"""
import os, re, subprocess, sys
F, KEY, NAME, SHA = sys.argv[1:5]
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = f'assets/social/{KEY}-launch/intro-framed/'
ls = subprocess.run(['git', '-C', R, 'ls-tree', '--full-tree', '--name-only', SHA, P], capture_output=True, text=True).stdout.split()
key = lambda f: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', f)]
slides = sorted((x.rsplit('/', 1)[1] for x in ls if x.endswith('.jpg')), key=key)
assert len(slides) >= 5, f'only {len(slides)} framed slides at {SHA}:{P}'
h = open(F, encoding='utf-8').read()
assert 'dating-profile' not in h, 'carousel already in the block'
CDN = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{SHA}/'
imgs = ''.join(f'<img src="{CDN}{P}{s}" data-lb="" alt="{NAME} dating profile, slide {i + 1}" loading="lazy">' for i, s in enumerate(slides))
car = ('<style>.mm3-car{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 14px;-webkit-overflow-scrolling:touch}'
       '.mm3-car img{flex:0 0 min(78vw,360px);width:min(78vw,360px);height:auto;border-radius:14px;scroll-snap-align:center;box-shadow:0 8px 22px rgba(6,40,90,.14)}</style>'
       f'<section id="dating-profile" style="max-width:1100px;margin:26px auto 10px;padding:0 16px"><h2>Meet {NAME}</h2>'
       '<p class="mm3-sub">Her dating profile: swipe through to meet her colors, her best features, the racks she is into and her soulmate mat.</p>'
       f'<div class="mm3-car">{imgs}</div></section>\n')
m = re.search(r'<h2[^>]*>Colors', h); assert m, 'no Colors section to place the carousel after'
j = h.find('<section', m.end()); assert j > 0, 'no section after Colors'
open(F, 'w', encoding='utf-8').write(h[:j] + car + h[j:])
print(F, 'carousel added:', len(slides), 'slides:', ' '.join(slides), '| pinned', SHA[:9])
