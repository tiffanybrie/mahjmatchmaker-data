# Brief for the next session: Meet the Mat Maker + the Christmas reels (Tiffany, Wed Dec 30 2026, 1:34-1:43pm ET)
She stopped Main mid-work to continue on a stronger model. NOTHING below is built yet. Read this, then docs/brand/BRAND-SUITE.md, docs/social/LAYOUT-RULES.md (last section), docs/social/REEL-ARSENAL.md, docs/FYM-REEL-RULES.md.

## A. Meet the Mat Maker (Britt Mills first). Canvas: https://claude.ai/artifact/CCQ96Cz7YBiwJEBvCuJbhA (slug 5aabf789-6733-4c12-b61e-cbb8a72db4e9), builder scripts/social/matmaker/build.py
Round 2 cover (fretwork border in rainbow, main logo, mixed type, white ground) was sent 1:39pm; she has not answered A vs B. Her notes on the REST, in her words:
1. "She paints it first. Sounds dumb." Slide 2 = MEET BRITT MILLS with a PICTURE OF HER from her website (brittmillsdesign.com/pages/about; downloading a file needs her OK, she asked for it here). Line: "she's an incredibly talented artist who uses her hand-painted creations and transforms them into beautiful mahjong works of art."
2. "Hard to pick just one" must show DEPTH: "to only show 4, you make this mistake all the time ... show how many there are." All of Britt's mats moving in columns, "up escalator, down escalator". She will write that card's words; start from "there's so many beautiful Britt Mills mats". (82 mat listings on her site Dec 30; our photos: assets/albums/**/britt-mills-*.jpg, 57 files.)
3. Match cards: "where are you pulling this from?" (Novella/Brownstone Bloom was a reach.) Go into the LIVE match albums, look at the top 5-6 of every album, and use the ones where Britt Mills is a top match for a TOP tile set ("many tile sets where she's got 2 mats in the top 3"). Show several of OUR match cards. "This is not a Britt Mills advertisement": it says we love her, here is why, here are our favourite matches.
4. Say ALL her mats are in Find Your Mat-ch, and SHOW what Find Your Mat-ch is (she will reshare; her followers do not know it).
5. Mats shown must be in stock (read Dec 30 1:37pm on her product pages: Isla, Rosalie, Savannah, Novella, Eden leatherette; Reba neoprene). The store answers 429 to scripted reads; WebFetch on a product page works.
6. "This could be a really good long-term piece, but you've got to get this right."

## B. The 11 Christmas reels on HQ Social (files: /home/claude/outbox/xmas if the workspace is the same; HQ posts 2026-12-*-12days-* and 2026-12-30-christmas-*)
Her verdict: only the reels in the DEAR SANTA format are good. "The whole idea was the Dear Santa reel was the base": same template, mixed up, changing HOW the match cards show. The short ones dropped the Find Your Mat-ch section and are "very short"; back-to-back reels use the same format in pairs; scrolling card walls glitch; the partner-logo end card glitches on almost all; two have a misaligned frame. "I am not your babysitter ... you have to be an expert." She will not post until these are right.
Measured by Main (30 fps, frame differences):
| Reel | Length | Format | Stutter points |
|---|---|---|---|
| dear-santa | 31.8s | app first, then album (the base) | 1 (25.6s) + 1 flash frame at 15.1s |
| holly-jolly-red | 33.0s | same as Dear Santa | 1 + 1 flash frame at 16.3s |
| december-1994, holly-jolly-pink, nutcracker-ballet, rackin-rudolph | 31.8s | album flip first, then app | 1 each (25.6s) |
| tinselle-emerald, tinselle-ruby | 24.5s | flip + an old shrunken app clip | 5 and 6 |
| nivalee-blue, cmc-apres-ski | 21.3s, 22.8s | card wall + old clip | 7 and 8 |
| holly-jolly-green | 18.9s | flip (4 cards) + old clip | 2 |
Causes found in the code:
- END CARD STREAKS (her screenshot 2): album_template_reel.py / album_flip_reel.py `fit_end()` shrinks the card to 0.876 and fills the margin with each row's median colour taken from x 5-40, where logo chips are passing, so every logo row smears into coloured bars at both edges. Fix: build the end card at final size (scripts/social/endcard/fym_brands.py + animate.py make it from HTML), never shrink-and-fill.
- MISALIGNED FRAME (her screenshot 1, Nivalee "Or be the matchmaker"): album_flip_reel.py `fym_section()` cuts frames out of the OLD reel, shrinks them to 1590/1920 and pads; the candy-stripe frame is cut off at the bottom and a mid-slide frame shows two phone screens side by side.
- SHORT: Days 7-12 (spec.json in assets/social/12-days/dayNN/v4) never got a real Find Your Mat-ch recording.
- The flash at 15.1s/16.3s and the 25.6s stutter are in the Dear Santa-format bodies themselves (assets/social/hq-blobs/2026-11-19-dear-santa-reel).
What "done" needs: all 11 on the Dear Santa structure (cover, app demo of that set: search the brand, tap the tiles, Up close, Table, "The album's matches, built in"; "Need inspiration? Browse the album."; that set's LIVE album cards; counts; end card), full length, the card section varied reel to reel and no two neighbours alike in posting order, end card rebuilt clean. Live card counts read from /holiday-mahjong-matches 1:42pm: Dear Santa 29, Rudolph 35, HJ Red 23, HJ Green 4, HJ Pink 23, Emerald 24, Ruby 26, Nivalee 8, Nutcracker 24, Dec 1994 31, Apres Ski 9.
A CHECK MUST GATE EVERY REEL before it reaches her: flash frames, stutter in moving sections, edge streaks on the end card, frame borders complete, nothing in the link bar, and a contact sheet LOOKED AT. None exists today (scripts/checks has no reel check).
App for recordings: the live build 1.25.55 is at /tmp/vswork/gate-new (serve it and route CDN requests to local files the way scripts/fym/auto/qa.py `local()` does; a plain http.server fails on d/setf.json). mahjmatchmaker.com answers 429 to scripted visits from the cloud.

## C. Oasis carousel (posted 11:48am): do NOT fix now, she said "we're moving forward"
Main went off-template: a made-up second card that repeats the profile words as a title, and only 2 racks ("looks too sparse", repeated feedback: add a third). Oasis is NOT the model for Oh My Mahjong albums. A regular OMM set follows Beaumont's dating-profile format exactly; Year of the Goat was a one-time exception.

## D. Also open from this hour
- Mahj a la Mode (Kim, Instagram DM Dec 28): approved her as an affiliate, 10% off + 10% to her, PayPal; needs the code she wants. Reply needs her yes (asked 1:30pm, no answer). Then full brand onboarding.
- New HQ mockup (same canvas, page "New HQ"): no reaction yet. Live HQ untouched.
