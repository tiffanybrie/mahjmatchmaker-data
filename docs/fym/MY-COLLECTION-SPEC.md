# Find Your Mat-ch: My collection (design, Main, Dec 19 2026 5:40pm ET)
Her brief (Dec 19 5:19-5:33pm): users add their own items; anything already in our catalog is added with one tap, no upload; pick from own tiles/mats/racks AND shop other items; an isolation mode with only their items; "Show my collection" must be toggle-able; "I want to be more than that app. A go-to to visualize their own tablescapes but get our name out there as the place to visualize new items with their items." "Make it awesome. Think thru everything."

## 1. Three states for every item (never mixed up)
- Heart = I want it (exists today). Own = I have it (new). Neither.
- A hearted item gets a "Got it!" action that moves it from want to own.
- Owned items show a small "Mine" badge everywhere they appear and their main button reads "In my collection", not Shop.

## 2. One control, always visible: "My collection"
A chip in the app header, remembered per device and per account. Three positions:
- OFF: the app exactly as today (pure catalog). No Mine badges pinned, nothing changes for people who never use it.
- ON (default once they own 1 item): their items pinned first in every picker and deck, with the full catalog after them.
- ONLY MINE: nothing but what they own, in every deck, list, search and picker. No Shop buttons, prices or code lines on screen. This is the whole MahjMatch app in one switch.
Empty ONLY MINE state for a category ("No racks in your collection yet") offers "Add racks" and "Borrow from the catalog for this table".

## 3. Adding what they own (search first, upload last)
1. "Add to my collection" opens SEARCH over the whole catalog by brand or name, including retired and sold-out items (people own retired sets; we already hold the photos). One tap = owned.
2. First-run helper: "What's on your table?" pick brand, see that brand's sets as a grid, tap all the ones you own. Under a minute for a collector.
3. "I own this" also sits on every deck card, search result, match card and My hearts row.
4. Only if search finds nothing: "Not in our catalog? Add your own" (section 4). While they type the name we keep suggesting catalog matches ("Is it this one?") so nobody uploads what we already have.
- Twins (neoprene / leatherette) stay ONE item. Colourways are separate items.

## 4. Their own uploads
- Take photo or choose from library. Guided frame per category: mat (square, corner handles to straighten a photo taken at an angle), racks (long strip), tiles (see below).
- TILES: ask for one photo of 4 to 8 tiles face up in a row plus one tile back. Detect the tile rectangles; fall back to drag-a-box. Faces feed the same templates catalog tiles use.
- Colours: read with the catalog's own palette code, then show the swatches with "Look right?" and tap-to-fix (phone photos shift under warm light). No colour-family form.
- Fields: name (required), category, brand (optional, free text). Nothing else.
- An uploaded item behaves like a catalog item in table view, aerial view, match card and matching.
- Private: stored on the device, then in the account's private storage (per-user access only). Never shown to anyone else, never added to the public catalog, so there is nothing to moderate. Downscaled on the device before saving; cap on count and size.
- Any brand may be uploaded, including brands we do not carry (rule 15 governs what WE show and promote, not what a person owns). Uploaded items never get a Shop link.
- Demand signal: we count upload NAMES and BRANDS only (not photos). Many people uploading the same uncatalogued set = add it to the catalog.

## 5. What makes it more than a closet app
- "New for my tiles": with an owned tile set locked in, a deck of mats released recently that match it. This is the pitch: see new items with your items.
- "Shop my collection": pick owned tiles, see which mats and racks THEY ALREADY OWN go best, ranked by our match score.
- "Complete the table": a saved table that is 2 of 3 owned shows the missing piece with Shop + MAHJMATCH.
- Saved tables (tablescapes): name it ("Christmas", "Tuesday group"), reuse, share. Built on today's saved match cards. Cards made only from owned pieces carry a "From my collection" mark; mixed cards mark the piece they do not own.
- Opt-in only: "Tell me when a new mat matches my tiles" (email to the account address). Off by default, one tap to stop.

## 6. For the business (aggregate, anonymous)
- Counts of owned sets by brand ("N collectors have Juniper"): partner pitches, album priority, which new mats to rush in.
- Events: own added, upload added, mode switched, shop tap from "New for my tiles" / "Complete the table".

## 7. Store build (slice 3) requirements found while thinking it through
- Apple requires in-app account deletion and a privacy policy that covers photos; build "Delete my account and photos" in slice 2 so it is ready.
- Camera + photo-library permission strings; App Privacy answers (email, photos, usage data).
- App opens on My collection when the person has one; otherwise on the two doors.
- Listing name: "Find Your Mat-ch by Mahj Matchmaker". Do NOT use "MahjMatch" as a product or feature name anywhere in the app or listing: an App Store app by Celebrate Everything, LLC already uses "MahjMatch(TM)". Our code MAHJMATCH stays what it is, shown as a discount code only. (Main flagged this to Tiffany; not legal advice.)

## 8. Edge cases
- Signed out: collection lives on the device; a gentle "Save my collection" prompt after 3 items. Signing in merges device + account (union, never overwrite).
- Catalog item later retired or renamed: stays in their collection.
- Uploaded item we later add to the catalog: offer "Switch to our photo?" (keeps theirs if they say no).
- Slow connection: collection photos cached on the device; after today's split only the brand files for owned items are needed at start.
- Remove from collection: one tap, with undo.
- Hidden/locked brands: owning via catalog tap is only possible for items in our data; everything else is an upload.

## 9. Order
Slice 1 = sections 1, 2, 3 (catalog items), 5 "New for my tiles" + "Shop my collection". Slice 2 = section 4 + "Complete the table" + saved table names + delete-my-data. Slice 3 = store build. Opt-in email and aggregate reports follow slice 2.
