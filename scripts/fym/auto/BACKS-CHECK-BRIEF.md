# Table view walls: back check (one agent per group of sets)

Why: in Find Your Mat-ch's Table view, each tile set's walls are drawn from a small patch of the REAL tile backs cut from a store
photo. These sets still draw a flat colour. Your job: for each set you are given, find a photo that shows the tile BACKS and mark
where they are, or say plainly that no photo shows them.

Files (WORK=/tmp/fymauto/backs):
- `$WORK/sheets/<slug>.jpg`  contact sheet of every photo for the set, labelled a, b, c ... with full-size pixel sizes
- `$WORK/img/<slug>/<letter>.jpg`  the full-size photos
- `$WORK/cands.json`  the set list (name, brand, where the photos came from)

What a tile BACK is: the side of a mahjong tile with no symbol, the same on every tile of the set (often a solid colour, sometimes a
pattern, glitter, pearl, marble or tortoise). It shows as the coloured layer behind the white face, on the long side of a wall of
tiles, or as tiles lying face down. A mat, box, bag, rack, card, pusher or the white tile FACE is NOT a back.

For each set:
1. Open the sheet with the Read tool. Then open full-size photos that might show backs (face-down tiles, walls, stacks, the
   back of a tile in someone's hand, a close-up of the colour layer).
2. HOW THE APP USES IT: the patch is drawn into ONE wall tile (a random 60% window of it). So the patch must look like ONE tile
   back: never a tray, wall or row of several tiles (the seams between tiles turn every wall tile into a grid of small tiles;
   QA held 1.25.25 for exactly that). Two forms:
   - "box": ONE box inside ONE back, as fractions 0-1 of that FULL-SIZE photo `[x0, y0, x1, y1]`: back only, no seam, no white
     face, no table, mat, shadow or background. At least 100 px on both sides at full size.
   - "boxes": for patterned backs (marble, swirl, wood, tortoise) where single backs are tilted or each clean area is 80-100 px:
     FOUR boxes, each inside a DIFFERENT single back (no seam in any), each at least 80 px a side at full size. They are blended
     into a 2x2 sheet (builder/table_view/patch_sheet_nov20.py) so the wall shows the real pattern at its real scale.
   If neither fits, say so (step 4).
3. CHECK YOUR CROP before you write it:
   `python3 -I -c "import sys;from PIL import Image;p,l,s=sys.argv[1:4];b=[float(x) for x in s.split(',')];im=Image.open(f'/tmp/fymauto/backs/img/{p}/{l}.jpg');W,H=im.size;c=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)));c.save(f'/tmp/fymauto/backs/preview-{p}.png');print(c.size)" <slug> <letter> x0,y0,x1,y1`
   then open `/tmp/fymauto/backs/preview-<slug>.png` with Read. It must show only tile backs. Fix and re-check until it does.
   Then run the machine check the build uses: `python3 /tmp/sw2/scripts/checks/wall_patch_check.py /tmp/fymauto/backs/preview-<slug>.png`.
   BAD on a crop with a seam, gap, face or second tile: fix the box. BAD only because one back carries a busy print (florals,
   glitter, confetti): keep the box and say "busy print, one back" in "note" (the run looks and records it by eye).
4. If no photo shows the backs well enough (none at all, too small, blurred, or always mixed with faces), write the "none" form
   with the honest reason. Never guess, never pick a similar colour from a mat or box.

Write ONE file per set: `$WORK/decisions/<slug>.json`
- found:  `{"slug": "...", "photo": "c", "box": [0.21, 0.40, 0.33, 0.55], "size": [w, h], "look": "solid|pattern|glitter|pearl|marble|tortoise|other", "note": "one face-down pink back"}`
- found, four backs: same with `"boxes": [[x0,y0,x1,y1], x4]` in place of "box" (check each with the crop command)
- none:   `{"slug": "...", "none": true, "checked": 7, "why": "checked 7 listing photos: none shows the back"}` (say what you saw, e.g. "backs only visible as 10 px edges")

Rules: do not install anything (no pip). Do not edit any other file. Do not open any web page. Finish every set you were given,
then reply with one line per set: slug, found/none, photo letter, look.
