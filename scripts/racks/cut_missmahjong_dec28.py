"""One full single rack from Miss Mahjong's straight-on photo (second listing photo: two racks, cut off by the left frame edge).
The visible part is real; the missing length is the SAME rack's plain, repeating middle continued by whole scallops (aligned, crossfaded)."""
import numpy as np, cv2, sys
from PIL import Image
def mask(im,t=16):
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(int); bg=np.median(lab[:, -60:].reshape(-1,3),0); d=np.abs(lab-bg); m=((d[...,1]+d[...,2]>t//2+2)|(d[...,0]>38)).astype('uint8')
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7))); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); return m
def scallop(h):
    im=cv2.imread(f'/tmp/mmr/{h}-1.png'); m=mask(im); n,cc,st,_=cv2.connectedComponentsWithStats(m); c=[i for i in range(1,n) if st[i,4]>60000]; c.sort(key=lambda i:st[i,1]); i=c[-1]
    x,y,w,hh,_=st[i]; M=(cc==i).astype('uint8'); cn,_=cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); M=cv2.drawContours(np.zeros_like(M),cn,-1,1,-1)
    im=im[y:y+hh,x:x+w].astype(np.float32); M=M[y:y+hh,x:x+w].astype(np.float32)
    # level the rack
    top=np.array([np.argmax(M[:,k]>0) for k in range(w)]); bot=np.array([hh-1-np.argmax(M[::-1,k]>0) for k in range(w)])
    s=np.polyfit(np.arange(20,w-30),bot[20:w-30],1)[0]; A=cv2.getRotationMatrix2D((w/2,hh/2),np.degrees(np.arctan(s)),1); im=cv2.warpAffine(im,A,(w,hh),borderMode=cv2.BORDER_REPLICATE); M=cv2.warpAffine(M,A,(w,hh))
    top=np.array([np.argmax(M[:,k]>.5) for k in range(w)]).astype(float); t=top-np.convolve(top,np.ones(201)/201,'same'); t=t[30:w-40]
    ac=[np.corrcoef(t[:-k],t[k:])[0,1] for k in range(90,260)]; per=90+int(np.argmax(ac))
    # end scallop gap: local maxima of top (deepest) nearest left
    gaps=[k for k in range(20,w-40) if top[k]==top[max(0,k-per//3):k+per//3].max()]; g0=gaps[0]
    im,M=im[:,g0:],M[:,g0:]; w=im.shape[1]
    k=max(1,int((w-300)//per)); need=int(np.ceil((hh*5.4-w)/per)); fade=per//2
    out,Mo=im,M
    while need>0:
        k=min(need,int((w-330)//per)); seg=k*per; W=out.shape[1]+seg
        o=np.zeros((hh,W,3),np.float32); mo=np.zeros((hh,W),np.float32); o[:,seg:]=out; mo[:,seg:]=Mo
        o[:,:seg]=im[:,:seg]; mo[:,:seg]=M[:,:seg]
        a=np.linspace(0,1,fade)[None,:,None]; o[:,seg:seg+fade]=im[:,seg:seg+fade]*(1-a)+out[:,:fade]*a; mo[:,seg:seg+fade]=M[:,seg:seg+fade]*(1-a[...,0])+Mo[:,:fade]*a[...,0]
        out,Mo=o,mo; need-=k
    return out,Mo,(per,k,round(max(ac),2),g0,hh,w)
def save(o,M,h):
    M=cv2.GaussianBlur(cv2.erode(M,np.ones((3,3))),(3,3),0); r=np.dstack([o[...,::-1],M*255]).clip(0,255).astype('uint8'); im=Image.fromarray(r,'RGBA'); im=im.crop(im.getbbox()); im=im.resize((1400,round(im.height*1400/im.width)),Image.LANCZOS); im.save(f'/tmp/mmr/cut/{h}.png'); return im
if __name__=='__main__':
    ims=[]
    for c in ('pistachio','peony','chartreuse','butter-yellow','bombshell-pink'):
        h=c+'-scalloped-acrylic-racks'; o,M,i=scallop(h); im=save(o,M,h); print(c,i,im.size); ims.append(im)
    im=cv2.rotate(cv2.imread('/tmp/mmr/dark-tortoise-classic-acrylic-racks-1.png'),cv2.ROTATE_90_COUNTERCLOCKWISE); m=mask(im,20); n,cc,st,_=cv2.connectedComponentsWithStats(m); c=[i for i in range(1,n) if st[i,4]>50000]; print([tuple(st[i]) for i in c])
    c.sort(key=lambda i:st[i,1]); i=c[1]; x,y,w,hh,_=st[i]; a=im[y:y+hh,x:x+w].astype(np.float32); a=a[6:-6]; 
    if x>10: pass
    e=a
    f=np.concatenate([e[:, ::-1],e],1)
    f=cv2.resize(f,(int(f.shape[0]*5.6),f.shape[0])) if f.shape[1]/f.shape[0]<5.2 else f
    ims.append(save(f,np.ones(f.shape[:2],np.float32),'dark-tortoise-classic-acrylic-racks')); print(ims[-1].size)
    S=Image.new('RGB',(1420,sum(i.height+14 for i in ims)),'white'); y=0
    for q in ims: S.paste(q,(10,y),q); y+=q.height+14
    S.save('/tmp/cutsheet.png')
