import sys; sys.path.insert(0,'/home/claude/cvx'); import cv2,numpy as np; sys.path.insert(1,'.'); from sheet import get
B='https://cdn.shopify.com/s/files/1/0946/7458/3873/files/'
im=cv2.imread(get(B+'Mini-Leather-8.jpg?v=1783864474')); im2=cv2.imread(get(B+'Mini-Leather-7.jpg?v=1783864474')); print(im.shape,cv2.__version__,hasattr(cv2,'xphoto'))
cv2.imwrite('a.png',np.hstack([im,im2])); 
m=im[:752,:745].copy(); g=m.astype(int); H,W=m.shape[:2]
hsv=cv2.cvtColor(m,cv2.COLOR_BGR2HSV); t=((g.min(2)>95)).astype(np.uint8)*255
# background brick = white outside the mat; mat polygon
mat=np.zeros((H,W),np.uint8); cv2.fillPoly(mat,[np.int32([[0,0],[719,0],[737,735],[728,744],[0,740]])],255)
t=cv2.morphologyEx(t&mat,cv2.MORPH_OPEN,np.ones((5,5))); t=cv2.dilate(t,np.ones((11,11)))
sh=np.zeros_like(t)
for dx in range(0,40,3):
    sh|=cv2.warpAffine(t,np.float32([[1,0,-dx],[0,1,min(6,dx//4)]]),(W,H))
bad=(sh>0)&(mat>0)
# square the mat up first
q=np.float32([[0,0],[721,0],[739,746],[0,742]]); N=1400; M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[N,0],[N,N],[0,N]]))
q2=720; M2=cv2.getPerspectiveTransform(q,np.float32([[0,0],[q2,0],[q2,q2],[0,q2]]))
a=cv2.warpPerspective(m,M2,(q2,q2),flags=cv2.INTER_LANCZOS4); b=cv2.warpPerspective(bad.astype(np.uint8)*255,M2,(q2,q2))>30
# even the light a little so copied leather blends
L=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(np.float32); w=(~b).astype(np.float32)
def blur(x,s): return cv2.GaussianBlur(x*w,(0,0),s)/np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3)
lo=np.dstack([blur(L[...,c],45) for c in range(3)]); hi=L-lo; flat=(hi+lo.mean((0,1))).clip(0,255).astype(np.uint8)
logo=np.zeros(b.shape,bool); logo[538:640,522:636]=True; keep=b.copy(); b=b|logo
dst=np.zeros_like(flat); cv2.xphoto.inpaint(flat,(~b).astype(np.uint8)*255,dst,cv2.xphoto.INPAINT_SHIFTMAP)
sm=cv2.GaussianBlur((logo&~keep).astype(np.float32),(0,0),3)[...,None]*(~keep)[...,None]; dst=(dst*(1-sm)+flat*sm).astype(np.uint8)
res=(dst.astype(np.float32)-lo.mean((0,1))+lo*.55+lo.mean((0,1))*.45).clip(0,255).astype(np.uint8); res=cv2.cvtColor(res,cv2.COLOR_LAB2BGR)
cv2.imwrite('b.png',np.hstack([a,res])); cv2.imwrite('chestnut.png',res)

E=cv2.resize(res,(1400,1400),interpolation=cv2.INTER_LANCZOS4); E=np.clip(E.astype(np.float32)*1.7-cv2.GaussianBlur(E,(0,0),1.6).astype(np.float32)*.7,0,255).astype(np.uint8); cv2.imwrite('chestnut.png',E)
# tone of the sunny table photo
T=cv2.imread('/home/claude/mahjmatchmaker-data/assets/albums/sunday-blues/mats/sunday-mahjong-vegan-leather-premium.jpg'); p=T[215:380,400:640]; r=cv2.cvtColor(p,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32); e=cv2.cvtColor(E,cv2.COLOR_BGR2LAB).astype(np.float32)
for c in range(3): e[...,c]=(e[...,c]-e[...,c].mean())*(r[:,c].std()/e[...,c].std() if c else 1.15)+r[:,c].mean()
cv2.imwrite('chestnut_tan.png',cv2.cvtColor(e.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR))
import json
C=json.load(open('lea.json')); I=[u for r in C if 'Brown Vegan' in r[0] for u in r[1]]
for k,q in((8,None),(9,None),(7,None)):
    c=cv2.imread(get(I[k])); print(k,c.shape); cv2.imwrite(f'ch{k}.png',cv2.resize(c,(700,int(c.shape[0]*700/c.shape[1]))))
a=[cv2.imread(f'ch{k}.png')[:930] for k in(8,9,7)]; h=min(x.shape[0] for x in a); cv2.imwrite('c.png',np.vstack([np.hstack([cv2.resize(E,(1050,1050)),cv2.resize(cv2.imread('chestnut_tan.png'),(1050,1050))]),np.hstack([x[:h] for x in a])]))
Y=cv2.cvtColor(T,cv2.COLOR_BGR2HSV); pm=np.zeros(T.shape[:2],np.uint8); cv2.fillPoly(pm,[np.int32([[430,95],[940,280],[685,850],[65,455]])],255)
ok=(pm>0)&(Y[...,2]>95)&(Y[...,2]<215)&(Y[...,1]>85); r=cv2.cvtColor(T,cv2.COLOR_BGR2LAB)[ok].astype(np.float32); print('leather px',ok.sum(),np.median(T[ok],0)[::-1])
e=cv2.cvtColor(E,cv2.COLOR_BGR2LAB).astype(np.float32)
for c in range(3): e[...,c]=(e[...,c]-e[...,c].mean())*(.6 if c else 1.1)+np.median(r[:,c])
cv2.imwrite('chestnut_tan.png',cv2.cvtColor(e.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)[:1385,:1375])
cv2.imwrite('chestnut_true.png',E[:1385,:1375])
c=cv2.imread(get(I[8])); k=c.shape[1]/700; N=1900
M=cv2.getPerspectiveTransform(np.float32([[88,20],[700,20],[700,650],[47,650]])*k,np.float32([[0,0],[N,0],[N,N],[0,N]])); w=cv2.warpPerspective(c,M,(N,N),flags=cv2.INTER_AREA); cv2.imwrite('charleston.png',w)
cv2.imwrite('c.png',np.hstack([cv2.resize(x,(680,680),interpolation=cv2.INTER_AREA) for x in(cv2.imread('chestnut_true.png'),cv2.imread('chestnut_tan.png'),w)]))
