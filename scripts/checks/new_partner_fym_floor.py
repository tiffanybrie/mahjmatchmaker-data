#!/usr/bin/env python3
"""NEW PARTNER = IN FIND YOUR MAT-CH (Tiffany Dec 2 2026 11:02am: Mahjilune, Lemondrop and Bird Bam Tiles had live code pages but
nothing in Find Your Mat-ch; "it's a partner brand. Yes, of course it needs to be added in to Find Your Match. Why do I have to tell you that?").
Prints one line per brand in config/partners-pipeline.json (new partners) whose code works but whose tile sets / mats are not in FYM.
Empty output = fine. Read by scripts/hooks/may_i_stop.py (refuses the stop) and front_door.py (line 1).
WHY IT SLIPPED: the onboarding doc said 'listed in the match inbox for Main's next FYM build' (no date), and partner_coverage could not
read these stores (not in the partner watch store list), so it showed a soft 'store not read' note instead of 'N items missing'."""
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pipe = {b['brand'].lower() for b in json.load(open(os.path.join(R, 'config/partners-pipeline.json')))['brands']}
out = subprocess.run([sys.executable, os.path.join(R, 'scripts/checks/partner_coverage.py')], capture_output=True, text=True, cwd=R, timeout=180).stdout
for l in out.splitlines():
    m = re.match(r'\s+(.+?) \(([^)]*)\): (.*)', l)
    if not m: continue
    b, src, gaps = m.groups()
    if 'pipeline' not in src and b.lower() not in pipe: continue
    if re.search(r'\d+ (tile sets|mats) not in FYM|store not read automatically', gaps) and 'HELD' not in gaps:
        print(f'NEW PARTNER NOT IN FIND YOUR MAT-CH: {b}: {gaps[:300]}')

# Dec 2 11:04am (Tiffany: "we must always at all times be aware of what's going on with both their products and their promotions"):
# every partner's information pipeline is part of the same floor: page, link route, store watched, newsletter, Instagram, favorite.
try:
    _c = subprocess.run([sys.executable, os.path.join(R, 'scripts/checks/partner_checklist.py')], capture_output=True, text=True, cwd=R, timeout=120).stdout
    for l in _c.splitlines():
        m = re.match(r'\s{2}(.+?): (.+)$', l)
        if m and not l.startswith('PARTNER'): print(f'PARTNER PIPELINE GAP: {m.group(1)}: {m.group(2)} (newsletter = signed up with mahjmatchmaker@; ig = followed; favorite = IG favorite; routes = config/link-routes.json)')
except Exception: pass
