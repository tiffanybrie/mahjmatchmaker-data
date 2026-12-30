#!/usr/bin/env python3
"""POST LAYOUT CHECK for still social graphics (carousel cards, end cards, stories). Tiffany Dec 30 2026 2:50pm, on the
Beaumont middle-post end card she posted unhappy: "The cards are just wrong and smashed up at the top into the text, and
the text is like all this weird spacing ... you're still doing pink and blue everywhere with the circle dots ... You keep
defaulting into a previous branding."  Test case kept: scripts/checks/test-cases/beaumont-endcard-dec30.jpg (must FAIL).

Usage: post_layout_check.py <image> [...]     exit 1 on FAIL
  1 GROUND    a designed card (flat ground, not a full-bleed photo) sits on WHITE (brand suite Dec 20: white, clean, the
              12 wheel colours as accents). A flat blush/cream/pink ground = the old look = FAIL.
  2 CROWDING  the picture never runs into the headline: between the text block and the image block under it there is a
              clear band of at least 2% of the height. No band = "smashed into the text" = FAIL.
  4 MARGIN    logos, text and picture grids keep a buffer of 5% of the short side from every edge (Tiffany Dec 30 2:51pm on
              the Year of the Goat OMM card: "not enough border ... in print media that would get sliced off"). Something
              that runs right off the edge on purpose (a bleed) is fine. Test case: goat-omm-matches-dec11.jpg (must FAIL).
  5 FILL      no empty rectangle bigger than 8.5% of the card inside the margins (Tiffany Dec 30 2:52pm on the Oasis card:
              small text with space under it, "awkward formatting gaps"; "you have the space"). Test: oasis-matched-dec30.jpg.
  3 RHYTHM    the gaps between blocks are even: no empty band over 12% of the height anywhere (bottom included) = FAIL; gaps that differ by more
              than 3x are printed as 'look' for the builder to view before sending. (old wording: no empty band over 12% of the height anywhere (bottom included).
"""
import sys, numpy as np
from PIL import Image
bad = 0; FILL = 0.085
for p in sys.argv[1:]:
    im = Image.open(p).convert('RGB'); W, H = im.size; a = np.asarray(im).astype(int); F = []; N = []; N = []
    edge = np.concatenate([a[:int(H*.02)].reshape(-1, 3), a[-int(H*.02):].reshape(-1, 3), a[:, :int(W*.02)].reshape(-1, 3), a[:, -int(W*.02):].reshape(-1, 3)])
    med = np.median(edge, 0); flat = (np.abs(edge - med).max(1) < 14).mean()
    if flat < 0.45: print(f'PASS {p}: full-bleed picture (layout rules for designed cards do not apply)'); continue
    if med.min() < 244 or med.max() - med.min() > 6: F.append(f'GROUND: flat ground is rgb{tuple(int(x) for x in med)}, not white: the old blush/pink look. Brand suite = white ground, wheel colours as accents (docs/brand/BRAND-SUITE.md)')
    # 4 margin: nothing designed (logo, text, picture grid) inside the outer 5% unless it bleeds right off that edge on purpose
    strong = np.abs(a - med).max(2) > 60; m = int(round(min(W, H) * .05)); e = max(2, int(min(W, H) * .004)); tight = []
    for name, band, lip in (('left', strong[:, e:m], strong[:, :e]), ('right', strong[:, W - m:W - e], strong[:, W - e:]), ('top', strong[e:m, :], strong[:e, :]), ('bottom', strong[H - m:H - e, :], strong[H - e:, :])):
        ax = 1 if name in ('left', 'right') else 0
        rows = band.any(ax) & ~lip.any(ax)          # content in the band on lines where nothing reaches the edge itself
        if rows.mean() > .03: tight.append(f'{name} ({rows.mean():.0%} of that side)')
    if tight: F.append(f'MARGIN: content sits inside the outer 5% ({m}px) without bleeding off: ' + ', '.join(tight) + '. Keep a buffer; in print this would be sliced off')
    # 5 fill: the largest empty rectangle inside the margins (a hole beside or under small text)
    gh, gw = 60, 48; ins = strong[m:H - m, m:W - m]; hh, ww = ins.shape
    g = np.array([[ins[r * hh // gh:(r + 1) * hh // gh, c * ww // gw:(c + 1) * ww // gw].mean() > .004 for c in range(gw)] for r in range(gh)])
    best = 0; hist = np.zeros(gw, int); box = None
    for r in range(gh):
        hist = np.where(g[r], 0, hist + 1); st = []
        for c in range(gw + 1):
            h = hist[c] if c < gw else 0; start = c
            while st and st[-1][1] >= h:
                c0, h0 = st.pop(); ar = h0 * (c - c0)
                if ar > best and h0 >= 5 and c - c0 >= 10: best = ar; box = (c0, r - h0 + 1, c - c0, h0)
                start = c0
            st.append((start, h))
    frac = best / (gh * gw)
    if frac > FILL: F.append(f'FILL: an empty area of {frac:.0%} of the card (about {box[2] * ww // gw}x{box[3] * hh // gh}px at x={m + box[0] * ww // gw}, y={m + box[1] * hh // gh}): make the text or the picture beside it bigger so the space is used')
    elif frac > FILL * .7: N.append(f'empty area of {frac:.0%} at x={m + box[0] * ww // gw}, y={m + box[1] * hh // gh}')
    # ground mask: anything within 16 of the ground colour OR a pale low-contrast tint of it (old circle blobs) counts as empty
    d = np.abs(a - med).max(2); x0, x1 = int(W * .08), int(W * .92)
    cov = (d[:, x0:x1] > 30).mean(1); on = cov > 0.012
    blocks = []; y = 0
    while y < H:
        if on[y]:
            s = y
            while y < H and on[y]: y += 1
            blocks.append([s, y, float(cov[s:y].mean())])
        else: y += 1
    # join line spacing (gaps under 1% of height)
    j = []
    for b in blocks:
        if j and b[0] - j[-1][1] < H * .01: j[-1] = [j[-1][0], b[1], max(j[-1][2], b[2])]
        else: j.append(b)
    blocks = [b for b in j if b[1] - b[0] > H * .008]
    # 2 crowding: inside one block, coverage steps from text-like (<35%) to picture-like (>55%) with no empty row between
    for s, e, _ in blocks:
        c = cov[s:e]; k = max(3, int(H * .01)); sm = np.convolve(c, np.ones(k) / k, 'same')
        if e - s > H * .2 and sm[:int((e - s) * .35)].min() < .35 and sm.max() > .55 and (sm[:int((e - s) * .3)] < .35).mean() > .3:
            F.append(f'CROWDING: text and picture run together from y={s} to y={e} of {H} with no clear band between them (cards smashed into the headline)'); break
    gaps = [blocks[i + 1][0] - blocks[i][1] for i in range(len(blocks) - 1)]
    if len(gaps) >= 2 and max(gaps) > 3 * max(min(gaps), 1): N.append(f'RHYTHM: uneven spacing, gaps between blocks run from {min(gaps)}px to {max(gaps)}px')
    ends = ([blocks[0][0]] if blocks else []) + gaps + ([H - blocks[-1][1]] if blocks else [])
    if blocks and max(ends) > H * .12: F.append(f'RHYTHM: an empty band of {max(ends)}px ({max(ends) / H:.0%} of the height)')
    bad += bool(F); print(('FAIL ' if F else 'PASS ') + p); [print('  - ' + x) for x in F]; [print('  . look: ' + x) for x in N]
sys.exit(1 if bad else 0)
