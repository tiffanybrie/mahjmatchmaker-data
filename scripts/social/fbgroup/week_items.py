#!/usr/bin/env python3
"""Every partner launch the weekly Facebook group post must cover (Tiffany Dec 2 2026 11:24am: the draft named 2 of Miss Mahjong's
5 new mats; "it's one thing to miss it, and it's another thing to know why you're missing it").
WHY IT WAS MISSED: the draft was typed by hand from a quick look at Brand Watch, with no list of what earlier posts already featured.
This lists every visible partner item in Brand Watch (just dropped, this week, coming soon) found since the LAST POSTED group post,
plus older launches whose product name never appeared in any posted group post. Build every draft from this output.
Rules (Tiffany Dec 2): no YOLO Mahjong; no brick-and-mortar shop news; no unnamed products ("a 4-layer swirl set"); a set made by one
brand and sold by another is credited to its maker; MAHJMATCH named once; the partner count comes from the live codes page.
usage: week_items.py [--since YYYY-MM-DD]   (default: date of the newest docs/social/group-post-*.post.txt marked POSTED in docs/ANSWERS.md)"""
import json, os, re, sys, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
d = json.load(open(R + 'config/brand-watch-curated.json'))
posts = sorted(glob.glob(R + 'docs/social/group-post-*.post.txt'))
posted_text = ' '.join(open(p).read().lower() for p in posts)
since = sys.argv[sys.argv.index('--since') + 1] if '--since' in sys.argv else '2026-11-24'
SKIP = re.compile(r'yolo', re.I)
for sec in ('this_week', 'just_dropped', 'coming_soon'):
    print(f'== {sec}')
    for x in d[sec]:
        if x.get('hidden') or not x.get('partner') or SKIP.search(x['brand']): continue
        f = (x.get('found') or '')[:10]
        names = re.findall(r'\b([A-Z][\w\'&]+(?: [A-Z][\w\'&]+)*)\b', x['what'])
        unseen = [n for n in names if len(n) > 4 and n.lower() not in posted_text and n.lower() not in x['brand'].lower()]
        if f >= since or unseen:
            print(f"  {x.get('date') or f} | {x['brand']} | {x['what'][:140]}" + ('' if f >= since else f"   <- never in a posted group post: {', '.join(unseen[:4])}"))
