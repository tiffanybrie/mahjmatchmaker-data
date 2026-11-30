"""FYM 1.24.9 (Tiffany Nov 30 5:24pm: 'a lot of the pattern backs... aren't good enough'): printed / textured backs
(Bam Bird motif backs, YMI picture + ridged backs) were one flat colour on the Table view walls. Each now carries a
SPRITE: one whole real back cut from the brand's own product photo (backs half of the photo), drawn whole on every
wall tile (TVD.backs[slug].s, already supported by the wall renderer). Pearlescent gets a real pearl patch sheet.
Boxes: docs/fym/backs-boxes.md. usage: sprites1249.py <index.html> <photo dir>"""
import sys,json,io,base64,re
from PIL import Image
p,ph=sys.argv[1],sys.argv[2]
B={'bam-bird-boutique-mcm':(1134,352,1262,530),'bam-bird-boutique-mcm-olive-pink':(1143,346,1274,528),'bam-bird-boutique-origami':(1103,190,1235,374),
'bam-bird-boutique-classic-mahjong-tile-set':(1069,351,1200,535),'bam-bird-boutique-classic-lavender':(1156,181,1280,355),'bam-bird-boutique-classic-teal':(1162,150,1290,330),
'bam-bird-boutique-east-meets-west-emerald':(1154,344,1276,515),'bam-bird-boutique-east-meets-west-periwinkle':(1158,172,1280,342),'bam-bird-boutique-deco':(1174,342,1300,519),
'bam-bird-boutique-deco-mulberry':(1176,342,1303,518),'bam-bird-boutique-deco-indigo':(1178,348,1305,524),
'yellow-mountain-imports-toucan':(998,256,1179,494),'yellow-mountain-imports-panda':(1179,226,1369,476),'yellow-mountain-imports-god-of-fortune':(1016,227,1180,464),
'yellow-mountain-imports-peony':(1145,261,1313,494),'yellow-mountain-imports-koi':(1180,259,1357,502),'yellow-mountain-imports-huntington':(1172,458,1355,697),
'yellow-mountain-imports-pattaya':(1024,264,1205,510),'yellow-mountain-imports-pepper':(1006,222,1194,468),'yellow-mountain-imports-harbor-mint':(1005,222,1192,468),
'yellow-mountain-imports-rosehill':(1161,233,1346,476),'yellow-mountain-imports-harbor-tide':(1154,228,1340,473),'yellow-mountain-imports-indigo-bay':(1166,230,1350,473)}
h=open(p).read();i=h.index('const D=')+8;D,end=json.JSONDecoder().raw_decode(h[i:]);end+=i
bk=D['tv']['backs'];n=0
for slug,b in B.items():
    im=Image.open(f'{ph}/{slug}_t.jpg').convert('RGB');x0,y0,x1,y1=b;c=im.crop((x0+3,y0+3,x1-3,y1-3)).resize((120,160),Image.LANCZOS)
    o=io.BytesIO();c.save(o,'WEBP',quality=82);bk.setdefault(slug,{})['s']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode();n+=1
o=io.BytesIO();Image.open(sys.argv[3] if len(sys.argv)>3 else ph+'/../pearl.webp').save(o,'WEBP',quality=84)
bk.setdefault('pearlescent',{})['p']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode();bk['pearlescent']['b']='#e3d5c3'
h=h[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[end:]
h=re.sub(r'Find Your Mat-ch 1\.\d+\.\d+','Find Your Mat-ch 1.24.9',h,count=1)
open(p,'w').write(h);print('sprites',n)
