import cv2,numpy as np,torch,torch.nn as nn,sys,os
R='/home/claude/mahjmatchmaker-data/assets/'
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b+=[nn.Conv2d(nf,3*up*up,3,1,1)]; s.body=nn.ModuleList(b); s.ps=nn.PixelShuffle(up); s.up=up
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.ps(o)+nn.functional.interpolate(x,scale_factor=s.up,mode='nearest')
net=Net(); net.load_state_dict(torch.load('gv3.pth',map_location='cpu')['params']); net.eval(); torch.set_num_threads(2)
def sr(im):
    x=torch.from_numpy(im[:,:,::-1].copy()).permute(2,0,1).float()[None]/255
    with torch.inference_mode(): y=net(x)[0].clamp(0,1).permute(1,2,0).numpy()
    return (y[:,:,::-1]*255).round().astype(np.uint8)
P=(86,280,994,1070) # panel incl. border on the 4:5 cover
def align(a,b):
    sift=cv2.SIFT_create(6000); m=np.full(a.shape[:2],255,np.uint8); m[270:1085,75:1005]=0
    k1,d1=sift.detectAndCompute(a,m); k2,d2=sift.detectAndCompute(b,None); M=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,k=2) if x.distance<.72*y.distance]
    if len(M)<12: return None
    H,inl=cv2.estimateAffinePartial2D(np.float32([k2[x.trainIdx].pt for x in M]),np.float32([k1[x.queryIdx].pt for x in M]),ransacReprojThreshold=4)
    return H if H is not None and inl.sum()>=12 else None
def tall(s):
    a=cv2.imread(R+f'covers/albums/uniform-v3/{s}.jpg'); b=cv2.imread(R+f'tiles/album/{s.replace("cypress-forest","cypress")}.jpg'); H=align(a,b); x0,y0,x1,y1=P
    if H is None: return None
    full=a.copy(); m=np.zeros(a.shape[:2],np.float32); m[y0-26:y1+44,x0-26:x1+26]=1    # the panel and its soft shadow come from the source photo
    B=cv2.warpAffine(b,H,(1080,1350),flags=cv2.INTER_LANCZOS4 if np.hypot(H[0,0],H[1,0])>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    ok=cv2.warpAffine(np.ones(b.shape[:2],np.uint8),H,(1080,1350))
    if ok[y0:y1,x0:x1].mean()<.995: return None
    r=(m==0)&(ok>0)   # match colour where both exist
    F=lambda q:np.concatenate([q,np.ones((len(q),1))],1)
    X=cv2.GaussianBlur(B,(0,0),3)[r].astype(float); Y=cv2.GaussianBlur(a,(0,0),3)[r].astype(float); w=np.linalg.lstsq(F(X[::3]),Y[::3],rcond=None)[0]; Z=B.reshape(-1,3).astype(float); B=np.clip(Z+np.clip(F(Z)@w-Z,-38,38),0,255).reshape(1350,1080,3)
    m=cv2.GaussianBlur(m,(0,0),5)[...,None]; full=(a*(1-m)+B*m).astype(np.uint8)
    c=full[:,160:920]
    if s in ('spring-love','shangri-la','preppy-soiree','lilac-soiree'): c=cv2.bilateralFilter(cv2.resize(cv2.resize(c,(380,675),interpolation=cv2.INTER_AREA),(760,1350),interpolation=cv2.INTER_CUBIC),7,18,5)
    big=cv2.resize(sr(c),(1081,1920),interpolation=cv2.INTER_AREA)[:,:1080]; soft=cv2.resize(c,(1081,1920),interpolation=cv2.INTER_CUBIC)[:,:1080]
    return compose(a,cv2.addWeighted(big,.8,soft,.2,0))
def compose(a,bg):
    x0,y0,x1,y1=P; out=bg.astype(float); sh=np.zeros(out.shape[:2],np.float32); sh[y0+295:y1+295,x0+1:x1-1]=.30; sh=cv2.GaussianBlur(sh,(0,0),18)[...,None]; out*=1-sh
    # the panel's own edge: find it, so no photo pixels from around the old panel come along
    out[y0+285+1:y1+285-1,x0+1:x1-1]=a[y0+1:y1-1,x0+1:x1-1]; return out.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    os.makedirs('tall',exist_ok=True)
    for s in sys.argv[1:]:
        o=tall(s); print(s,'no source' if o is None else 'ok',flush=True)
        if o is not None: cv2.imwrite(f'tall/{s}.jpg',o,[1,96])
