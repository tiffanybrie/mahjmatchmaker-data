"""12 Tile Sets of Christmas: build ONE day end to end, the same way every day (Dec 1 2026, after Days 1-4 went out
with stale "see all N" counts from a hand-run of six scripts).
Steps: live counts (live_counts.py) -> album grid jpg + grid reel per album (albumgrid build/reel, combined days are
concatenated) -> Find Your Mat-ch Table-view raws (config/social/12-days-dayNN-fym.json, plus -dayNNb- for a second set)
-> phone segment -> tall reel cover (tall_cover.py, gate reel_cover_check) -> reel -> 4 stories (advent, top 8, FYM
table, Reply ALBUM end card).
Usage: build_day.py <day>     outputs assets/social/12-days/dayNN/"""
import json, os, sys, subprocess, glob, shutil
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
H = R + 'scripts/social/twelve_days/'
day = int(sys.argv[1]); dd = f'{day:02d}'
D = json.load(open(R + 'config/social/12-days.json'))['days'][day - 1]
O = R + f'assets/social/12-days/day{dd}/'; W = f'/home/claude/work-12d-{dd}/'
os.makedirs(O, exist_ok=True); os.makedirs(W + 'raw', exist_ok=True); os.makedirs(W + 'grids', exist_ok=True)
run = lambda *a: subprocess.run([str(x) for x in a], check=True)
py = lambda s, *a: run(sys.executable, H + s, *a)
py('live_counts.py', '--write')
slugs = [D['slug']] + D.get('also', [])
SP = {s['slug']: s for s in json.load(open(R + 'assets/social/holiday-album-grids/spec.json'))}
json.dump([SP[s] for s in slugs], open(W + 'spec.json', 'w'))
run(sys.executable, R + 'scripts/social/albumgrid/build.py', W + 'spec.json', W + 'grids')
run(sys.executable, R + 'scripts/social/albumgrid/reel.py', W + 'spec.json', W + 'grids')
grids = [W + f'grids/{s}-reel.mp4' for s in slugs]
if len(grids) > 1:
    run('ffmpeg', '-v', 'error', '-y', *sum([['-i', g] for g in grids], []), '-filter_complex',
        ''.join(f'[{i}:v]' for i in range(len(grids))) + f'concat=n={len(grids)}:v=1:a=0[v]', '-map', '[v]',
        '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', W + 'grid.mp4')
else: shutil.copy(grids[0], W + 'grid.mp4')
count = sum(SP[s]['count'] for s in slugs)
shots = []
for f in sorted(glob.glob(R + f'config/social/12-days-day{dd}*-fym.json')):
    py('fym_raws.py', f, W + 'raw'); shots += [s[0] for s in json.load(open(f))['shots']]
py('phone_seg.py', W + 'raw', D.get('pill') or f"{D['brand']} mats · Table view", W + 'phone.mp4', *shots)
cov = O + f"{D['slug']}-reel-cover.jpg"
if not os.path.exists(cov): py('tall_cover.py', D['slug'], cov)
run(sys.executable, R + 'scripts/checks/reel_cover_check.py', cov)
py('reel.py', day, cov, W + 'grid.mp4', count, O, W + 'phone.mp4')
py('advent.py', day, O + 'story-1-advent.png')
py('endcard.py', day, count, O + 'story-4-reply-album.png', '--story')
run('ffmpeg', '-v', 'error', '-y', '-ss', '1.2', '-i', W + 'phone.mp4', '-frames:v', '1', O + 'story-3-fym-table.jpg')
g = Image.open(W + f'grids/{slugs[0]}-grid.jpg').convert('RGB'); c = Image.new('RGB', (1080, 1920), (246, 233, 223))
g.thumbnail((1080, 1350)); c.paste(g, (0, (1920 - g.height) // 2)); c.save(O + 'story-2-top8.jpg', quality=92)
for x in glob.glob(O + '*_work') + glob.glob(O + 'work'): shutil.rmtree(x, ignore_errors=True)
print(f'DAY {day} {D["slug"]}: count {count} (live) ->', O)
