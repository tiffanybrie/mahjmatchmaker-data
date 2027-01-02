# tall cover -> the approved reel cover: thin white panel border back, FIND YOUR MATCH -> MATCH ALBUM, white code pill. Brand read from the register.
import sys,json,numpy as np,cv2,os,re
sys.path.insert(0,'/home/claude/mahjmatchmaker-data/scripts/covers'); import reel_cover_code as Q
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/mahjmatchmaker-data/assets/covers/albums/uniform-v3/'
def edges(a):
    # the white rule around the panel, measured on this cover
    L=a.astype(int).min(2); c=lambda v,lo,hi:lo+int(np.argmax(v[lo:hi])); xs=np.median(L[400:950],0); ys=np.median(L[:,200:880],1)
    e=(c(xs,74,94),c(ys,268,290),c(xs,986,1006),c(ys,1060,1084)); std=(82,276,997,1072); return e if max(abs(p-q) for p,q in zip(e,std))<=2 else (88,282,991,1068)
def cover(s):
    a=np.asarray(Image.open(R+s+'.jpg').convert('RGB')); x0,y0,x1,y1=edges(a); t=np.asarray(Image.open(f'tall/{s}.jpg').convert('RGB')).copy()
    t[y0-1+285:y1+2+285,x0-1:x1+2]=a[y0-1:y1+2,x0-1:x1+2]
    b=(330,990+285,750,1042+285); reg=t[b[1]:b[3],b[0]:b[2]].astype(int); med=np.median(reg.reshape(-1,3),0); d=np.abs(reg-med).sum(2)
    white=(reg.min(2)>150)&(d>60); rows=np.where(white[:,60:360].sum(1)>10)[0]; ty0,ty1=b[1]+rows.min(),b[1]+rows.max(); cols=np.where(white[rows.min():rows.max()+1].sum(0)>0)[0]
    # only the words in the middle: stop at a 30 px gap
    xs=sorted(cols+b[0]); mid=[x for x in xs if 400<x<680]; l=r=540; S=set(xs)
    while l>335 and any(x in S for x in range(l-30,l)): l-=1
    while r<745 and any(x in S for x in range(r+1,r+31)): r+=1
    m=np.zeros(t.shape[:2],np.uint8); m[ty0-4:ty1+5,l-4:r+5]=255; im=Image.fromarray(cv2.inpaint(t,m,7,cv2.INPAINT_TELEA)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(Q.POP,34); bb=f.getbbox('M'); Q.center(d,'MATCH ALBUM',f,(ty0+ty1)/2-(bb[1]+bb[3])/2,(251,246,238),9)
    brand=Q.REG[s]['brand']; py1=y1+285; box=(127,py1+46,953,py1+216); pc=np.median(t[ty0-12:ty0-5,l-80:l-20].reshape(-1,3),0)
    sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).rounded_rectangle((box[0],box[1]+10,box[2],box[3]+10),85,fill=110); im.paste((20,25,45),(0,0),sh.filter(ImageFilter.GaussianBlur(16))); d=ImageDraw.Draw(im); d.rounded_rectangle(box,85,fill=(255,255,255))
    k=1.0
    while sum(pc)*k>330: k*=.95
    ink=tuple(int(v*k) for v in pc); line=f'{brand.upper()} DISCOUNT CODE'
    Q.center(d,line,Q.fit(line,Q.POP,30,5,box[2]-box[0]-110),box[1]+20,ink,5); Q.center(d,'MAHJMATCH',ImageFont.truetype(Q.CAP,84),box[1]+58,ink,3)
    os.makedirs('cv',exist_ok=True); im.save(f'cv/{s}-cover.jpg',quality=96,subsampling=0); return (x0,y0,x1,y1),(l,ty0,r,ty1),brand
if __name__=='__main__':
    for s in sys.argv[1:]: print(s,cover(s))
