"""12 Tile Sets of Christmas: set every album's match count from the LIVE holiday page, never from the Nov 18 grid spec.
Why (Dec 1 2026): assets/social/holiday-album-grids/spec.json counts were written Nov 18; the albums grew since (Dear Santa
26 -> 29 live, December 1994 3 -> 31), so Days 1-4 said "see all 26" for an album of 29. The reel/story/grid CTA count must be
what she and her followers see on the page.
Usage: live_counts.py [--write]   prints slug: spec count -> live count; --write updates spec.json. reel.py-based builds run
this first (the day builder refuses a count that differs from live: check_count(slug, n))."""
import re, sys, json, os, urllib.request
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
SPEC = R + 'assets/social/holiday-album-grids/spec.json'
URL = 'https://www.mahjmatchmaker.com/holiday-mahjong-matches'


def live():
    h = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf8', 'ignore')
    slugs = [s['slug'] for s in json.load(open(SPEC))]
    pos = sorted((m.start(), m.group(1)) for m in re.finditer(r'id="([a-z0-9-]+)"', h) if m.group(1) in slugs)
    out = {}
    for k, (p, s) in enumerate(pos):
        seg = h[p:pos[k + 1][0] if k + 1 < len(pos) else len(h)]
        out[s] = len(set(re.findall(r'/([a-z0-9-]+-mat)\.jpg', seg)))
    return out


def check_count(slug, n):
    c = live().get(slug)
    if c is not None and c != int(n):
        sys.exit(f'REFUSED: {slug} says {n} matches but the live holiday page shows {c}. Run live_counts.py --write and use {c}.')


if __name__ == '__main__':
    L = live(); sp = json.load(open(SPEC))
    for s in sp:
        c = L.get(s['slug'])
        print(f"{s['slug']}: spec {s['count']} -> live {c}")
        if c and '--write' in sys.argv: s['count'] = c
    if '--write' in sys.argv: json.dump(sp, open(SPEC, 'w'), indent=1, ensure_ascii=False)
