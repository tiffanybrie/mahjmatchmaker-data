import cv2,numpy as np,sys
src=open('make.py').read(); exec(src[:src.index('def backs')])   # back, rmask, put, face (same depth curve)
W0,H0=1200,1500; S=1; W,H=W0,H0
def grid(bg,names,x0,y0,cw,ch,g=5):
    for r,row in enumerate(names):
        for c,n in enumerate(row): put(bg,back if n=='BACK' else face(n),x0+c*cw,y0+r*ch,cw-g,ch-g,16)
# Deco style: numbers 1 and 2 of each suit + jokers on the left, backs on the right
bg=np.ones((H,W,3))*np.array([128,104,84.]); ch=379; cw=262
grid(bg,[['dot-1','dot-2'],['bam-1','bam-2'],['crak-1','crak-2'],['joker-lady-2','flower-hydrangea-1']],-2,-5,290,ch)
grid(bg,[['BACK']*3]*4,582,-5,290,ch); cv2.imwrite('cb1.png',bg)
# 1 to 4 across, three suits, one colourful extra at the end of each row, backs below
bg=np.ones((H,W,3))*np.array([128,104,84.]); cw=241; ch=334
grid(bg,[['dot-1','dot-2','dot-3','dot-4','flower-hydrangea-1'],['bam-1','bam-2','bam-3','bam-4','dragon-green'],['crak-1','crak-2','crak-3','crak-4','joker-lady-2'],['BACK']*5,['BACK']*5],0,0,cw,ch); cv2.imwrite('cb2.png',bg)
# Tortoise: Miss Mahjong's own block photo on top, real backs side by side below
im=cv2.imread('/home/claude/mahjmatchmaker-data/assets/launches/miss-mahjong-miss-darling-tortoise/02.png'); b=cv2.imread('/home/claude/md/bg.jpg')
for name,x0,y0,w in(('t1',50,352,860),('t2',560,352,890)):
    h=int(w*930/1200); c=cv2.resize(im[y0+620-h+6:y0+626,x0:x0+w],(1200,930),interpolation=cv2.INTER_CUBIC)
    c=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),1.6),-.35,0)
    k=1200/(226*4); bb=cv2.resize(b[229:229+432],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)[:, :]
    o=np.zeros((1500,1200,3),np.uint8); o[:930]=c; x=int(25*k)+0; x=int(201*k); o[930:]=bb[:570,x:x+1200] if bb.shape[1]>=x+1200 else bb[:570,:1200]; cv2.imwrite(name+'.png',o)
s=np.hstack([cv2.resize(cv2.imread(n+'.png'),(560,700)) for n in('cb1','cb2','t1','t2')]); cv2.imwrite('sp.jpg',s)
