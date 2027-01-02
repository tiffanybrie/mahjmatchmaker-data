import cv2,numpy as np,subprocess,os
R='/home/claude/mahjmatchmaker-data/'; F=R+'assets/tiles/faces/miss-darling-cameo-blue/clean/'
S=3 if 0 else 2; W,H=1080*S,1350*S
back=cv2.imread('/home/claude/cb/back.png').astype(float)
back[549:563,40:412]=np.median(back[549:563,60:400],1)[:,None]   # leftover hairlines under the stitch rows
def rmask(w,h,r):
    m=np.zeros((h*2,w*2),np.uint8);r*=2;cv2.rectangle(m,(r,0),(w*2-r,h*2),255,-1);cv2.rectangle(m,(0,r),(w*2,h*2-r),255,-1)
    for a in(r,w*2-r):
        for b in(r,h*2-r): cv2.circle(m,(a,b),r,255,-1)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)/255.
def put(bg,t,x,y,w,h,r=17):
    x,y,w,h,r=[int(round(v*S)) for v in(x,y,w,h,r)]
    t=cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA if w<t.shape[1] else cv2.INTER_CUBIC); m=rmask(w,h,r)
    P=1000; big=cv2.copyMakeBorder(bg,P,P,P,P,cv2.BORDER_REPLICATE) ; a=big[y+P:y+P+h,x+P:x+P+w]; a[:]=t*m[...,None]+a*(1-m[...,None]); bg[:]=big[P:-P,P:-P]
def face(n):
    im=cv2.imread(F+n+'.png',cv2.IMREAD_UNCHANGED)[:,30:690,:3].astype(float)
    a=np.clip(im/252.,0,1); sat=(a.max(2)-a.min(2))[...,None]
    o=a**1.9*(1-.18*np.clip(sat*1.6,0,1)); d=np.clip((1-a.min(2))/.08,0,1)[...,None]   # depth of the brand's own lead photo; white stays white
    return np.clip((a*(1-d)+o*d)*252,0,255)
def backs(y0,y1,cw,ch,ox,oy,g=6,bg=None):
    if bg is None: bg=np.ones((H,W,3))*np.array([140,98,64.])
    y=oy
    while y<y1:
        x=ox
        while x<1080: put(bg,back,x,y,cw-g,ch-g,18); x+=cw
        y+=ch
    return bg
lead=cv2.imread('lead.png').astype(float)
def photo(bg,ytop,x0,y1,k):  # lead photo fills ytop..1350, photo bottom row y1, scale k
    hh=(1350-ytop)/k; c=lead[int(y1-hh):int(y1),int(x0):int(x0+1080/k)]; bg[ytop*S:]=cv2.resize(c,(W,H-ytop*S),interpolation=cv2.INTER_CUBIC)
# A: big backs on top, lead photo below
a=backs(0,675,352,461,-164,-195); a[675*S:]=255; photo(a,675,300,628,1.06); cv2.imwrite('bgA.png',a)
# B: backs only, Malachite size
b=backs(0,1350,352,461,-164,-176); cv2.imwrite('bgB.png',b)
# C: big backs on top, big faces below
c=backs(0,700,352,461,-164,-195); c[700*S:]=np.array([196,178,164.])
for r,names in enumerate([['bam-9','dot-3','crak-9','flower-roses-1','soap'],['dot-1','joker-lady-1','crak-2','bam-9','wind-south']]):
    for i,n in enumerate(names): put(c,face(n),-55+i*243,1350-2*322+r*322+4-(0),238,317,17)
cv2.imwrite('bgC.png',c)
