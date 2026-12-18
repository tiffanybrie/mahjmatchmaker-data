# Facebook groups: answer the match questions where they are asked (plan, Dec 18 2026)

Tiffany, Dec 18 2:52am: the questions Find Your Mat-ch answers ("what mat matches these tiles?", "what racks go with this mat?") are asked inside Facebook groups, not on Google. Groups have rules. A list was made once and dropped.

## What happened to the old list
It exists: config/fb-groups.json. 9 groups joined on Nov 12, 13 more on a to-join list, 7 marked skip or unread. A week of 7 intro posts was drafted for Nov 12 to 18. **Nothing was ever posted and the week was never put in front of her to approve.** A daily check has printed "ask Tiffany" since then and no chat acted on it.

## The change in approach
The Nov 11 plan was intro posts ("Hi, I'm Tiffany, I built a tool"). That is promotion, and most groups limit it.
The new plan is answers. Someone asks a matching question; she answers it with a picture of the match. That is what groups are for, it is allowed almost everywhere, and it is the one thing nobody else can do as fast: we have 1,500+ finished match cards and Find Your Mat-ch can mock up any tile set on any mat in a minute.

## How one answer works
1. **Find.** Each day Claude reads the groups she belongs to in her Chrome (her Facebook), newest posts and in-group search for: mat for, what mat, which mat, match, racks for, goes with, what tiles. Only posts from the last 24 hours; older ones are stale.
2. **Make.** The answer is a match card: their tiles on 1 to 3 mats, with racks. From the album if we have one; made in Find Your Mat-ch if we don't. The card already carries the Mahj Matchmaker name.
3. **Write.** Two lines in her voice, about their set, no sales words. Example: "Ooh, I love Sorbet. I matched it on these three; the middle one is my favorite because the pink in the border picks up the back of the tile."
4. **Link, by the group's rule.** Three kinds of group:
   - Links welcome: the tool link goes in a comment under her answer.
   - Answers yes, links no: picture and words only. The card's own wordmark does the work.
   - No promotion of any kind: skip the group.
5. **Follow up.** Replies to her answer are read the next day and answered.

## Limits that keep her account and her name safe
- At most 3 answers a day, never two in one group on the same day, never the same wording twice.
- Never in a group whose rules ban promotion; never on a brand's own group with other brands' mats.
- She is never spoken for as loving a product unless she has said so (her standing rule); the default wording describes why the colours match.
- Every answer is logged (group, post, card, words, time) in config/fb-groups.json.

## Groups to start with (from the saved list; rules as read Nov 12)
| Group | Size | Rule read |
|---|---|---|
| Mahj it Pretty | 3.1K | pretty tables, mats and tiles; no promo rule listed |
| Talk Mah Jongg to Me! | 6.6K | vendors welcome, 2 to 3 promo posts a week |
| Mahjong Meets Moxie | 5.3K | no rules listed |
| Mahj On Georgia | 4K | very active; no rules listed |
| Traveling Mahjong, Mahjong 4 Friends, St. Louis Mahj Club, Mah Jongg Tournaments, Northern Georgia Mahjong | | joined; rules to re-read before the first answer |
Rules get re-read for every group before its first answer; five weeks have passed.
Still to join (her Nov 12 yes to "join every substantial mahj group, a few a day"): 13 groups on the list.

## How we will know it works
The weekly Find Your Mat-ch number (docs/analytics/FYM-WEEKLY.md) already counts visits. Group answers get their own count: answers posted, replies and reactions, and visits on the days answers went out. Four weeks, then keep, change or stop.

## The one decision that is hers
Her rule is that nothing is posted under her name without her seeing the exact words. Answers lose their value after a few hours, so two ways to run it:
- **A. She approves each one.** Up to 3 drafts a day on one HQ card, picture and words shown as they will appear; she taps yes. Slower, and it is daily work for her.
- **B. She approves the pattern once.** She sees 5 real example answers, approves the shape (picture + two lines + link rule), and Claude posts answers of that shape without asking each time. Anything outside the shape still goes to her.
Main's recommendation: B, after she has seen the 5 examples.

Needs from her: look at the 5 example answers when they are on HQ, then A or B.
