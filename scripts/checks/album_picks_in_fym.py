"""Every album whose launch slot (config/album-launch-slots.json) is today or earlier must have Tiffany's picks in Find Your Mat-ch:
its FYM set (s.album == album slug) has a non-empty m list. Dec 6 8:57pm: Beaumont went live Dec 3 with m=[] and FYM led with a
Tigre de Tartan mat. Usage: python3 scripts/checks/album_picks_in_fym.py <fym index.html>; exit 1 = an album is missing its picks."""
import sys, json, datetime
h = open(sys.argv[1]).read(); i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8; D, _ = json.JSONDecoder().raw_decode(h[i:])
slots = json.load(open('config/album-launch-slots.json'))['slots']
ALIAS = {'deco-lagoon': 'bam-bird-boutique-deco', 'deco-indigo': 'bam-bird-boutique-deco-indigo', 'deco-mulberry': 'bam-bird-boutique-deco-mulberry', 'cmc-cabana-apres-ski': None}
today = datetime.date.today().isoformat(); bad = []
for alb, day in slots.items():
    if day > today or ALIAS.get(alb, '') is None: continue
    s = next((x for x in D['sets'] if x.get('album') == alb or x['slug'] == ALIAS.get(alb, alb)), None)
    if not s or not s.get('m'): bad.append(alb)
for a in bad: print('FAIL album live but no picks in FYM:', a)
print('albums checked:', len([1 for a, d in slots.items() if d <= today]), 'missing picks:', len(bad)); sys.exit(1 if bad else 0)
