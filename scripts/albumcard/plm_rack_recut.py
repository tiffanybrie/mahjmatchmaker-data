import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as N
im=Image.open('racks.jpg'); print('icc',bool(im.info.get('icc_profile'))); 
from PIL import ImageCms; import io
pr=im.info.get('icc_profile'); print(ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(pr))).strip())
im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(pr)),ImageCms.createProfile('sRGB'),outputMode='RGB'); A=np.asarray(im).astype(float); k=3911/1400
B={'chartreuse':(56,138),'dark-green':(137,219),'aqua':(218,301),'french-blue':(301,386),'red':(1133,1236),'cobalt':(1247,1356)}
def hsv(a):
    mx=a.max(2);mn=a.min(2);d=mx-mn+1e-6;r,g,b=a[...,0],a[...,1],a[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    return h,(mx-mn)/(mx+1e-6),mx
out={}
for n,(y0,y1) in B.items():
    a=A[int(y0*k):int(y1*k),int(320*k):int(1080*k)]; h,s,v=hsv(a)
    if n=='chartreuse': m=(h>48)&(h<76)&(s>.22)&(v>120)
    elif n=='dark-green': m=((h>90)&(h<175)&(v<150)&(s>.12))|(v<90)
    elif n=='aqua': m=(h>155)&(h<185)&(s>.3)
    elif n=='french-blue': m=(h>195)&(h<225)&(s>.13)&(v>110)
    elif n=='red': m=(s>.55)|(v<110)
    else: m=(h>195)&(h<240)&(s>.5)
    m=N.binary_closing(np.pad(m,12),iterations=7)[12:-12,12:-12]; l,c=N.label(m); m=l==1+np.argmax(N.sum(m,l,range(1,c+1))); m=N.binary_fill_holes(m); m=N.binary_opening(m,iterations=5); m=N.binary_erosion(m,iterations=2)
    H,W=m.shape; xs=np.where(m.sum(0)>40)[0]; c=xs[int(len(xs)*.06):int(len(xs)*.94)]; t=np.array([np.argmax(m[:,x]) for x in c]); b=np.array([H-1-np.argmax(m[::-1,x]) for x in c]); yy=np.arange(H)[:,None]
    def fit(v):
        keep=np.ones(len(c),bool)
        for _ in range(4):
            p=np.polyfit(c[keep],v[keep],2); e=v-np.polyval(p,c); keep=np.abs(e)<max(2,1.5*np.std(e[keep]))
        return np.polyval(p,np.arange(W))
    ft,fb=fit(t),fit(b); R=np.zeros_like(m); R[:,c[0]:c[-1]]=1; m=np.where(R,(yy>=ft+1)&(yy<=fb-2),m&(yy>=ft)&(yy<=fb-1))
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1))
    r=Image.fromarray(a.astype('uint8')).convert('RGBA'); r.putalpha(al); r=r.crop(al.point(lambda q:255 if q>20 else 0).getbbox())
    r=r.resize((1400,round(r.height*1400/r.width)),Image.LANCZOS); r.save(f'{n}.png'); q=np.asarray(r); px=q[q[...,3]>250][:,:3]; print(n,r.size,'median',np.median(px,0))
    out[n]=r
old=Image.open('/home/claude/mahjmatchmaker-data/assets/racks/card/peace-love-mahjong-chartreuse.png').convert('RGBA')
C=Image.new('RGB',(1500,1900),'white'); y=20
from PIL import ImageDraw; d=ImageDraw.Draw(C)
d.rectangle((0,1300,1500,1900),fill='#14284b')
for n,r in [('OLD',old)]+list(out.items())+[('ch2',out['chartreuse']),('gr2',out['dark-green']),('fb2',out['french-blue'])]:
    r=r.resize((1400,round(r.height*1400/r.width))); C.paste(r,(50,y),r); y+=r.height+18
C.save('s.jpg'); print(y)
