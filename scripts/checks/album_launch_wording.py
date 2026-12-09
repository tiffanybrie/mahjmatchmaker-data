#!/usr/bin/env python3
"""Album pages must not keep dated launch wording after the launch (Dec 9 2026: Juniper said 'launches November 11',
Sadie Jane 'launches Wednesday 11/25', Deco Indigo 'opens for preorder Thursday 11/26' weeks later; NO DATES OUTSIDE CODE PAGES).
Reads every album page in site/livepatch/album-fym-link/footer-injection.html's map + /holiday-mahjong-matches, live.
FAIL lists page + phrase. Usage: python3 scripts/checks/album_launch_wording.py"""
import re, json, subprocess, sys, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
inj = open(os.path.join(REPO, 'site/livepatch/album-fym-link/footer-injection.html')).read()
paths = list(json.loads(re.search(r'var M=(\{.*?\});', inj).group(1)).keys()) + ['/holiday-mahjong-matches']
PAT = re.compile(r'(launch(es|ing)? (on )?(mon|tue|wed|thu|fri|sat|sun|january|february|march|april|may|june|july|august|september|october|november|december|\d)'
                 r'|opens? for preorder|preorder opens|drops? (mon|tue|wed|thu|fri|sat|sun|\d)|\b(1[0-2]|[1-9])/(3[01]|[12]\d|[1-9])\b)', re.I)
fails = []
for p in paths:
    h = subprocess.run(['curl', '-sL', '--max-time', '30', 'https://www.mahjmatchmaker.com' + p], capture_output=True, text=True).stdout
    txt = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S)
    txt = re.sub(r'https?://\S+', ' ', txt)
    for m in PAT.finditer(txt):
        ctx = re.sub(r'<[^>]+>', ' ', txt[max(0, m.start() - 40):m.end() + 30]); fails.append(f'{p}: ...{" ".join(ctx.split())}...')
        break
print(('FAIL album_launch_wording (%d):\n  ' % len(fails) + '\n  '.join(fails)) if fails else f'PASS album_launch_wording: {len(paths)} album pages, no dated launch wording')
sys.exit(1 if fails else 0)
