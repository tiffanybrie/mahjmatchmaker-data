# Find Your Mat-ch: test-user audit and App Store launch pitch (Dec 19 2026)

Tested by Main on the live app, version 1.25.31, as a first-time visitor. Sizes: iPhone (390 wide), Android (360), tablet (820), laptop (1366). Both doors. Screens saved; the picture sheet sent with this shows the main ones.

## Part 1. What is wrong today (ranked)

**1. You still cannot see which racks are pre-selected.** On the Mats step, in Table, Up close and Aerial, no rack is named anywhere. Only the Racks step names it, and there it says "Your racks: Pink": no brand. Your earlier note is NOT fixed.
Fix: one line under the mat name in every view: "Racks shown: Oh My Mahjong Pink Quartz · Change".

**2. The three views are three different apps.** Table has the Tiles / Mat / Racks swap row, the "Shop + make my match card" button, tile-photo options and zoom. Up close and Aerial have none of them, and their View switch is smaller. A person who lands in Up close has no visible way to the card.
Fix: the same control stack in all three views, same size, same order. A control a view cannot do is greyed with a reason, not missing.

**3. One action, several names.**
- Card button: "Shop + make my match card" and "Make it official". On the Racks step both show, one above the other.
- Racks: "Change the racks" (pencil), "Racks" (swap tile), "Change your racks" (button), and the tour says "Add racks" and "Choose your racks".
- Views: "Table · Up close · Aerial" while swiping; "Table view · Aerial · Close up · Phone view" on the card screen; the hint says "Up close, Table and Aerial".
- The card screen says "It's a match!". Your rule is "It's a mat-ch!".
Fix: one name per thing, everywhere, written into the build rules.

**4. The two doors speak different color languages.**
- Start with tiles: Holiday, Pink, Red, Blue, Green, Purple, Yellow & Orange, Brown, Ivory, Natural Patterns, All A–Z.
- Start with a mat: Most matched, + Add a color, Holiday, Pink, Red, Orange & coral, Yellow & gold, Green, Blue & teal, Purple, Neutral, Brown & black. No All A–Z.
Fix: same chip names where the color is the same; both doors get All A–Z and Most matched; filters in the same order (price and "+ Add what you own" swap places between doors today).

**5. First screen wastes the first impression.** The title block takes almost half the screen. The tour prompt sits on top of the color-chip heading and repeats the "Take the 30-second tour" link right above it. The three round icons top right have no words.
Fix: smaller title, tour prompt as one line, labels under the icons ("Hearts", "My collection", "Sign in").

**6. "Tiffany's picks: off" appears twice on one screen.** Keep one.

**7. Tour wording.** "Swipe the tiles" tells you to tap. "Suitors" is used with no explanation. Table view is described as "seen from above", which is what Aerial sounds like. No tour stop for My collection, hearts, In stock only, or the discount code.
Fix: rewrite the 22 steps in plain words (draft follows the build fix); add 3 stops; say what each view is in five words.

**8. Tablet and laptop get a phone.** The app stays a 505 to 545 px column. On a 1366 x 800 laptop the main button is below the fold.
Fix: two columns from 900 px: table on the left, controls on the right.

**9. Small ones.** Enlarge button sits in a different place on each door. Card step jumps from 2 to 4 with racks nobody confirmed (ties to item 1). The swipe hint covers the middle of the mat.

**Not tested yet (next pass):** real finger swipes on a real iPhone and Android, sign-in, mats with no Table view, landscape, slow connection, large text and screen-reader use, My collection part 2 (not live yet).

### Second pass (later the same night, live 1.25.32)
**10. A phone turned sideways is unusable.** At 844 x 390 only the top slice of the table shows, the site's footer icons sit over the app, and no control can be reached.
Fix: either a proper sideways layout (table left, controls right, the same two columns as item 8) or a clear "turn your phone upright" card. For the store build, lock iPhone to upright and support sideways on iPad only.

**11. The swap sheet is a third filter style.** Tap Tiles / Mat / Racks in Table view and the sheet that opens filters with unlabeled color dots and on/off switches ("In stock only", "Tiffany's picks"), while the main screen uses named chips and a button that reads "Tiffany's picks: off".
Fix: one filter component used in both places: named color chips (or dots with names on first use) and the same control for In stock and Tiffany's picks.

**What works well and should not change:** the sign-in sheet (one field, "No password needed", plain privacy line); the My collection control turning on by itself when you mark your first piece; Only mine hiding prices and code lines.

**Checked, nothing to fix:** 129 visible mats have no Table photo; they stay pickable in Up close and Aerial.

**Still not tested:** real finger swipes on real phones, slow connection, large text and screen readers, "Got it!" with Undo, owned-first order in the mat and rack decks.

## Part 2. The pitch

