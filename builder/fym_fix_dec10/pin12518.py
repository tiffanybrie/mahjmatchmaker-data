"""FYM 1.25.18: swap the V12518PIN/ (jsDelivr) and V12518RAW/ (raw GitHub, rankings fallback) placeholders for the commit that holds
site-app/fym-v125-18/{c/rk.json,t12518/*} on fym-site-preview, and write the records that name the pinned photos
(config/fym-tile-circle-crops-oct26.json for T.cf, gate [44]; builder/fym_flags/tile_photo_flags.json, gate [3c]).
Usage: python3 pin12518.py <index.html> <assets commit sha>"""
import sys, re, json, os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
p, sha = sys.argv[1], sys.argv[2]; assert re.fullmatch(r'[0-9a-f]{40}', sha)
JD = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/site-app/fym-v125-18/'
RW = f'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/{sha}/site-app/fym-v125-18/'
h = open(p).read(); n, nr = h.count('V12518PIN/'), h.count('V12518RAW/'); assert n > 0 and nr > 0
h = h.replace('V12518PIN/', JD).replace('V12518RAW/', RW); open(p, 'w').write(h); print('pinned', n, '+ raw', nr, '->', sha)
i = h.index('const D=') + 8; D, _ = json.JSONDecoder().raw_decode(h[i:])
key = 'www.ohmymahjong.com/year-of-the-goat-collection'; t = D['tiles'][key]
CC = json.load(open(REPO + 'config/fym-tile-circle-crops-oct26.json'))
CC['tiles'][key] = {'name': t['n'], 'full': t['full'], 'cf': t['cf'], 'note': 'Dec 10 2026 FYM 1.25.18: circle approved by Tiffany Dec 9 10:42pm (20 faces + 2 wood columns of the approved split), assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-circle.jpg'}
json.dump(CC, open(REPO + 'config/fym-tile-circle-crops-oct26.json', 'w'), indent=1, ensure_ascii=False)
TF = json.load(open(REPO + 'builder/fym_flags/tile_photo_flags.json'))
TF['year-of-the-goat'] = {'name': t['n'], 'maker': t['bn'], 'flag': 'ok', 'note': 'Dec 10 v12518 add: backs + faces split approved by Tiffany Dec 9 10:31pm (assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5.jpg); catalog set, album page not live', 'photo': t['full']}
json.dump(TF, open(REPO + 'builder/fym_flags/tile_photo_flags.json', 'w'), indent=1, ensure_ascii=False)
print('records: circle crop + tile photo flag for', t['n'])
