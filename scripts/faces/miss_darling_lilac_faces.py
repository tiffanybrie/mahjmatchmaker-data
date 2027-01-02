import cv2,numpy as np,os
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,label,find_objects
from lcut import T,O,P
R='/home/claude/mahjmatchmaker-data/'; OUT=R+'assets/tiles/faces/miss-darling-lilac/clean/'; os.makedirs(OUT,exist_ok=True)
W,H=660,960; PW=np.array([252,252,253.])
def warp(k):
    n,q=T[k]; q=np.float32([((x-O[n][0])*2,(y-O[n][1])*2) for x,y in q]); M=cv2.getPerspectiveTransform(q,np.float32([(0,0),(W,0),(W,H),(0,H)]))
    return cv2.cvtColor(cv2.warpPerspective(P[n],M,(W,H),flags=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB).astype(float)
def finish(t):
    yy,xx=np.mgrid[0:H,0:W]; ed=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); t=t-(np.clip(1-ed/16,0,1)**2)[...,None]*np.array([30,26,14])
    al=Image.new('L',(W*3,H*3),0); ImageDraw.Draw(al).rounded_rectangle((0,0,W*3-1,H*3-1),radius=200,fill=255); al=al.resize((W,H),Image.LANCZOS)
    q=Image.fromarray(np.clip(t,0,255).astype('uint8')).convert('RGBA'); q.putalpha(al); o=Image.new('RGBA',(720,960),(255,255,255,0)); o.paste(q,(30,0)); return o
yy,xx=np.mgrid[0:H,0:W]; e=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); names=[]
for k in T:
    if k.startswith('back'): continue
    a=warp(k); sat=a.max(2)-a.min(2); lum=a.mean(2); m=((sat<20)&(lum>205)&(e>14)).astype(float); w=gaussian_filter(m,45)+1e-4
    bg=np.stack([gaussian_filter(a[...,i]*m,45)/w for i in range(3)],-1); a=np.clip(a/np.maximum(bg,195)*PW,0,255)
    sat=a.max(2)-a.min(2); lum=a.mean(2); ink=np.clip((np.maximum(sat-9,(238-lum)*.9))/16,0,1)
    L,_=label(ink>.3,np.ones((3,3)))
    for i,s in enumerate(find_objects(L),1):
        c=(L[s]==i); ee=e[s][c]
        if ee.min()<12 and np.median(ee)<34 or c.sum()<30: ink[s][c]=0          # rim lines and dust
    ink[e<15]=0; ink=np.maximum(ink,0); ink=gaussian_filter(ink,.8)[...,None]; t=PW*(1-ink)+a*ink
    finish(t).save(OUT+k+'.png'); names.append(k)
S=Image.new('RGB',(9*165,3*225),(150,150,160))
for i,k in enumerate(names): t=Image.open(OUT+k+'.png').resize((160,214),Image.LANCZOS); S.paste(t,(i%9*165,i//9*225),t)
# back: lilac measured between stitches, stitches kept
b=warp('back-a'); lil=np.median(b[200:800,92:118].reshape(-1,3),0); print('lilac',lil)
s=np.clip((b.min(2)-lil.min()-14)/32,0,1)
L,_=label(s>.3,np.ones((3,3)))
s[e<30]=0; s=gaussian_filter(s,.7); g=np.linspace(1.025,.975,H)[:,None,None]; t=np.ones((H,W,3))*lil*g; t=t*(1-s[...,None])+np.array([248,246,250.])*s[...,None]
bk=finish(t); bk.save(OUT+'../back.png'); B=bk.resize((160,214),Image.LANCZOS); S.paste(B,(0,450),B) if len(names)<=18 else None
S.save('lfaces.png')
rows=[['dot-1','dot-3','dot-5','soap','flower-hydrangea'],['bam-1','bam-4','bam-7','bam-9','flower-tulip-vase'],['crak-1','crak-4','crak-6','crak-8','joker-lady']]
C=Image.open(R+'assets/tiles/album/miss-darling-cameo-blue.jpg'); print(C.size)
im=Image.new('RGB',(1200,1500),(112,92,140)); cw,ch=241,334
for r in range(5):
    for c in range(5):
        t=(Image.open(OUT+rows[r][c]+'.png') if r<3 else bk).crop((30,0,690,960)).resize((cw-6,ch-6),Image.LANCZOS); im.paste(t,(c*cw,r*ch),t)
im.save(R+'assets/tiles/album/miss-darling-lilac.jpg',quality=94); im.resize((800,1000)).save('ltile.jpg')
