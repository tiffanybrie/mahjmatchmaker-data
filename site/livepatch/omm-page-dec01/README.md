# OMM code page: worth-it section + H1 + FAQ, to ride the Dec 1 month-roll save (one save, one indexing request)
Source: Tiffany's Gemini doc (gemini-plan-and-her-copy.md), Main review in docs/google/00p (Nov 29 10:15pm + 10:20pm).
Her answers:
- Nov 29 10:19pm: zippered tile bags sentence ends "I especially love the cognac, olive, mint, coral & lavender colorways."
- Nov 29 10:19pm: "Add this as the last sentence to the 'Older Long Tile Bag' paragraph" (what "this" is: asked her).
Open: Dec 1 bundle yes/no; mat-bag paragraph ending ("these are my favorites a..."); Mahjong Co. status; exclusions list must come from OMM's own terms (unverified); swap Google redirect links for real ones; MAHJMATCH to coupon sites?
- Nov 29 10:22pm (read from her Google Doc 11yMLnv4sSjKL04Nh_42O7xFJ6R92TcDqd10K4pUwTdg, saved as her-doc-2026-11-29-2222.txt): Older Long Tile Bags ends "They're a great item to pick up during an Oh My Mahjong sale as well."; mat bag paragraph ends "...as is the Bam Bird Boutique classic tote, but these are some of my favorite storage pieces." Copy is complete.
## BUILT Nov 29 ~10:55pm (Tiffany 10:42pm: build it now, not tomorrow)
- worth-it-section.html (her copy, light cleanup only, a "My verdict" line per product), apply.py (H1 -> "Oh My Mahjong Discount Code + Honest Review: MAHJMATCH for 10% Off"; section inserted above "Where Oh My Mahjong shows up"; FAQ + FAQPage schema gain "Is Oh My Mahjong worth the money?"; travel answer names Debutante). No dates touched.
- preview-block-from-live-2026-11-29.html = apply.py run on the live block; 390px screenshots omm-ph-*.png look right.
- DEC 1 PASTE: in the editor read the current block (cmTile.view.state.doc), run the month roll's date changes AND apply.py on it, dispatch ONCE, save ONCE, curl-verify (5 date spots agree, H1, #worth-it, FAQ schema valid), then ONE indexing request.
- Left out on purpose: OMM exclusions list (unverified), "Affordable Mahjong Sets" article link (not written yet), Mahjong Madness link (no URL).
## PASTED LIVE Sun Nov 29 ~10:55pm ET (Tiffany 10:47pm: edit now, no indexing request)
Done in the editor by JS on the editor's own text (section fetched from raw.githubusercontent @68387766; jsDelivr refused with 403 'package size' and the first attempt was reverted before any save). Verified by curl: new H1, #worth-it, FAQ Q, both JSON-LD blocks parse, dates still Nov 17 everywhere. NO indexing request. Dec 1: month roll only (dates) + ONE request.
LESSON: a jsDelivr 403 'Package size exceeded' body is returned as text: always check status + a marker string before dispatching into the editor.
