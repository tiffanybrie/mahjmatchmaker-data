import json,sys
from PIL import Image
a=Image.open('g/3_e2f6183a-5bd5-414f-bbde-123c35354211.jpg').convert('RGB'); b=Image.open('g/OXBLOOD-2.png').convert('RGB')
import numpy as np
for im,box,n in ((a,(250,380,330,436),'misty-spruce'),(a,(380,690,440,732),'glowstick'),(b,(150,760,290,858),'oxblood')):
    c=im.crop(box).resize((260,182),Image.LANCZOS); c.save(f'pg/s/{n}.webp',quality=90); print(n,np.median(np.asarray(c).reshape(-1,3),0))
rows=json.load(open('rows.json')); rows=[r for r in rows if r[0]!='Newer colors']+[['Newer colors',[['Oxblood','#6e3434','paint',1],['Misty Spruce','#5E7F7A','paint',0],['Glowstick','#F8E62E','paint',0]]]]; json.dump(rows,open('rows.json','w'))
import os; sys.path[:0]=['/home/claude/mahjmatchmaker-data/scripts/albumcard','/home/claude/mahjmatchmaker-data/builder','/home/claude/mahjmatchmaker-data/scripts']; cwd=os.getcwd(); os.chdir('/home/claude/mahjmatchmaker-data'); import racks as RK
S=json.load(open('builder/bbracks.json')); os.chdir(cwd)
import re
sl=lambda n:re.sub('[^a-z]+','-',n.lower()).strip('-')
for x in S:
    os.chdir('/home/claude/mahjmatchmaker-data'); o=RK.bb(x['name']); os.chdir(cwd); o=o.convert('RGBA'); o.thumbnail((420,80)); o.save(f'pg/o/{sl(x["name"])}.webp',quality=80)
old=[x['name'] for x in S]
html=open('tpl.html').read().replace('/*ROWS*/',json.dumps(rows)).replace('/*OLD*/',json.dumps(old)); open('pg/index.html','w').write(html)
import base64,glob
def uri(p): return 'data:image/'+('png' if p.endswith('png') else 'webp')+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
A={p[3:]:uri(p) for p in glob.glob('pg/s/*.webp')+glob.glob('pg/o/*.webp')}; A['map.png']=uri('pg/map.png')
h=html.replace("im.src='s/'+k+'.webp'","im.src=A['s/'+k+'.webp']").replace("i.src='o/'+sl(n)+'.webp'","i.src=A['o/'+sl(n)+'.webp']").replace("mi.src='map.png'","mi.src=A['map.png']").replace("<script>\nconst ROWS","<script>const A="+json.dumps(A)+";</script><script>\nconst ROWS")
os.makedirs('one',exist_ok=True); open('one/index.html','w').write(h); print(len(h)/1e6)
