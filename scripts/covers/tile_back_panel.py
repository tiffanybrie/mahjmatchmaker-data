"""Cover panel from REAL tile backs (Jan 1 2027, Miss Darling): finds the whole backs in the brand's all-backs photo, straightens each,
lays them 6 x 4 edge to edge at under their own size, so nothing is stretched. Look at /tmp/tilebacks/dbg.png after running.
Usage: python3 tile_back_panel.py <all-backs photo> <out.jpg>   (index 1 is skipped and the order is set for 14 backs: adjust per photo)"""
import sys,os,cv2,numpy as np; _d='/tmp/tilebacks'; os.makedirs(_d,exist_ok=True)
im=cv2.imread(sys.argv[1]); I=im.astype(int); H,W=im.shape[:2]
m=(((I[...,2]-I[...,0])>6)|(I.max(2)<95)).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)))
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); out=[]; dbg=im.copy()
for c in cs:
    x,y,w,h=cv2.boundingRect(c)
    if cv2.contourArea(c)<20000 or x<3 or y<3 or x+w>W-3 or y+h>H-3: continue
    p=cv2.convexHull(c)[:,0].astype(np.float32); r=cv2.boxPoints(cv2.minAreaRect(p))
    L=[]
    for i in range(4):
        a,b=r[i],r[(i+1)%4]; d=b-a; n=np.array([-d[1],d[0]])/np.linalg.norm(d); cc=c[:,0].astype(np.float32)
        t=((cc-a)@d)/(d@d); dist=np.abs((cc-a)@n); s=cc[(t>.25)&(t<.75)&(dist<40)]
        vx,vy,px,py=cv2.fitLine(s,cv2.DIST_HUBER,0,.01,.01).ravel(); L.append((vy,-vx,vy*px-vx*py))
    q=[]
    for i in range(4):
        A=np.array([L[i-1][:2],L[i][:2]]); q.append(np.linalg.solve(A,[L[i-1][2],L[i][2]]))
    q=np.array(q,np.float32)
    # order so long side is vertical
    if np.linalg.norm(q[1]-q[0])>np.linalg.norm(q[2]-q[1]): q=np.roll(q,-1,0)
    cv2.polylines(dbg,[q.astype(int)],True,(0,0,255),2)
    lo=(np.linalg.norm(q[1]-q[0]),np.linalg.norm(q[2]-q[1]))
    w2,h2=150,196; S=4
    M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[w2*2,0],[w2*2,h2*2],[0,h2*2]]))
    t=cv2.warpPerspective(im,M,(w2*2,h2*2),flags=cv2.INTER_LANCZOS4); out.append((lo,t))
print(len(out),[tuple(int(v) for v in o[0]) for o in out])
cv2.imwrite(_d+'/dbg.png',dbg); T=[o[1] for o in out]
cv2.imwrite(_d+'/strip.png',np.vstack([cv2.resize(dbg,(1500,1071)),cv2.resize(np.hstack((T+T[:16])[:16]),(1500,123))]))
np.save(_d+'/T.npy',np.array(T))
T=np.load(_d+'/T.npy'); T=[T[i] for i in range(14) if i!=1]; n=len(T)
# 6 x 4, working at 2x of the cover panel (906x788)
W,H=1812,1576; cw,ch=W/6,H/4; g=5
bg=np.full((H,W,3),(28,32,44),np.uint8)
order=[2,9,6,11,0,8, 5,12,4,10,7,1, 11,3,8,2,12,9, 0,7,10,5,3,6]
# unique first use upright, second use turned upside down (a real tile can lie either way)
seen={}
for k,i in enumerate(order):
    r,c=divmod(k,6); x0=int(round(c*cw)); y0=int(round(r*ch)); x1=int(round((c+1)*cw)); y1=int(round((r+1)*ch))
    w,h=x1-x0-g,y1-y0-g; t=T[i%n]; 
    if i in seen: t=t[::-1,::-1]
    seen[i]=1
    t=t[7:-5,8:-8]; t=cv2.resize(t,(w,h),interpolation=cv2.INTER_LANCZOS4)
    t=np.clip(cv2.addWeighted(t,1.35,cv2.GaussianBlur(t,(0,0),2.2),-.35,0),0,255)
    s=4; R=26; m=np.zeros((h*s,w*s),np.uint8); rr=R*s
    cv2.rectangle(m,(rr,0),(w*s-rr,h*s),255,-1); cv2.rectangle(m,(0,rr),(w*s,h*s-rr),255,-1)
    for a,b in((rr,rr),(w*s-rr,rr),(rr,h*s-rr),(w*s-rr,h*s-rr)): cv2.circle(m,(a,b),rr,255,-1)
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
    X,Y=x0+g//2,y0+g//2; bg[Y:Y+h,X:X+w]=(t*m+bg[Y:Y+h,X:X+w]*(1-m)).astype(np.uint8)
cv2.imwrite(sys.argv[2],bg,[1,93])
