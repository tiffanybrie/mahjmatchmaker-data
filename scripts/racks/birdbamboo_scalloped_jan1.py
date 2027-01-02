import numpy as np, json, sys
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
a=Image.open('p8.png').convert('RGBA'); w=np.asarray(a).astype(float)[:200]
sat=(w[...,:3].max(2)-w[...,:3].min(2)); m=(sat>40)&(w[...,3]>100)
lab,n=ndi.label(m); k=1+int(np.argmax(ndi.sum(m,lab,range(1,n+1)))); m=ndi.binary_fill_holes(lab==k)
ys,xs=np.where(m); print(xs.min(),xs.max(),ys.min(),ys.max())
x0,x1,y0,y1=xs.min()-3,xs.max()+4,max(ys.min()-3,0),ys.max()+4
soft=np.clip(sat/130,0,1)*ndi.binary_dilation(m,iterations=1); soft=np.where(ndi.binary_erosion(m,iterations=2),1,soft)
rgb=w[...,:3]; c=rgb[y0:y1,x0:x1]; al=soft[y0:y1,x0:x1]
S=2
img=Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype('uint8'),'RGBA'); img.save('blank_src.png')
big=img.resize((img.width*S,img.height*S),Image.LANCZOS); A=np.asarray(big).astype(float)
lum=(A[...,:3]@[.299,.587,.114]); al=A[...,3]/255
inside=al>.9; ref=np.percentile(lum[inside],62); print('size',big.size,'ref',ref)
ratio=lum/ref
# faint brushed wood grain under paint
rng=np.random.default_rng(4); g=ndi.gaussian_filter(rng.normal(size=ratio.shape),(0.8,60)); g/=g.std()
np.savez('blank.npz',ratio=ratio,al=al,g=g)
def paint(hexc):
    t=np.array([int(hexc[i:i+2],16) for i in (1,3,5)])/255.; L=t@[.299,.587,.114]
    r=ratio.copy()
    lo=np.where(r<1,1-(1-r)*(.46 if L>.75 else .85 if L>.35 else .95),1+(r-1)*(.35 if L>.75 else .8 if L>.35 else 1.1))
    if L<.25: lo=1+(lo-1)*1.0
    sh=lo*(1+g*(.006 if L>.5 else .016))
    c=np.clip(sh,.02,1)[...,None]; o=t*c**(.75+1.5*(1-t) if L>.55 else 1.0)
    if L>.75: o=o*(1-np.clip(1-sh,0,1)[...,None]*np.array([-.28,.02,.10]))
    hi=np.clip(sh-1,0,1)[...,None]; o=o+(1-o)*hi*(.55 if L>.35 else .30)
    if L<.35:  # dark paint still catches light on the top edges
        e=np.clip(ratio-1.05,0,.5)[...,None]; o=o+e*.35*(1-o)
    return Image.fromarray((np.dstack([o,al]).clip(0,1)*255).astype('uint8'),'RGBA')
if __name__=='__main__':
    H={x['name']:x['hex'] for x in json.load(open('/home/claude/mahjmatchmaker-data/builder/bbracks.json'))}
    sys.path[:0]=['/home/claude/mahjmatchmaker-data/scripts/albumcard','/home/claude/mahjmatchmaker-data/builder','/home/claude/mahjmatchmaker-data/scripts']
    import os; os.chdir('/home/claude/mahjmatchmaker-data'); import racks as RK
    from PIL import ImageDraw, ImageFont
    import glob
    fp=[f for f in glob.glob('/home/claude/**/Poppins-SemiBold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Poppins-SemiBold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)][0]
    F=ImageFont.truetype(fp,26); F2=ImageFont.truetype(fp,34)
    names=['French Blue','Dark Blue','Cream','Ballet Pink','Forest Green','Lavender']
    im=Image.new('RGB',(1500,1830),'white'); d=ImageDraw.Draw(im)
    def put(p,cx,y,W): p=p.convert('RGBA'); p=p.crop(p.getbbox()); p=p.resize((W,int(p.height*W/p.width)),Image.LANCZOS); im.paste(p,(cx-W//2,y),p); return p.height
    def lab(t,cx,y,f=F,c=(27,69,130)): d.text((cx-d.textlength(t,font=f)/2,y),t,font=f,fill=c)
    lab('Bird & Bamboo now',380,24,F2); lab('New sample',1120,24,F2); y=100
    for n in names:
        put(RK.bb(n),380,y+8,660); put(paint(RK.BBHEX[n]),1120,y,660); lab(n,750,y+128); y+=215
    d.line((60,y,1440,y),fill=(210,216,226),width=2); lab('For comparison: Mahjong Register Navy, and new Bird & Bamboo Dark Blue',750,y+22); y+=85
    put(Image.open('assets/racks/card/mahjong-register-navy-solid-wood.png'),380,y,660); put(paint(RK.BBHEX['Dark Blue']),1120,y+2,660)
    im.crop((0,0,1500,y+140)).save('/home/claude/bbr/Bird and Bamboo rack sample.png')
