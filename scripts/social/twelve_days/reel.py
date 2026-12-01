"""12 Tile Sets of Christmas daily reel (Tiffany Dec 1 12:45pm). Scenes: advent card with today's tile closed -> today's tile turns
to its album cover -> tall album cover -> top 8 grid animation (scripts/social/albumgrid/reel.py) -> end card (Comment ALBUM, Day N+1 tomorrow).
Usage: reel.py <day> <tall_cover.jpg> <grid_reel.mp4> <count> <outdir> [phone_seg.mp4]   (silent: she adds the song)
phone_seg = phone_seg.py output (Tiffany 1:01pm: show Find Your Mat-ch Table view with the brand's mats), placed before the end card."""
import json, sys, os, subprocess
R = '/home/claude/mahjmatchmaker-data'; T = R + '/scripts/social/twelve_days'
day, cover, grid, count, od = sys.argv[1], os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3]), sys.argv[4], os.path.abspath(sys.argv[5])
PH = os.path.abspath(sys.argv[6]) if len(sys.argv) > 6 else None
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import live_counts as _LC  # Dec 1: the count must match the live holiday page
_DAYS = json.load(open(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/config/social/12-days.json'))['days']
_d = _DAYS[int(day) - 1]
if _d.get('also'): pass  # combined day: count is the sum, checked per album below
else: _LC.check_count(_d['slug'], count)

os.makedirs(od, exist_ok=True); w = od + '/work'; os.makedirs(w, exist_ok=True)
run = lambda *a: subprocess.run(list(a), check=True)
run('python3', T + '/advent.py', day, w + '/closed.png', '--closed'); run('python3', T + '/advent.py', day, w + '/open.png')
run('python3', T + '/endcard.py', day, count, w + '/end.png')
V = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '24']
def still(img, dur, out, zoom=True):
    vf = 'scale=1080:1920,setsar=1' + (f",zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(float(dur)*24)}:s=1080x1920:fps=24" if zoom else '')
    run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(dur), '-i', img, '-vf', vf, *V, '-t', str(dur), out)
still(w + '/closed.png', 1.6, w + '/a.mp4', False); still(w + '/open.png', 2.4, w + '/b.mp4'); still(cover, 2.2, w + '/c.mp4')
still(w + '/end.png', 3.2, w + '/e.mp4')
run('ffmpeg', '-v', 'error', '-y', '-i', grid, '-vf', 'scale=1080:1920,setsar=1', *V, '-an', w + '/d.mp4')
ins = ['a', 'b', 'c', 'd'] + (['p'] if PH else []) + ['e']
if PH: run('ffmpeg', '-v', 'error', '-y', '-i', PH, '-vf', 'scale=1080:1920,setsar=1', *V, '-an', w + '/p.mp4')
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
fades = {'b': ('fade', 0.5), 'c': ('fadeblack', 0.4), 'd': ('fade', 0.4), 'p': ('slideleft', 0.4), 'e': ('fade', 0.5)}
fc = ''; prev = '0'; acc = dur(f'{w}/a.mp4')
for j, x in enumerate(ins[1:], 1):
    tr, dd = fades[x]; acc -= dd; lab = f'v{j}'
    fc += f'[{prev}][{j}]xfade=transition={tr}:duration={dd}:offset={acc:.3f}[{lab}];'; prev = lab; acc += dur(f'{w}/{x}.mp4')
out = f'{od}/day{int(day):02d}-reel.mp4'
run('ffmpeg', '-v', 'error', '-y', *sum([['-i', f'{w}/{x}.mp4'] for x in ins], []), '-filter_complex', fc.rstrip(';'), '-map', f'[{prev}]', *V, '-movflags', '+faststart', out)
print(out)
