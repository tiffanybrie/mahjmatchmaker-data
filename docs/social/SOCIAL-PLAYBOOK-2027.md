# Social playbook 2027 (Social chat, Sat Jan 2 2027). Read before making anything. Short on purpose.
Goal (Tiffany Jan 2 2:06pm): social made quickly and easily, with little input from her, from templates and parts that mix and match so posts do not all look the same. Every post also has a search job: get MAHJMATCH named for "Oh My Mahjong discount code" first, then the other hard brands.

## 1. What our own research says a post must do (sources: docs/google/ig-code-position-2026-12-27.md, omm-instagram-caption-2026-12-28.md, docs/social/GROWTH-FINDINGS-2027-01-02.md, project docs 39, 84a, 91a, 93a)
1. Google titles a reel by its FIRST LINE. Every Instagram post Google cited for an Oh My Mahjong code was a REEL with the brand, the set and the code in the first 60 characters. Ours had the code at character 103 to 549.
2. A caption is read once. An edited caption took 3+ weeks to be re-read. So the first line is right on the day it posts.
3. The words "discount code" must be in the caption next to the brand name. "Use code" alone does not match the search.
4. Meta AI inside Instagram reads graphics. Every picture on the grid prints "<Brand> discount code: MAHJMATCH" large enough for a thumbnail (preflight check H).
5. Reels reach 5x what pictures do (125 against 25). Sends and reshares grow the account; a code alone is never sent. So: the brand's own mats first (reshares), every visible brand tagged, and one reason to send it.
6. Oh My Mahjong is the priority brand in every list, grid and logo row. Then the most searched: Miss Mahjong, My Fair, Bam Bird, Bespoke, Peace Love, Virora, Charleston, Anders Ruff.
7. The match card always carries the code (CLAUDE.md top). The caption says which brand has none.

## 2. The template system
| Kit | Use | Run | Her input |
|---|---|---|---|
| ALBUM REEL (standing) | every album launch and catch-up | `python3 new_reel.py <set>` (one row in newsets.json) | none |
| Card parts inside it | push, flip, rows, swipe, columns, deal, wall; album-first or app-first = 14 looks | `style`, `first` in newsets.json; never the same as the last 3 reels | none |
| Christmas album reel | holiday sets | scripts/social/christmas_v5/full.py | none |
| Dating-profile carousel + story | every launch | Main builds with the album | her profile words |
| All-codes post | pinned; refresh when a brand joins | `python3 all_codes_post.py` | none |
| Song-led story reel | ONLY when she asks for one and names the song (Sunday Blues) | one-off file, never copied | her notes |
Rules of the system: a new idea becomes a named PART in REEL-ARSENAL.md after she approves it once; it is never a new reel file. Nothing from a one-off is reused unasked. `reel_cards_unaltered.py` runs before every render; `reel_motion_check.py` and `social_preflight.py` after.

## 3. A new album's social, start to finish (about 10 minutes of machine time for the reel)
1. Album final and ordered by her -> newsets.json row (name, count, colour, app slug, her top 4 to 5 for the app, style not used in the last 3).
2. Reel cover 1080x1920 with "<Brand> discount code MAHJMATCH" -> cv/<set>-cover.jpg.
3. `new_reel.py <set>` -> reel, checks.
4. Caption by docs/social/CAPTION-FORMAT.md. 5. Preflight. 6. HQ Social card with reel, cover, caption, song idea.

## 4. Open decision for her (one)
First line of reel captions. Today: "<Set> Mahjong Tiles by <Brand> are officially all matched up!" then the code on line 2 (code lands near character 100). The evidence in 1.1 says put brand + "discount code MAHJMATCH" inside the first 60 characters, e.g. "🌼 Peace Love Mahjong discount code MAHJMATCH: Mod French Blue is all matched up!". Her Dec 7 worry was a spammy feed; the feed shows covers, not captions. Not changed until she says yes.

## 5. Waiting / known gaps
- Woodlands Mahjong: add to the codes post, logo rows and end card the day Main has its code and logo.
- Counts on the reel (2,700+ mats, 470+ tile sets) are from the arsenal note for app 1.25.55; confirm with the rebuild before a launch.
- Hybrid end card (I2) is still unsolved; the standing end card is the logo-row card.
