"""Tile colours with the PHOTO BACKGROUND removed. For each set: back colour (wall patch / recorded) + face & accent colours."""
import sys,json,io,os,re,concurrent.futures as cf
sys.path.insert(0,'/tmp/fymrepo/scripts/fym/auto'); from common import *
import numpy as np, cv2
from PIL import Image
from sklearn.cluster import KMeans
from skimage.color import rgb2lab,lab2rgb
D=json.load(open('/tmp/fymbk/D.json')); os.makedirs('/tmp/fymbk/tp',exist_ok=True)
live=json.load(open('/tmp/fymfsp/site-app/live.json')); base=live['base']; ib=live['index'].rsplit('/',1)[0]+'/'
def fetch(s):
    p=f"/tmp/fymbk/tp/{s['slug']}.jpg"
    if os.path.exists(p): return p
    t=D['tiles'].get(s['tile']) or {}; f=t.get('full')
    if not f: return None
    us=[f] if f.startswith('http') else [base+f, ib+f]
    for u in us:
        try: Image.open(io.BytesIO(get(u,40,binary=True))).convert('RGB').save(p,quality=92); return p
        except Exception as e: err=e
    print('noimg',s['slug'],f[:90],str(err)[:60]); return None
def cols(p):
    im=cv2.imread(p); h,w=im.shape[:2]; k=360/max(h,w); im=cv2.resize(im,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA); h,w=im.shape[:2]
    lab=rgb2lab(im[...,::-1]/255.)
    b=np.concatenate([lab[:6].reshape(-1,3),lab[-6:].reshape(-1,3),lab[:,:6].reshape(-1,3),lab[:,-6:].reshape(-1,3)])
    km=KMeans(3,n_init=2,random_state=0).fit(b); share=np.bincount(km.labels_)/len(b)
    near=np.zeros((h,w),bool)
    for c,sh in zip(km.cluster_centers_,share):
        if sh>=.25: near|=np.linalg.norm(lab-c,axis=2)<13
    n,cc=cv2.connectedComponents(near.astype('uint8'),connectivity=4)
    edge=set(np.unique(np.concatenate([cc[0],cc[-1],cc[:,0],cc[:,-1]])))-{0}
    bg=np.isin(cc,list(edge)); bg=cv2.dilate(bg.astype('uint8'),np.ones((3,3)))>0
    ch=np.hypot(lab[...,1],lab[...,2]); white=(lab[...,0]>80)&(ch<9); keep=~bg&~white
    # soft grey shadow on a pale ground
    shadow=(ch<7)&(lab[...,0]>55); keep&=~shadow
    x=lab[keep]
    if len(x)<400: x=lab[~white]
    if len(x)<400: return [],float(bg.mean())
    x=x[np.random.RandomState(0).choice(len(x),min(9000,len(x)),False)]
    km=KMeans(7,n_init=2,random_state=0).fit(x); c=np.bincount(km.labels_,minlength=7)/len(x)
    out=[]
    for j in np.argsort(-c):
        if c[j]<.03: continue
        r=np.clip(lab2rgb(km.cluster_centers_[j].reshape(1,1,3)).reshape(3),0,1); out.append(['#%02x%02x%02x'%tuple(int(round(v*255)) for v in r),round(float(c[j]),3)])
    return out,float(bg.mean())
if __name__=='__main__':
    with cf.ThreadPoolExecutor(12) as ex: P=list(ex.map(fetch,D['sets']))
    out={}
    for s,p in zip(D['sets'],P):
        f,bg=cols(p) if p else ([],0); b=D['tv']['backs'].get(s['slug'],{})
        out[s['slug']]={'back':b.get('b') if isinstance(b.get('b'),str) else None,'faces':f,'bg':round(bg,2)}
    json.dump(out,open('/tmp/fymbk/tilecol.json','w')); print(len(out),sum(1 for v in out.values() if not v['faces']),'no faces;',sum(1 for v in out.values() if not v['back']),'no back'); print(out['miss-miss-darling-tortoise'])
