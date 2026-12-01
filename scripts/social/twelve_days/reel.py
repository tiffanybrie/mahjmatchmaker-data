"""12 Tile Sets of Christmas daily reel (Tiffany Dec 1 12:45pm). Scenes: advent card with today's tile closed -> today's tile turns
to its album cover -> tall album cover -> top 8 grid animation (scripts/social/albumgrid/reel.py) -> end card (Comment ALBUM, Day N+1 tomorrow).
Usage: reel.py <day> <tall_cover.jpg> <grid_reel.mp4> <count> <outdir>   (silent: she adds the song)"""
import sys, os, subprocess
R = '/home/claude/mahjmatchmaker-data'; T = R + '/scripts/social/twelve_days'
day, cover, grid, count, od = sys.argv[1], os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3]), sys.argv[4], os.path.abspath(sys.argv[5])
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
fc = ("[0][1]xfade=transition=fade:duration=0.5:offset=1.1[ab];[ab][2]xfade=transition=fadeblack:duration=0.4:offset=3.0[abc];"
      "[abc][3]xfade=transition=fade:duration=0.4:offset=4.8[abcd];[abcd][4]xfade=transition=fade:duration=0.5:offset=14.3[v]")
out = f'{od}/day{int(day):02d}-reel.mp4'
run('ffmpeg', '-v', 'error', '-y', *sum([['-i', f'{w}/{x}.mp4'] for x in 'abcde'], []), '-filter_complex', fc, '-map', '[v]', *V, '-movflags', '+faststart', out)
print(out)
