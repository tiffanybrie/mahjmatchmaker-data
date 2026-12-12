#!/usr/bin/env python3
"""Put the approved Year of the Goat dating-profile CAROUSEL on the album page block (Tiffany Dec 12: "why is the carousel not
posted on the album page? Why do I have to come in here and ask that?"). The block was staged Dec 10 12:13pm, before her round-4
carousel (11:34pm); build_block.py defined CAROUSEL() but never called it for Goat. Same section, CSS and place as Deco Indigo
(after Colors, before Top Oh My Mahjong matches), all 13 slides in the posted order, images pinned to <sha>.
Usage: python3 patch_carousel.py <sha>   (edits year-of-the-goat-codeblock.html in place; refuses twice)"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(HERE, 'year-of-the-goat-codeblock.html')
SHA = sys.argv[1]; CDN = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{SHA}/'
P = 'assets/social/year-of-the-goat-launch/intro-framed/'
slides = sorted(x.rsplit('/', 1)[1] for x in subprocess.run(['git', '-C', HERE, 'ls-tree', '--full-tree', '--name-only', SHA, P], capture_output=True, text=True).stdout.split() if x.endswith('.jpg'))
assert len(slides) == 13, f'expected the 13 posted slides at {SHA}, found {len(slides)}'
h = open(F, encoding='utf-8').read()
assert 'dating-profile' not in h, 'carousel already in the block'
imgs = ''.join(f'<img src="{CDN}{P}{s}" data-lb="" alt="Year of the Goat dating profile, slide {i + 1}" loading="lazy">' for i, s in enumerate(slides))
car = ('<style>.mm3-car{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 14px;-webkit-overflow-scrolling:touch}'
       '.mm3-car img{flex:0 0 min(78vw,360px);width:min(78vw,360px);height:auto;border-radius:14px;scroll-snap-align:center;box-shadow:0 8px 22px rgba(6,40,90,.14)}</style>'
       '<section id="dating-profile" style="max-width:1100px;margin:26px auto 10px;padding:0 16px"><h2>Meet Year of the Goat</h2>'
       '<p class="mm3-sub">Her dating profile: swipe through to meet her colors, her best features, the racks she is into and her soulmate mat.</p>'
       f'<div class="mm3-car">{imgs}</div></section>\n')
anchor = '<section id="top-omm-matches">'
assert h.count(anchor) == 1
h = h.replace(anchor, car + anchor)
open(F, 'w', encoding='utf-8').write(h)
print('carousel added:', len(slides), 'slides, pinned', SHA[:9])
