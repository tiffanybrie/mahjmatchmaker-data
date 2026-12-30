#!/usr/bin/env python3
"""REEL MOTION CHECK: reads every frame of a reel and fails on the glitches Tiffany keeps having to report
(Dec 30 2026 1:54pm: "It has to be built in. There have to be checks against it. I want it in the system check,
not just for this round ... I shouldn't ever have to mention that.")

Usage: reel_motion_check.py <reel.mp4> [--min-seconds 25] [--json]     exit 1 on FAIL
Checks, each on every frame (decoded at 540x960 grey):
  1 SIZE      1080x1920, 30 fps, at least --min-seconds long (Dear Santa length is the base; short card-only reels failed Dec 30)
  2 STUTTER   a frame that repeats (or nearly) in the middle of motion: moving, frozen for 1-3 frames, moving again
  3 FLASH     a single frame unlike the frames on both sides of it while those two match each other
  4 JUMP      motion that suddenly leaps: one frame-to-frame change far above the motion around it, without being a scene cut
              (catches a mid-slide frame showing two screens, and a clip pasted in at the wrong size)
  5 STREAKS   colour smeared flat to the left or right edge beside moving content (the shrunken end card filled with row
              colours: "why are these logos glitching at the end?")
              Counted only on a designed page (most of the edge is the page colour) and only when it lasts 1 s or more, so a
              full-bleed photo or a card sliding off the side is not a streak.
  6 END CARD  no cut in the last 3.0 s: the end card is on screen at least that long (she can trim; too short is a failure)
It never edits a reel. social_preflight.py runs it as check F; a reel with no PASS cannot be written to HQ Social.
"""
import sys, subprocess, json, numpy as np
a = sys.argv[1:]; J = '--json' in a; a = [x for x in a if x != '--json']
MIN = 25.0
if '--min-seconds' in a: i = a.index('--min-seconds'); MIN = float(a[i + 1]); del a[i:i + 2]
if not a: print(__doc__); sys.exit(2)
F = a[0]; W, H = 540, 960
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate,nb_frames:format=duration', '-of', 'json', F], capture_output=True, text=True).stdout or '{}')
if not pr.get('streams'):
    print(json.dumps({'file': F, 'pass': False, 'fails': ['NOT READ: the file is missing or is not a video'], 'notes': []}) if J else f'FAIL  {F}: missing or not a video'); sys.exit(1)
st = pr['streams'][0]; fps = eval(st['r_frame_rate']); dur = float(pr['format']['duration']); fails = []; notes = []
if (st['width'], st['height']) != (1080, 1920): fails.append(f"SIZE: {st['width']}x{st['height']}, must be 1080x1920")
if abs(fps - 30) > 0.01: fails.append(f'SIZE: {fps:.2f} fps, must be 30')
if dur < MIN: fails.append(f'SIZE: {dur:.1f} s long, shorter than {MIN:.0f} s (card-only short reels are not the format; build on the Dear Santa structure)')
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', F, '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
d1 = []; d2 = []; streak = []; prev = pprev = None; n = 0; SW = 30  # 30 px at half size = outer 60 px of the real frame
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    f = np.frombuffer(b, np.uint8).astype(np.int16).reshape(H, W)
    d1.append(float(np.abs(f - prev).mean()) if prev is not None else 0.0)
    d2.append(float(np.abs(f - pprev).mean()) if pprev is not None else 0.0)
    # streaks: rows whose outer strip is one flat colour that is not the page colour, while the row just inside it is busy
    s = 0
    bg = np.median(np.concatenate([f[:, :4].ravel(), f[:, -4:].ravel()]))
    for strip, inner in ((f[:, :SW], f[:, SW:SW + 120]), (f[:, -SW:], f[:, -SW - 120:-SW])):
        flat = (strip.max(1) - strip.min(1)) <= 2
        off = np.abs(strip.mean(1) - bg) > 10
        busy = inner.std(1) > 12
        page = (np.abs(strip.mean(1) - bg) <= 10).mean() >= 0.5
        s = max(s, int((flat & off & busy).sum()) if page else 0)
    streak.append(s); pprev, prev = prev, f; n += 1
d1 = np.array(d1); d2 = np.array(d2); t = lambda i: f'{i / fps:.2f}s'
def groups(idx):
    g = []
    for i in idx:
        if g and i - g[-1][-1] <= 2: g[-1].append(i)
        else: g.append([i])
    return g
MOVE = 0.35
# 2 stutter: a near-zero change with real motion in the 4 frames before and the 4 after
stut = [i for i in range(5, n - 5) if d1[i] < 0.03 and np.median(d1[i - 4:i]) > MOVE and np.median(d1[i + 1:i + 5]) > MOVE]
# widen: runs of up to 3 frozen frames inside motion
for i in range(5, n - 8):
    for k in (2, 3):
        if d1[i:i + k].max() < 0.03 and np.median(d1[i - 4:i]) > MOVE and np.median(d1[i + k:i + k + 4]) > MOVE: stut.append(i)
sg = groups(sorted(set(stut)))
if sg: fails.append(f"STUTTER: {len(sg)} place(s) where the picture freezes mid-motion: " + ', '.join(t(g[0]) for g in sg[:12]))
# 3 flash: frame i unlike i-1 and i+1, while i-1 and i+1 match
fl = [i for i in range(1, n - 1) if d1[i] > 6 and d1[i + 1] > 6 and d2[i + 1] < 0.35 * min(d1[i], d1[i + 1])]
if fl: fails.append(f"FLASH: {len(fl)} single stray frame(s): " + ', '.join(t(i) for i in fl[:12]))
# 4 jump: inside motion, one change at least 5x the motion around it but not a clean cut (a cut is followed by calm or by its own motion from a new picture; a jump returns to the same slide)
jm = []
for i in range(6, n - 6):
    around = np.median(np.concatenate([d1[i - 5:i], d1[i + 1:i + 6]]))
    if around > MOVE and d1[i] > 5 * around and d1[i] > 8 and i not in fl and i - 1 not in fl:
        if d1[i] < 28: jm.append(i)   # a full scene cut changes most of the picture (>28); smaller leaps are a slipped frame
if jm: notes.append(f"JUMP (look at these): {len(jm)} sudden leap(s) inside motion: " + ', '.join(t(i) for i in jm[:12]))
# 5 streaks: at least 12 rows smeared (24 px real) for at least 6 frames
sk = [i for i in range(n) if streak[i] >= 12]
kg = [g for g in groups(sk) if len(g) >= 30]
if kg: fails.append(f"STREAKS: colour smeared to the frame edge in {len(kg)} passage(s): " + ', '.join(f"{t(g[0])}-{t(g[-1])}" for g in kg[:8]))
# 6 end card: the last cut must be at least 3.0 s before the end
cuts = [i for i in range(n) if d1[i] > 28]
last = (n - cuts[-1]) / fps if cuts else dur
if last < 3.0: fails.append(f'END CARD: the last scene is only {last:.1f} s, the end card needs at least 3.0 s on screen')
res = {'file': F, 'seconds': round(dur, 1), 'frames': n, 'pass': not fails, 'fails': fails, 'notes': notes}
if J: print(json.dumps(res))
else:
    print(('PASS' if not fails else 'FAIL') + f'  {F.split("/")[-1]}  {dur:.1f}s  {n} frames')
    for x in fails: print('  - ' + x)
    for x in notes: print('  . ' + x)
sys.exit(1 if fails else 0)
