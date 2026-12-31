# What makes her approved reels work (Social chat, Dec 30 2026)
Watched at 2 frames a second plus cut detection: pinned launch reel (fym-pinned-reel-v3B-endcard.mp4, 58.9s) and Christmas Find Your Mat-ch reel (holiday-intro-reel-v5.mp4, 46.0s).

| What | Pinned launch | Christmas | So the next reel |
|---|---|---|---|
| Opening | one line on a clean ground, then covers from 2.4s | logo changes into its holiday colours, then the mat wall at about 3s | something moving in the first 3 seconds, one idea on screen |
| Pace | covers change about every 0.13s from 2.4 to 7.5s, then slows for the app | walls every 3 to 4s, slows for the app | fast on depth, slow on the app |
| Depth | covers build into a full-screen rainbow wall | full-screen walls of mats, tiles, logos with a counter | pictures fill the frame; the picture proves the claim |
| App | ONE set (Sunday) followed from search to shop list | ONE set (Dear Santa) followed from tap to match card | one story, each step causes the next; never separate screens with a label |
| Step text | 2 to 5 words saying what the viewer does ("Swipe the mats") | same, white plate above the phone | an action, never a feature name ("swap racks") |
| Phone | large, centred, straight-in zooms | same | same |
| End card | about 6s, logo, Find Your Mat-ch, code, 6 moving logo rows | about 6s, same build | reuse it, held about 6s, in the new branding |

Why the rejected version failed: app clips lifted from another reel with no story, a typed wordmark, facts on empty cards, new branding only in the corners.

# FIRST YEAR IN MATCHES v2: storyboard (opening frame sent to her; reel NOT built until she says yes to the frame)
1. Album covers swing in as a rainbow arch, "Our first year in matches." (= the cover)
2. The arch closes into a full wall of covers in rainbow order.
3. Find Your Mat-ch lockup FROM THE FILE (assets/brand/fym-lockup), then a white phone comes in.
4. Phone stays still while whole tables change on it: real Table view picks recorded from the live app (scripts/social/firstyear_v2/shots.py). No wheel or rainbow beside a match (brand suite section 5).
5. One set followed through: tap your tiles, swipe mats, heart one, racks on the table.
6. My collection: add what you own, see it on your table.
7. The match card from step 5, then the shop list with the code.
8. End card: approved layout and motion, new branding.
Live app read Dec 30 (first picks in Table view): Goldie, Vivara, Esme, Astor and Liberty are marked retired, so do not use Sunset, Taylor, Palm Royale, Glitterville, Emerald, Lola or Nantucket first picks. Usable: Amara, Solara, Limoncello, Jade, Oasis, Juniper, Osler, Preppy Soiree, Gemma, Sadie Jane, Lagoon, Jasmine (recheck stock on build day).
Builder notes: make.py and still.py use paths under /home/claude/w; the site must be reachable for shots.py.
