import cv2,numpy as np
im=cv2.imread('c0x.png'); K=3; q=np.float32([(308,537),(450,456),(592,622),(452,705)])*K; w,h=452,592
M=cv2.getPerspectiveTransform(q,np.float32([(0,0),(w,0),(w,h),(0,h)]))
A=cv2.getPerspectiveTransform(np.float32([(57,8),(428,14),(32,570),(413,570)]),np.float32([(46,48),(406,48),(46,544),(406,544)]))
t=cv2.warpPerspective(im,A@M,(w,h),flags=cv2.INTER_CUBIC).astype(float)
# plain blue: measured between the stitches; stitches kept, lighting evened, rim redrawn in the same blue with the soft edge the tile has
blue=np.median(t[60:530,70:100].reshape(-1,3),0); print('blue rgb',blue[::-1])
s=np.clip((t.min(2)-blue.min()-18)/50,0,1); s[:34]=0;s[h-36:]=0;s[:,:24]=0;s[:,w-24:]=0
g=np.linspace(1.03,.97,h)[:,None,None]
base=np.ones((h,w,3))*blue*g; white=np.array([240,244,248.]); o=base*(1-s[...,None])+white*s[...,None]
yy,xx=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); o*=1-.16*(np.clip(1-e/16,0,1)**2)[...,None]
hl=np.exp(-((yy-(h-15))/2.2)**2)*(xx>34)*(xx<w-34); o=o+(255-o)*.55*cv2.GaussianBlur(hl,(0,0),1.5)[...,None]
cv2.imwrite('back.png',np.clip(o,0,255).astype(np.uint8))
W,H=1080,1350; cw,ch=226,296; bg=np.full((H+900,W+900,3),(140,98,64),np.uint8)
for r in range(5):
    for c in range(5):
        t2=cv2.resize(o.clip(0,255).astype(np.uint8),(cw-5,ch-5),interpolation=cv2.INTER_AREA); m=np.zeros(((ch-5)*4,(cw-5)*4),np.uint8); R=80; hh,ww=m.shape
        cv2.rectangle(m,(R,0),(ww-R,hh),255,-1);cv2.rectangle(m,(0,R),(ww,hh-R),255,-1)
        for a,b in((R,R),(ww-R,R),(R,hh-R),(ww-R,hh-R)): cv2.circle(m,(a,b),R,255,-1)
        m=cv2.resize(m,(cw-5,ch-5),interpolation=cv2.INTER_AREA)[...,None]/255.; X=450-25+c*cw;Y=450-67+r*ch
        bg[Y:Y+ch-5,X:X+cw-5]=(t2*m+bg[Y:Y+ch-5,X:X+cw-5]*(1-m)).astype(np.uint8)
cv2.imwrite('bg.jpg',bg[450:450+H,450:450+W],[1,95])
