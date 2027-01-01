import re,cv2,numpy as np
s=open('/home/claude/mahjmatchmaker-data/scripts/covers/tile_back_panel.py').read(); a=s.index('im=cv2.imread'); b=s.index("print(len(out)")
import sys; sys.argv=['x','/home/claude/md/p2.png','']
big=cv2.imread('/home/claude/md/p2x.png'); K=big.shape[1]/1500
c=s[a:b].replace("M=cv2.getPerspectiveTransform(q,","M=cv2.getPerspectiveTransform((q*K).astype(np.float32),").replace("cv2.warpPerspective(im,","cv2.warpPerspective(big,").replace("w2,h2=150,196","w2,h2=180,236"); exec(c)
T=[o[1] for o in out]; print(len(T)); cv2.imwrite('T.png',np.hstack([cv2.resize(t,(150,196)) for t in T]))
T=[T[i] for i in range(len(T)) if i!=1]; n=len(T)
W,H=1080,1350; cw,ch=226,296; x00,y00=-25,-67; g=4
bg=np.full((H+900,W+900,3),(20,24,34),np.uint8); ox=oy=450
order=[2,9,6,11,0, 8,5,12,4,10, 7,1,11,3,8, 0,12,9,2,7, 3,10,5,1,6]; i=0; seen=set()
for r in range(5):
    for co in range(5):
        k=order[i]%n; i+=1; t=T[k]
        if k in seen: t=t[::-1,::-1]
        seen.add(k); t=t[9:-7,10:-10]; w,h=cw-g,ch-g; t=cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA if t.shape[1]>w else cv2.INTER_CUBIC)
        q=4;R=22*q; m=np.zeros((h*q,w*q),np.uint8); cv2.rectangle(m,(R,0),(w*q-R,h*q),255,-1); cv2.rectangle(m,(0,R),(w*q,h*q-R),255,-1)
        for A,B in((R,R),(w*q-R,R),(R,h*q-R),(w*q-R,h*q-R)): cv2.circle(m,(A,B),R,255,-1)
        m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
        t=np.clip(cv2.addWeighted(t,1.5,cv2.GaussianBlur(t,(0,0),2.5),-.5,0),0,255); X=ox+x00+co*cw; Y=oy+y00+r*ch; bg[Y:Y+h,X:X+w]=(t*m+bg[Y:Y+h,X:X+w]*(1-m)).astype(np.uint8)
bg=bg[oy:oy+H,ox:ox+W]; cv2.imwrite('bg.jpg',bg,[1,95]); print(np.percentile(bg.reshape(-1,3),[20,35,50],axis=0)[:,::-1])
