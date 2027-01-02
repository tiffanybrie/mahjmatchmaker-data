import cv2,numpy as np
from tall import sr,compose,R
def sq(s,x0=None):
    a=cv2.imread(R+f'covers/albums/uniform-v3/{s}.jpg'); b=cv2.imread(R+f'tiles/album/{s}.jpg'); h,w=b.shape[:2]; cw=int(h*1080/1920)+2; x=(w-cw)//2 if x0 is None else x0
    c=b[:,x:x+cw]; big=sr(c); big=cv2.resize(big,(1080,1920),interpolation=cv2.INTER_AREA if big.shape[0]>1920 else cv2.INTER_CUBIC); g=cv2.GaussianBlur(big,(0,0),1.6); big=cv2.addWeighted(big,1.45,g,-.45,0)
    cv2.imwrite(f'tall/{s}.jpg',compose(a,big),[1,96])
sq('glow-wild'); sq('birdie')
s='malachite'; a=cv2.imread(R+f'covers/albums/uniform-v3/{s}.jpg').astype(float); out=np.zeros((1920,1080,3)); out[285:1635]=a
def ext(st,h,top): # real tile backs from the cover, slightly enlarged, no stretch in one direction only
    k=h/st.shape[0]; z=cv2.resize(st,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); x=(z.shape[1]-1080)//2; return z[:h,x:x+1080]
out[:285]=ext(a[1080:1350],285,1); out[1635:]=ext(a[8:270],285,0)
for y in (285,1635):
    for k in range(-14,15): out[y+k]*=1-.82*np.exp(-(k/6.)**2)
    for k in range(6,16): out[y+k]=out[y+k]+np.array([38,48,40])*np.exp(-((k-10)/3.)**2)*.5
    out[y-22:y+22]=cv2.GaussianBlur(out[y-22:y+22],(0,0),1.6)
cv2.imwrite(f'tall/{s}.jpg',out.clip(0,255).astype(np.uint8),[1,96])
