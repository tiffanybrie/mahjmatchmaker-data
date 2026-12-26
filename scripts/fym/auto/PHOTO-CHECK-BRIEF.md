# FYM photo check brief (one reviewer per batch of sheets)

You decide, by LOOKING, whether each new partner product's store photo is good enough for the Find Your Mat-ch app, and pick which photo to use.
Inputs per sheet NN: /tmp/fymauto/sheets/NN.jpg (rows "#no KIND · brand · name $price", photos labelled a-h, pixel size under each) and
/tmp/fymauto/sheets/NN.json (the same rows with id, photos list, store text). Full-size photos: /tmp/fymauto/img/<id>/<n>.jpg (a=0, b=1, ...).
Open each sheet jpg with the Read tool. Open a full-size photo only when you need it (tile back colour, a mat edge, a watermark).

Write ONE file per sheet: /tmp/fymauto/decisions/sNN.json = {"<id>": {...}, ...} with one entry for EVERY row on that sheet:
- pass: {"ok": true, "photo": "<letter>", ...}  pick the photo showing the WHOLE product, flat and top-down if one exists
  - MAT: add "cls": "A" if that photo is a flat, top-down shot of the whole mat (edges visible), else "cls": "C", "why": "<short reason>"
    (e.g. "no flat, top-down photo of this mat yet."). "hol": true ONLY for Christmas / Hanukkah / snowy-winter designs.
    For a variant row (name ends "· <colour>"), the chosen photo must show THAT colour.
  - TILE SET: "back": "#rrggbb" = the colour of the tile BACKS (the plain coloured side; read it from a photo, open full size).
    If a photo clearly shows a group of tile backs, add "back_photo": "<letter>", "back_box": [x0, y0, x1, y1] as fractions 0-1 of
    that full-size photo, tightly around backs only (the box must come out at least 100 px each side at full size). Else omit both.
    "hol": true only for Christmas / Hanukkah / winter sets.
  - RACK: only a photo of the rack(s) on a plain light background passes (it is cut out automatically). Add "rf" (one of wood, clear,
    pearl, tortoise, acrylic, black, white, pink, blue, green, purple, red, orange, yellow, neutral, gold, silver), "pq" (racks in the
    set, usually 4), "len" (inches if stated, else 18). When the photo shows several racks, or racks next to a box or bag, add
    "crop": [x0, y0, x1, y1] (fractions of that full-size photo) around ONE whole rack with a little plain background round it: the card
    shows one horizontal rack. Pull white or clear racks on a white background ("white/clear rack on white: no clean cut-out").
- pull: {"ok": false, "why": "<short reason she will read>"} for: no photo of the actual product (coming-soon graphic, logo, text),
  packaging or box only, a watermark across the product, a personalised / custom / sample piece, an ad graphic, a lifestyle or close-up
  shot where you cannot see the whole product or its colours (and no other photo does), a card-game or desk mat, a mini or travel
  product, pushers or accessories sold without racks, tiles too small to see, rummy tiles are FINE (keep them).
  TILE SETS (her bar, CLAUDE.md FYM rule 6: "tiles must show tiles"; the photo bar is LOW): a tile set PASSES when any photo shows its
  tiles' faces and colours clearly, even a lifestyle shot with people, a dog or a table. A laid-out whole set is NOT required. Pick
  the photo where the tiles are biggest and sharpest. Pull only when no photo shows the tiles themselves (Dec 17: Anders Ruff Puppy
  Love was wrongly pulled for "only lifestyle shots" although 3 of its photos show the pink tiles clearly).
  If the tiles sit small in a wide photo (a row of tiles on white, a set in a big room), add "crop": [x0, y0, x1, y1] to a roughly
  SQUARE box INSIDE the tiles (no white margin at all: gate [66] fails at ~20% white at the circle edge), so they fill the round card. Never pull a tile set because its photo is wide: crop it (Dec 18: My Fair
  Cafe Series was pulled for "doesn't fill the card circle" while photo f is the whole set on white).
  MATS (Dec 23-24 QA holds, so a run cannot miss them): a mat 24 inches or smaller, in any form (20″, 20", 20-inch, 24 in), is a
  mini: pull it. A mat whose only photos are angled table / lifestyle shots (no flat top-down view of the whole mat) is pulled
  ("lifestyle shot only; no flat top-down photo"); pass with "cls" "C" only when the mat is flat and whole but small in the frame.
  "Slightly angled" is angled: a mat filling the frame at any visible angle on a styled table is a pull, not C (Dec 26 QA hold:
  two Splash of Color golf mats passed as "C, slight angle"; that store shoots every mat this way, and QA 1.25.42 pulled four).
  A top-down mat inside an ad graphic with text around it is not a flat photo either.
  SAME ARTWORK: two listings of one design (two sizes, two thicknesses, square vs round, two names) pass ONCE: the earlier listing
  passes, the other is pulled with "same artwork as <name>". A different COLOURWAY of a design is NOT the same artwork: both pass.
  A tile set whose only real photo is a single tile, or a "coming soon" graphic, is pulled.
  When in doubt, pull it. Do not judge style or taste: only whether the photo shows the product clearly.
Rules: valid JSON, ids exactly as in NN.json, no other files touched. Reply with one line per sheet: "sNN: P pass, Q pulled".
