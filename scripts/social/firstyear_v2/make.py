import glob,os,colorsys,math,json,sys
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
B='/home/claude/mahjmatchmaker-data/assets/'
C={os.path.basename(p)[:-4]:p for p in glob.glob(B+'covers/albums/uniform-v3/*.jpg')}
for s in('beaumont','oasis','sadie-jane'): C[s]=B+f'covers/albums/00-{s}-mahjong-tiles-cover.jpg'
def col(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; a=np.asarray(im.crop((int(w*.2),int(h*.27),int(w*.8),int(h*.68))).resize((60,50))).reshape(-1,3); m=np.median(a,0)/255
    return colorsys.rgb_to_hsv(*m)
I={k:(col(p),Image.open(p).size) for k,p in C.items()}
print(len(C),{k:v[1] for k,v in I.items() if abs(v[1][0]/v[1][1]-.8)>.02})
o=sorted(I,key=lambda k:(I[k][0][0]+.03)%1)
for k in o: print(k,[round(x,2) for x in I[k][0]])
json.dump({k:C[k] for k in o},open('still/order.json','w'))
