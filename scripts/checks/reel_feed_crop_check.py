#!/usr/bin/env python3
"""Reel FEED-CROP gate (Tiffany Dec 15 2026 12:46pm: the Coquette restock reel's headlines ran under her username in the
Instagram feed; "I just don't understand why I have to give this kind of feedback").
Instagram shows a reel in the feed as the middle 4:5 (y285-1635 of 1080x1920) with the account name over the top of that crop.
On scenes with a plain ground, NOTHING (text, cards, phone) may sit above y=320 or below y=1640.
Usage: reel_feed_crop_check.py <reel.mp4> [--until SECONDS]   (--until = where the approved end card starts; it is exempt)
Also writes <reel>.feedview.jpg: every 2 s as the feed shows it. LOOK AT IT before the reel goes to her."""
import sys, subprocess, json, os, numpy as np
from PIL import Image
f = sys.argv[1]; until = float(sys.argv[sys.argv.index('--until') + 1]) if '--until' in sys.argv else None
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
end = until or dur; bad = []; tiles = []; t = 0.5
COVER = float(sys.argv[sys.argv.index('--cover-until') + 1]) if '--cover-until' in sys.argv else 0   # opening = the reel's own full-bleed cover photo (a photo on a plain table reads as a 'plain ground'): only its picture may run up there
PH = [float(x) for x in sys.argv[sys.argv.index('--phone') + 1].split('-')] if '--phone' in sys.argv else (0, 0)   # Jan 1 2027: seconds where the app's phone runs off the BOTTOM on purpose (approved since the pinned launch reel). Only the bottom rule is skipped there; the top rule still applies
while t < end:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    import io; im = Image.open(io.BytesIO(raw)).convert('RGB'); a = np.asarray(im).astype(int)
    bg = np.median(np.concatenate([a[40:60, 40:200].reshape(-1, 3), a[1860:1880, 40:200].reshape(-1, 3)]), axis=0)
    plain = np.abs(a[40:60, 40:200] - bg).sum(2).mean() < 12 and np.abs(a[1860:1880, 880:1040] - bg).sum(2).mean() < 12
    if plain and t >= COVER:
        top = (np.abs(a[100:320] - bg).sum(2) > 70).mean(); bot = (np.abs(a[1640:1840] - bg).sum(2) > 70).mean()
        if top > 0.002: bad.append(f'{t:.1f}s: content above y320 ({top:.1%} of the band): hidden under the account name in the feed')
        if bot > 0.002 and not PH[0] <= t <= PH[1]: bad.append(f'{t:.1f}s: content below y1640 ({bot:.1%}): cut off in the feed / under the link lane')
    tiles.append(im.crop((0, 285, 1080, 1635)).resize((216, 270))); t += 2.0
sheet = Image.new('RGB', (216 * len(tiles), 270)); [sheet.paste(x, (i * 216, 0)) for i, x in enumerate(tiles)]; sheet.save(os.path.splitext(f)[0] + '.feedview.jpg', quality=85)
print('reel feed crop:', 'PASS' if not bad else 'FAIL'); [print('  ', b) for b in bad[:12]]; sys.exit(1 if bad else 0)
