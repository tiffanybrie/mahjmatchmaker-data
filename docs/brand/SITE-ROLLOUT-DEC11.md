# Rainbow World site rollout, Dec 11 2026 (LIVE)
Tiffany, Dec 11 1:51am: "Get all the pink and navy out. I just want it to be Rainbow World... go ahead and make changes to the site based on the things you know I've signed on for, and then we keep tweaking."
Signed-on points: docs/brand/BRAND-SUITE-FEEDBACK.md (10, 17, 18, 24, 29, 30, 31, 33, 36, 41, 42, 44, 45, 48).

Live since Dec 11 2026 ~2:10am ET. ONE reversible layer: a single block in Squarespace Settings > Developer tools > Code Injection > HEADER, between `<!-- RAINBOW-DEC11 START ... -->` and `<!-- RAINBOW-DEC11 END -->` (one `<style id="rainbow-dec11">` and one small `<script id="rainbow-dec11-js">`). Nothing else was edited: no Custom CSS, no page code blocks, no page content, no dates, no code page or album page content.

## Source files (repo, branch partner-catalogs-sqsp)
- site/livepatch/rainbow-dec11/rainbow-layer.css: the CSS
- site/livepatch/rainbow-dec11/rainbow-layer.js: the script (wraps "Your"; one wording swap)
- site/livepatch/rainbow-dec11/rainbow-block.html: exactly what was pasted (CSS + JS + markers)
- site/livepatch/rainbow-dec11/code-injection-header-AFTER.html: the full HEADER as saved (sha256 acd2696a...)
- site/livepatch/rainbow-dec11/rollback/: the HEADER and FOOTER as they were before (byte-exact, sha256 checked against the Squarespace editor)
- assets/brand/rainbow-dec11/tile-wheel-a-360.png: header icon (tile colour wheel, variant A, solid tile backs, bigger flame heart, red at top, ROYGBIV + pink clockwise), served from jsDelivr @b54325be

