# Bam Bird Boutique: every tile set gets an album (plan, Dec 18 2026)

Tiffany, Dec 18 2:48am: Bam Bird asked for all of their tile sets to be made into albums. They are the second biggest affiliate, so they go to the front of the album line. February is "our pink run". Catalog read from Bam Bird's own store on Dec 18 (public product list); stock is as of that read.

## Where each tile set stands

| Tile set | Colour | In stock Dec 18 | Album |
|---|---|---|---|
| Classic Tortoise Shell | Tortoise | yes | LIVE |
| Deco | Lagoon | yes | LIVE |
| Deco | Mulberry | yes | LIVE |
| Deco | Indigo | yes | LIVE |
| Origami | Timber | yes | match cards built (83 files); page not live; goes back through the current album steps |
| Origami | Azure | yes | not started |
| Boots & Bubbles | Pink Swirl | yes | not started |
| Boots & Bubbles | Blue Swirl | yes | not started |
| Classic | Rose | yes | not started |
| Classic | Lavender | sold out | not started |
| Classic | Teal | sold out | not started |
| East Meets West | Emerald | yes | not started |
| East Meets West | Periwinkle | yes | not started |
| East Meets West Tortoise Shell | Tortoise | sold out | not started |
| MCM | Olive/Pink | yes | not started |
| MCM | Navy/Olive | sold out | not started |

16 colourways: 4 live, 1 built, 11 to make (4 of those sold out today). Travel sets are left out here, the same as in Find Your Mat-ch.

## Calendar (one album a week; in-stock sets first; a sold-out set waits for its restock)

| Week of | Album | Why then |
|---|---|---|
| Jan 4 | Origami Timber | Already built. Re-run through the album steps; it also feeds the men's article. |
| Jan 11 | Origami Azure | Same faces as Timber, so the profile and layout carry over. |
| Jan 18 | East Meets West Emerald | In stock. |
| Jan 25 | East Meets West Periwinkle | Same faces as Emerald. |
| Feb 1 | Boots & Bubbles Pink Swirl | Opens the pink run. |
| Feb 8 | Virora Petalée | Her pick for February. Album exists (40 card files); page not live; back through the current steps. |
| Feb 15 | Classic Rose | Pink, in stock. |
| Feb 22 | MCM Olive/Pink | Pink again, closes the run. |
| March | Boots & Bubbles Blue Swirl, then Classic Lavender, Classic Teal, MCM Navy/Olive, East Meets West Tortoise as each restocks | |

Every launch lands Tuesday to Thursday, when brands are at work, never on a holiday (the Deco albums went out on Thanksgiving and Bam Bird was not there to share). She invites the brand to collaborate on the post herself; Claude does not ask ahead.

## How we make albums faster

The two slow parts she named: rack matching for every mat at the end, and her own time.

1. **Racks follow the brand and the mat, so most cards need no rack decision.**
   - A Bam Bird album uses Bam Bird's own racks on the tile-edit cards (her Nov 26 rule for Deco: "4 Bam Bird racks on all three"). Applied to every Bam Bird set, that removes the brand-level rack question.
   - Mat racks already "follow the mat": 157 mats have her rack ruling saved (config/mat-rack-memory.json). A new album only brings her the mats that have no ruling yet, as one short list, instead of every card.
2. **Her review becomes one pass, and the album ships on it.** She ranks her top matches and X's the wrong ones in one sitting. Everything she did not touch keeps Claude's colour order and goes in below her picks. No second and third round before launch; later fixes go in as edits to a live album.
3. **Sister colourways share the work.** Origami Azure reuses Timber's profile, faces and layout; East Meets West Periwinkle reuses Emerald's; Blue Swirl reuses Pink Swirl's. Three of the eleven are half-built the day their sister ships.
4. **Social is built once per album from her ranked picks** (carousel, story, middle card, reel cover, caption) and shown on the same review card, so approval is one stop.
5. **Claude starts the next album the day one goes to her**, so her review time is never the idle time.

What this changes for her: about one 15-minute sitting per album (rank + X + any new-mat racks + social yes), instead of several rounds.

## Open
- Bam Bird's January tile release (seen in Brand Watch Dec 14): when it is named, it takes the nearest open week and the list shifts down.
- Needs from her: nothing to start. Origami Timber's review card is the first thing she will see.

## Origami Timber re-run: where it stands (Main, Dec 18 ~10:30am)
Read from config/album-records/origami-timber.json, assets/cards/origami-timber/manifest.json and the album ledger.
- DONE: match cards (her review rounds Nov 17, record "rounds"; she called it finished Dec 18 2:48am); tile photo; colour card + colour wheel; faces; cover (her pick: tile pile).
- CHECK BEFORE REUSE (rules made since Nov 17): rack rules (Bam Bird racks first where they match; her Nov 17 rack notes: not Bam Bird Olive, maybe Peace Love Dark Green wavy, "DON'T CHANGE until she finishes the album"), card logo box v4, sharpness gate, evergreen wording, flip-through page layout.
- NOT DONE: profile cards (step 2, Bam Bird template = config/profiles/deco-lagoon.json), her ranking confirmed (step 3), Find Your Mat-ch wiring (4-5), social drafts (6), album page, launch date (her).
- NEXT (needs no one): build config/profiles/origami-timber.json from the Deco Lagoon profile and render the profile cards; then the social drafts onto a review card for her.
- Dec 18 ~11am (Main): DRAFT profile written: config/profiles/origami-timber.json (her_order_check PASS; top 3 = her album order: Marigold, Origami Neoprene Midnight Gray, Duck Camp; racks Walnut + Lagoon Wood). Colour card rebuilt with those 3 mats (assets/colorcards/origami-timber/). NOT rendered as cards: the old carousel.py is stale (dated "coming 10.27" end slide, title overflow); the approved Bam Bird look is the Deco intro-framed set (scripts/social/tileprofile/intro_framed.py), which also needs swipe, best_features (from HER face picks, like Deco's best_features_her), layers and Find Your Mat-ch table screens. BLOCKED on her: face picks for "best features" (ask with the faces sheet when the Tortoise question is answered). Open questions in the profile file: Marigold is Mahjong Row (on hold since Nov 6) as #1; Duck Camp partner/code status.
