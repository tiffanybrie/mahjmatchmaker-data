#!/usr/bin/env python3
"""ONE COMMAND for a new album's reel, on the standing album reel template (year.html).  Usage: new_reel.py <set>
Needs: a row in newsets.json, the finished album cards (assets/cards/<set>/ + manifest.json), the 1080x1920 reel cover at cv/<set>-cover.jpg.
Does: cards in her album order (holiday, Mahjong Row, Tigre left out; never edited) -> records the live app -> renders -> card-code check + motion check."""
import sys,os,json,subprocess
from PIL import Image
k=sys.argv[1]; R='/home/claude/mahjmatchmaker-data/'; B=R+f'assets/cards/{k}/'; E=json.load(open('newsets.json'))[k]
OUT=('Row & Co','Tigre','Splash','Mahjong Studios'); m=[c for c in sorted(json.load(open(B+'manifest.json'))['cards'],key=lambda c:c['order']) if not c.get('holiday') and not any(x in c['brand'] for x in OUT)]
[os.remove('c/'+f) for f in os.listdir('c') if f.startswith(k+'-')]
for i,c in enumerate(m): Image.open(B+c['file']).convert('RGB').resize((1080,1350),Image.LANCZOS).save(f'c/{k}-{i}.jpg',quality=95)
assert os.path.exists(f'cv/{k}-cover.jpg'),'reel cover missing'
run=lambda *a: subprocess.run([sys.executable,*a],check=True)
if '--no-app' not in sys.argv: run('cap_new.py',k)
run('newfull.py',k); sys.exit(subprocess.call([sys.executable,R+'scripts/checks/reel_motion_check.py',f'send/{k}-reel.mp4']))
