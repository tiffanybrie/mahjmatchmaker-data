"""Miss Mahjong scalloped racks sold in one shape: Cornflower Blue and Peach Sorbet only have an angled brand photo, so the straight-on
Butter Yellow photo is tinted to the colour measured on their own brand photo (Tiffany Jan 1 2027: "If we have a straight rack for the Miss Mahjong yellow, why don't we have the same thing")."""
import json,os,shutil,numpy as np
from PIL import Image
X=json.load(open('assets/racks/card/index.json')); idx=X['racks']; src=Image.open(idx['Miss Mahjong Butter Yellow Scalloped']['file']).convert('RGBA'); a=np.asarray(src).astype(float); al=a[...,3]>200; L=a[...,:3]@np.array([.3,.59,.11])
q=lambda v,p:np.percentile(v,p,axis=0)
for n in ('Miss Mahjong Cornflower Blue Scalloped','Miss Mahjong Peach Sorbet Scalloped'):
    f=idx[n]['file']; old=f.replace('.png','-angled.png')
    if not os.path.exists(old): shutil.copy(f,old)
    b=np.asarray(Image.open(old).convert('RGBA')).reshape(-1,4).astype(float); b=b[b[:,3]>200][:,:3]; o=np.argsort(b@np.array([.3,.59,.11])); b=b[o]; k=len(b)
    dark,mid,light=b[int(k*.05):int(k*.25)].mean(0),b[int(k*.4):int(k*.7)].mean(0),b[int(k*.9):int(k*.98)].mean(0)   # the rack's own shadow, body and highlight
    from scipy.ndimage import gaussian_filter
    T=gaussian_filter(L,1.2); face=np.median(L[40:110][al[40:110]]); lo=q(L[al],6); t=np.clip((T-lo)/(face-lo),0,1.25)[...,None]; out=np.where(t<=1,dark+(mid-dark)*t,mid+(light-mid)*(t-1)*2)
    hole=(L<lo*.8)[...,None]; out=np.where(hole,a[...,:3],out); out=np.dstack([np.clip(out,0,255),a[...,3]]).astype('uint8'); Image.fromarray(out).save(f); idx[n]['note']='straight view: Butter Yellow shape (same rack) in this rack\'s own measured colour; angled original kept beside it'
json.dump(X,open('assets/racks/card/index.json','w'),indent=1,ensure_ascii=False)
