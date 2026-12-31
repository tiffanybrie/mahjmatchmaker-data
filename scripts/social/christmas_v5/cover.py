import sys,json,re,numpy as np,io,subprocess
sys.path.insert(0,'/home/claude/mahjmatchmaker-data/scripts/covers'); import reel_cover_code as Q
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B={'dear-santa':'Anders Ruff','rackin-rudolph':'Hip Hip Mahjong','nutcracker-ballet':'Mahj Squad','holly-jolly-red':"Bam! Let's Mahjong",'holly-jolly-green':"Bam! Let's Mahjong",'holly-jolly-pink':"Bam! Let's Mahjong",'tinselle-emerald':'Virora Mahjong','tinselle-ruby':'Virora Mahjong','nivalee-blue':'Virora Mahjong','cmc-apres-ski':'Charleston Mahjong Club','december-1994':None}
P=json.load(open('plan.json'))
for k,b in B.items():
    im=Image.open(f'/home/claude/mahjmatchmaker-data/assets/social/christmas-2026/covers/{k}-cover.jpg').convert('RGB')
    if b:
        box=(127,1424,953,1594); s=Image.new('L',im.size,0); ImageDraw.Draw(s).rounded_rectangle((box[0],box[1]+10,box[2],box[3]+10),85,fill=130); im.paste((20,25,45),(0,0),s.filter(ImageFilter.GaussianBlur(16)))
        d=ImageDraw.Draw(im); d.rounded_rectangle(box,85,fill=(255,255,255)); a=P[k]['acc'].lstrip('#'); ink=tuple(int(a[i:i+2],16) for i in (0,2,4)); l=f'{b.upper()} DISCOUNT CODE'
        Q.center(d,l,Q.fit(l,Q.POP,30,5,box[2]-box[0]-110),box[1]+20,ink,5); Q.center(d,'MAHJMATCH',ImageFont.truetype(Q.CAP,84),box[1]+58,ink,3)
    im.save(f'cv/{k}-cover.jpg',quality=96,subsampling=0)
