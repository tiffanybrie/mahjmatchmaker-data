import page as P, json, os, sys
from PIL import Image
import numpy as np
H=P.H; G=dict(P.G)
M1=G['Metallics'][:8]; M2=G['Metallics'][8:]
ORDER=[('Reds',G['Reds']),('Oranges',G['Oranges']),('Metallics',M1),('Yellows',G['Yellows']),('Pinks',G['Pinks']),('More metallics',M2),('Greens',G['Greens']),('Wood stains',G['Wood stains']),('Blues',G['Blues']),('Purples',G['Purples']),('Blacks, grays and whites',G['Neutrals'])]
z=np.load('blank.npz'); r,al,g=[np.asarray(Image.fromarray(z[k].astype('float32')).resize((1056,160),Image.LANCZOS)) for k in('ratio','al','g')]
np_=np.dstack([np.clip(r*100,0,255),np.clip(128+g*34,0,255),np.clip(al*255,0,255)]).astype('uint8'); Image.fromarray(np_).save('pg/map.png')
ph={'Glowstick':('3_e2f6183a-5bd5-414f-bbde-123c35354211.jpg',(430,1690-0)),} 
im=P.P; rows=[]; n=0
def chip(box,name):
    x0,y0,x1,y1=box; c=im.crop((x0-2,y0-3,x1+2,y1+3)).resize((260,int(260*(y1-y0+6)/(x1-x0+4))),Image.LANCZOS); c.save(f'pg/s/{P.sl(name)}.webp',quality=90)
extra=[('Glowstick','3_e2f6183a-5bd5-414f-bbde-123c35354211.jpg'),('Misty Spruce','3_e2f6183a-5bd5-414f-bbde-123c35354211.jpg'),('Oxblood','OXBLOOD-2.png')]
def kind(k): return 'metal' if 'Metallic' in k else 'wood' if k in('Dark Walnut','Red Mahogany','Provincial','Weathered Oak','White Wood Stain','Clear') else 'paint'
new={'Taupe Metallic':'#cfc8c3','White Wood Stain':'#dccfbd','Oxblood':'#6e3a37'}
out=[]
for t,L in ORDER:
    R=[]
    for k,b in L: chip(b,k); R.append([k,H.get(k) or new[k],kind(k),0 if k in H else 1])
    out.append([t,R])
Image.open('g/'+extra[0][1]).convert('RGB').crop((90,920,190,960) if 0 else (560,1740//2-170,700,1740//2-110)).save('pg/s/glowstick.webp')
json.dump(out,open('rows.json','w')); print(sum(len(r) for _,r in out))