**What it is, in one line:** "See your mahjong table before you buy it." Pick your tiles, try any mat and racks on them, save the look, shop it with a code.

**Why we win.** Other mahjong apps are games. The one collection app (MahjMatch) makes you photograph everything. We already hold the catalog: 460+ tile sets, 2,500+ mats, 390 racks, 45+ brands, live stock, and a code that saves money. Nobody else can copy that quickly.

**The three promises the app must keep**
1. My table: add what I own in seconds (search, no photos needed), see it together.
2. What's next: show me what's new that goes with what I own.
3. Buy smart: in stock, price, code applied.

### Launch plan
- **Phase 0, this week: fix Part 1.** No store listing until the app is consistent. Reviewers and first users see the same screens.
- **Phase 1: My collection finished** (part 2, uploads, delete-my-data). This is also what gets us past Apple's "not just a website" rule.
- **Phase 2: store build + listing + lead page**, submitted together. iPhone first, Android right behind (needs 12 testers for 14 days: we recruit them from the Facebook group, which doubles as a beta).
- **Phase 3: launch week.** Facebook group first (they get it early), email list, link page, every code page and album page gets an "open in the app" line, partner brands get a ready-made share graphic.
- **Phase 4: keep it alive.** Every new tile set = an in-app "new for your tiles" moment and a store "what's new" line.

### Getting found in the App Store
Apple gives 30 characters for the name, 30 for the subtitle and a hidden 100-character keyword list. "Find Your Mat-ch by Mahj Matchmaker" is 35, so it does not fit as the name.
- **Name (30):** Find Your Mat-ch: Mahjong Mats
- **Subtitle (30):** Match tiles, mats & racks
- **Hidden keywords:** mahj, mah jongg, american, tile, set, rack, table, tablescape, collection, shop, decor, gift, visualizer
- **Developer name:** Mahj Matchmaker (it is searchable too)
- **Category:** Shopping first, Lifestyle second. NOT Games: we would be buried under hundreds of matching games, and "mahjong match" searches already belong to them.
- Honest expectation: we will not rank for plain "mahjong" at launch. We can own "mahjong mat", "mahjong tiles", "mahj", "mahjong racks", "mahjong table", and every brand name people type.
- **Google Play:** 30-character title, 80-character short line, 4,000-character description that Google reads for keywords. Same name; short line: "See your mahjong tiles on any mat. Add racks. Save your table. Shop the look."
- **Ratings decide rank.** Ask for a rating right after someone saves a match card, never before.

### Store pictures (the first three do the selling)
1. "See your tiles on any mat" (a table view, big).
2. "2,500+ mats. 45+ brands. One app."
3. "Add what you own. See what's missing."
4. "In stock today, with a code."
5. "Save and share your match card."
Plus a 20-second video: pick tiles, swipe three mats, add racks, card.

### Icon
Correction to my first draft: we already have an icon. The flame-heart on navy (option B from Nov 11) has been the home-screen icon on /find-your-match since Nov 12, and it matches the mark in the app header. Pictures: icon-options-existing.jpg.
- Keep it as the app icon. It is the brand, people who saved the web app already have it, and navy stands out in a list of bright game icons.
- One thing to test before the store: a flame with a heart can read as a dating app at thumbnail size. That suits the "Find Your Mat-ch" joke, but a stranger searching "mahjong" needs one mahjong cue. I will mock one variant with the flame-heart sitting on a tile, and you pick between the two from pictures.

### Lead page on our site (built for Google)
- Address: /find-your-match-app (the tool itself stays where it is).
- Search targets: "mahjong mat for my tiles", "what mat matches [tile set]", "mahjong table visualizer", "mahjong tile and mat matching app", "mahjong collection app".
- Order: one-line promise, 20-second video, three promises with real screens, "works on the web and on your phone", brands strip, questions and answers (with schema), store buttons.
- The website and the store listing are separate things to Google and Apple. They help each other: the page links to the store, the store links to the page, and Apple's web preview page for the app can rank in Google on its own.

### Marketing inside the store
- A "what's new" line with every release naming the new tile sets.
- Apple in-app events for big drops (a new Oh My Mahjong set, holiday mats).
- Separate store pages per audience later (one for "start with my tiles", one for gift shoppers).
- Small Apple Search Ads test on brand names once ratings exist. Costs money: your call, later.

### Risks
- Apple rejects thin web wrappers: answered by Phase 1.
- Name confusion with MahjMatch: we never use that word for the app.
- A weak first week of ratings: answered by launching to the Facebook group first.

## Needs from you
- Nothing tonight. When the fixes in Part 1 are built, you get before/after pictures.
- Later: pick between the current icon and the tile variant from pictures; say yes or no to the name "Find Your Mat-ch: Mahjong Mats".
