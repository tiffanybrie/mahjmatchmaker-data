import cv2,numpy as np
R='/home/claude/mahjmatchmaker-data/assets/racks/card/'
def flat(src,out,H=230,trim=40,gain=None):
    im=cv2.imread(src,-1).astype(np.float32); h,w=im.shape[:2]; A=im[...,3]>128; xs=np.where(A.sum(0)>h*.45)[0]; x0,x1=xs[0]+trim,xs[-1]-4
    X=np.arange(x0,x1); tp=np.array([np.argmax(A[:,x]) for x in X]); bt=np.array([h-1-np.argmax(A[::-1,x]) for x in X]); tp=np.polyval(np.polyfit(X,tp,3),X); bt=np.polyval(np.polyfit(X,bt,3),X)
    my=(tp[None]+(np.arange(H)[:,None]+.5)/H*(bt-tp)[None]).astype(np.float32); o=cv2.remap(im,np.repeat(X[None].astype(np.float32),H,0),my,cv2.INTER_CUBIC)
    o=cv2.resize(o,(1400,int(H*1400/o.shape[1])),interpolation=cv2.INTER_AREA); cv2.imwrite(out,o.clip(0,255).astype(np.uint8)); print(out,o.shape)
flat(R+'miss-mahjong-opal--brass-angled.png','opalbrass.png')
q=cv2.imread(R+'miss-mahjong-scalloped-iridescent-opal-yellow-old.png',-1).astype(np.float32); m=q[...,3]>200; cur=np.median(q[...,:3][m],0); tgt=np.array([229,235,243.])
q[...,:3]=255-(255-q[...,:3])*((255-tgt)/(255-cur)); cv2.imwrite('iriopal.png',q.clip(0,255).astype(np.uint8))