## What changed (where)
1. Navy + pink only in the wordmark and the pink heart: Squarespace theme colours swapped by CSS variables. All theme text that was flame pink (#f56b8b: headings, body text, nav links, "How It Works", album/code page h1s, newsletter headings) is now navy ink #1f3a6b; links #054689. Pink "bright" sections (homepage "Save on Mahjong Tiles..." + "Looking for the perfect mat..."; the same block at the bottom of album and albums pages) and the navy footer/body are now warm off-white #fdf8f3. The navy grounds behind code-guide pages and /links are off-white too; the code-guide white card gets a hairline edge so it holds against the ground.
2. Buttons = Round 2 PAIR pill (small radius on the left = mat, round end = tiles), navy #054689, a 5px strip of 12 solid brand blocks along the bottom inside the button (hard stops, no gaps, not a gradient; red, coral, tangerine, sunshine, chartreuse, green, teal, sky, blue, violet, orchid, flame pink). Applied to: header "Find Your Mat-ch" button (desktop + mobile menu), hero "Start matching", "Meet our partner brands", "See all tile match albums", "Read the blog", "All mahjong discount codes", every Squarespace button block (Join the Facebook Group, See All Tile Matches, View All Mahjong Coupon Codes), newsletter "Sign Me Up", code-guide "Visit <brand>" buttons, /links "Start matching" and "Copy code".
   NOT rainbow (rule: never rainbow next to a match): album page buttons beside match cards stay plain navy; "Match <set> in Find Your Mat-ch" album button is now a navy outline (was pink outline).
3. Dividers: a linear rainbow rule (brand order) where each formerly pink section starts and above the footer; the white wave strokes are hidden. Code-guide "note" boxes: the pink left rule is now a vertical brand-rainbow rule. (The site has no hr dividers.)
4. Header: tile colour wheel icon left of the wordmark, square, proportional (56px wide screens, ~50px at 1280, 38px phone). To fit, header side padding is 2.5vw on desktop and nav gaps are 9px (all nav items fit at 1280; before, "About" already overflowed by ~19px).
5. "Your" in #d6608c in live Find Your Mat-ch text: homepage hero h1 (now navy with pink "Your"), /find-your-match side title, /links FYM card, and "Find Your Mat-ch" links on code-guide pages. App screenshots and the app itself untouched.
6. Neutral grounds: beige #fdf0e6 / #fbf5ef / #fbf3ea grounds (How It Works, code banner, /links, /find-your-match surround, code-guide perk box) -> warm off-white #fdf8f3. Code banner on the homepage: pink dashed border -> neutral hairline. Discount-codes page: blush "jump to a brand" box -> white, pink dashed "Copy code" borders -> navy line.
7. Wording: hero "or browse my Match Albums" -> "or browse our match albums" (and its pink underline -> navy).
Also: pink pills/labels (NEW pills on album covers, FEATURED NOW, blog kickers and "Read the post", album brand labels, album page kicker/number/code labels, FYM page kicker) -> navy or muted ink. "Free matching tool" pill -> white pill with the pie colour-wheel dot (Round 2 label she kept).

## Deliberately left (NOT YET, per the brief)
- Homepage hero layout and its pink background circles (pending the 3-phone hero design).
- The logo itself, including the pink ribbon/banner tagline (ribbon -> tiles still being explored); lockups/tagline.
- Holiday banner (red/white candy stripe, red button) and colour data: Shop by Color swatches, colour chips on albums and /links (their pinks are tile colours, not brand pink).
- Album covers, album/code page content and dates; Find Your Mat-ch app internals (its own pink UI, tour, chips).
- Inline pink "MAHJMATCH" next to Tigre de Tartan on /mahjong-discount-codes (inline style in content).
- Pre-existing bug, not touched (code page = Main only): on code-guide pages the h4 subheads ("My favorite current Oh My Mahjong tiles", etc.) render WHITE on the white card (invisible) with or without this layer. One-line fix if Main wants it: `.mmbg h4{color:var(--ink)}`.

## UNDO
Fast: Squarespace > Settings > Developer tools > Code Injection > HEADER: delete everything from the line `<!-- RAINBOW-DEC11 START` through `<!-- RAINBOW-DEC11 END -->`, Save. That restores every page (the header icon, buttons, colours, "Your" and wording all live in that block).
Exact: paste site/livepatch/rainbow-dec11/rollback/code-injection-header-BEFORE.html as the whole HEADER and Save (sha256 7a75893b...). FOOTER was not changed (copy kept anyway).
Partial: edit only the rule you want gone inside the block (sections are numbered 1-6 in comments).

## Verification
Pre-flight: the exact block was injected into the live HTML (Playwright route) and rendered at 390 and 1280 before saving. After saving: live site rendered at 390 x 844 and 1280 x 900 (full page) for /, /find-your-match, /mahjong-discount-codes, /oh-my-mahjong-discount-code, /mahjong-tile-matches, /juniper-mahjong-tile-matches, /links; each looked at. A contrast scan (text vs. its ground, below 3:1) on all 7 pages x 2 widths found nothing new (only the pre-existing white h4s above and the white-on-yellow/ivory colour chips on /links, which are colour data).
Before/after pairs (top crops, JPEG): site/livepatch/rainbow-dec11/shots/{before,after}-{home-1280,home-390,home-1280-bottom,codepage-1280,links-390,albums-1280,album-1280,fym-1280,codes-1280}.jpg

## Next tweaks to expect (hers)
Hero (3-phone, abstract mat shape), logo ribbon -> tiles, mobile header: the wordmark is ~200px wide next to the icon (was 243px) because the phone header has no more room; if she wants it bigger, the icon shrinks to ~32px.

## Round 2, Dec 11 2026 ~3:00am (Tiffany's 2:48 / 2:50 / 2:53am notes), same block, same undo
Rollback copy of the HEADER before this round: site/livepatch/rainbow-dec11/rollback/code-injection-header-PRE-2848am-tweaks-2026-12-11-0300ET.html (paste as the whole HEADER and Save to undo just this round). Deleting the START..END block still undoes everything.
1. Hero circles: gone. All-white hero, no circle, box or panel (her 2:53am pick; the page's own pink radial-gradient rule is overridden). Hero layout otherwise untouched.
2. Nav: desktop text 15px at 1280 / ~15.8px at 1440 (clamp 15-16px; 13.5px between 1024 and 1199 so nothing overflows), items spread across the free width (space-between) with Squarespace's 0.8em item margins zeroed; header side padding 2vw left / 1.5vw right (was 2.5vw), nav lead-in 54px so "Find Your Mat-ch" clears the search icon. Icon and wordmark sizes unchanged. Mobile hamburger untouched.
3. Rainbow strip = SOLID backgrounds only (point 78). Buttons over a photo/image section are plain navy #1d4584, no strip. Found over photo: homepage "View All Mahjong Coupon Codes" (Charleston photo section), /blog "View Mahjong Discount Codes", /mahjong-tile-matches "View Mahjong Coupon Codes" (all three on the Mirage/Charleston photo band above the footer). Rule is generic (any `.sqs-block-button-element` / newsletter button in a section whose background is an image or video, except the hero), so a future photo section is covered automatically.
4. Navy: the darker ink looked too dark around Find Your Mat-ch. Sampled from her approved screenshot: "Find" and "Mat-ch" and the Start matching button are #1d4584 (her sub-line text is #253968). Brighter navy #1d4584 now = Find Your Mat-ch headline, every pill button, headings (Squarespace heading colour variables), links, pills, h4s. Body text stays ink #1f3a6b. #054689 retired. Note: her screenshot's italic "Your" is #b83f60 (deeper rose than our #d6608c); left as is until she says.
5. Code-page h4 subheads: `.mmbg h4{color:#1d4584}` (were white on the white card).
6. Ground: #fdf8f3 read cream; every use in the layer is now #faf9f7 (hero is pure white). No oat/tan/beige added (her 2:50am note).

## Round 3, Dec 11 2026 evening (Tiffany 6:56pm breakage report), same block, same undo
Files: site/livepatch/rainbow-dec11/round3.css, round3.js (hero), round3-community.css/.js (Community page), build_block.py. Rollback copy of the HEADER before this round: rollback/code-injection-header-PRE-round3-2026-12-11-1905ET.html (paste as whole HEADER and Save). Block now also in rainbow-block.html; full HEADER in code-injection-header-AFTER.html. Screenshots: shots/round3/{before,after}-*.png.
1. Mobile menu: round 1's navy folder-title rule leaked into the navy mobile menu. Every item inside .header-menu is now white. The wordmark image has a white ground; in the open menu it is a deliberate rounded white tile (176px) with air before the search icon.
2. Rainbow bar: was .header::after (z 9) painting over the mobile menu and desktop dropdowns. Now a ::after of .header-announcement-bar-wrapper (inside the header content's stacking context, z 0, under dropdowns); hidden while the mobile menu is open.
3. Hero: round3.js rewrites the existing hero code block's markup in place (.mmh also gets .rbh) into the three-phone layout (version A); images from jsDelivr hero-r3/. Page content, dates, SEO and other sections untouched. Old markup hidden until swapped (2.5s CSS fallback reveals it if the script fails).
4. Community page (/mahj-matchmaker-community): page-scoped (.mmab) restyle, Title Case headings, pink italic accent word, rainbow only as small rules, Pair-pill buttons, four real match cards replace the plain Charleston table photo. Text and links unchanged. Rollback of the page's one code block = live HTML is unchanged underneath; deleting the block restores it.
