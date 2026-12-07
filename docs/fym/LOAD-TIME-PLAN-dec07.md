# Find Your Mat-ch load time: what was measured, and the fix (Main, Dec 7 2026, her ask 6:08am)

## Measured on the live page (/find-your-match, app 1.25.15, signed out, 390px)
- The page asks for about 49 MB (compressed) before and just after the app starts: index.html 7.2 MB (15.7 MB unpacked, 6.6 MB of it photos typed into the page), thumbs.js 11.6 MB, 30 more thumbs*.js patch files (about 6 MB), 15 photo bundles b*.js loaded up front (about 11 MB), 9 more loaded right after (about 13 MB).
- 46 of those files are plain `<script src>` tags in a row: the app cannot draw until every one has arrived. On a fast line that is about 5 seconds; at 10 Mbps about 30 seconds; at 3 Mbps about 90 seconds. That is the "90-second wait".
- Every photo is shipped as text inside JavaScript (window.IMG[key] = "data:image/..."), so a visitor downloads every tile set, mat and rack photo before seeing one card.
- Each release adds another thumbs<version>.js file, so it gets slower with every ship.

## The fix, in two steps
STEP 1 (loader only, no data change, ship first): the app starts on its own code + only the photos the first screen shows.
- Build a small key -> bundle index at build time (which file holds which photo key).
- Take the 46 blocking script tags out. Start the app (renderAll) straight away. window.IMG becomes a lookup that, for a key it does not have yet, shows a soft placeholder, fetches that key's bundle, and re-draws the cards that were waiting (the hook already exists: the __LAZY loader's done()).
- After first paint, fetch the bundles the open deck needs first; the rest one at a time when the phone is idle, and not at all on "save data" connections.
- Move the 6.6 MB of inline photos out of index.html into a bundle the same way.
- Fold the 31 thumbs patch files into split thumbs bundles (by brand or by 300 KB chunk) so the first screen pulls one small file.
- Target: usable in under 3 seconds on 10 Mbps (index under 1 MB + one thumbs chunk).
STEP 2 (later, bigger): one file per photo with normal lazy <img>, on a host under jsDelivr's limit. Needs a new small assets repo or other host; decide after step 1.

## Rules that apply (CLAUDE.md FYM hard rules)
Gate (builder/fym_gate.py), an independent QA agent at 390 and 1440 (both doors, colour filter, zoom, card + share: the share card draws photos on a canvas, so test it with late-loaded photos), all three places (artifact, website copy, Mat Gallery), and a new gate check: FAIL if the website copy has more than 3 blocking script tags or the first-screen download is over 2 MB.
jsDelivr: every new file must be fetched until it answers 200 before the page block is pasted (403 "package size" on first fetch is common; see system-failures-2026-12-06.md).

## Who does it
Design is decided here. The build is step-by-step engineering in the build workspace (git sparse-checkout add site-app builder): a fresh session is the right place (this chat's context is very long). Sonnet can do it with this spec; Main (Fable) reviews the QA report before it ships.
