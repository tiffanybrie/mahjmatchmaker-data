import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/wt/'
wheel=Image.open(R+'assets/brand/rainbow-dec11/tile-wheel-a-360.png').convert('RGBA')
fh=Image.open(R+'assets/social/elements/flame-heart-icon.png').convert('RGBA')
# sample 12 colours clockwise from top
COL=[]
for i in range(12):
    a=math.radians(-90+30*i); x=180+148*math.cos(a); y=180+148*math.sin(a); COL.append(wheel.getpixel((int(x),int(y)))[:3])
NAVY=(8,42,87); CREAM=(251,247,241); PINK=(246,112,146); S=2; N=1024*S
def rr(d,box,r,fill): d.rounded_rectangle(box,radius=r,fill=fill)
def flame(sz,navy=True):
    f=fh.resize((int(sz*fh.width/fh.height),sz),Image.LANCZOS); return f
def tile(w,h,layers=((246,112,146),(70,150,120)),face=CREAM,fl=0.62,shadow=True):
    pad=60*S; im=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); d=ImageDraw.Draw(im); r=int(w*0.14)
    if shadow:
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((pad+10*S,pad+26*S,pad+w+10*S,pad+h+26*S),radius=r,fill=(0,0,0,70)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(14*S))); d=ImageDraw.Draw(im)
    n=len(layers); step=int(9*S if n<=3 else 11*S)
    for i,c in enumerate(reversed(layers)):
        o=(n-i)*step; rr(d,(pad+o*0.5,pad+o,pad+w+o*0.5,pad+h+o),r,c)
    rr(d,(pad,pad,pad+w,pad+h),r,face)
    f=flame(int(h*fl)); im.alpha_composite(f,(pad+(w-f.width)//2,pad+(h-f.height)//2+int(h*0.01)))
    return im,pad
def ring(im,cx,cy,rad,tw,th,cols=COL):
    for i,c in enumerate(cols):
        a=-90+30*i; t=Image.new('RGBA',(tw*3,th*3),(0,0,0,0)); d=ImageDraw.Draw(t)
        lc=tuple(int(v+(255-v)*0.45) for v in c)
        rr(d,(tw+6*S,th+8*S,2*tw+6*S,2*th+8*S),int(tw*0.24),lc); rr(d,(tw,th,2*tw,2*th),int(tw*0.24),c)
        t=t.rotate(-(a+90),resample=Image.BICUBIC); x=cx+rad*math.cos(math.radians(a)); y=cy+rad*math.sin(math.radians(a)); im.alpha_composite(t,(int(x-t.width/2),int(y-t.height/2)))
def base(bg): return Image.new('RGBA',(N,N),bg+(255,))
def wedges(im,cx,cy,rad,cols=COL,rot=-105):
    d=ImageDraw.Draw(im)
    for i,c in enumerate(cols): d.pieslice((cx-rad,cy-rad,cx+rad,cy+rad),rot+30*i,rot+30*(i+1)+0.6,fill=c)
out={}
# 1 tile on navy (the draft she liked)
im=base(NAVY); t,p=tile(470*S,620*S); im.alpha_composite(t,((N-t.width)//2,(N-t.height)//2-6*S)); out['1 Tile on navy']=im
# 2 tile inside the tile wheel, white
im=base((255,255,255)); ring(im,N//2,N//2,372*S,150*S,168*S); t,p=tile(300*S,396*S,fl=0.66); im.alpha_composite(t,((N-t.width)//2,(N-t.height)//2-4*S)); out['2 Tile inside the colour wheel']=im
# 3 tile wheel mark alone (brand wheel), white
im=base((255,255,255)); ring(im,N//2,N//2,352*S,170*S,190*S); f=flame(430*S); im.alpha_composite(f,((N-f.width)//2,(N-f.height)//2+6*S)); out['3 Colour wheel + flame heart']=im
# 4 rainbow-layer tile on white
RB=[COL[0],COL[2],COL[4],COL[6],COL[8],COL[10]]
im=base((255,255,255)); t,p=tile(440*S,570*S,layers=RB,fl=0.62); im.alpha_composite(t,((N-t.width)//2-16*S,(N-t.height)//2-34*S)); out['4 Tile with rainbow layers']=im
# 5 tile on full colour wheel
im=base((255,255,255)); wedges(im,N//2,N//2,int(N*0.75)); t,p=tile(490*S,650*S); im.alpha_composite(t,((N-t.width)//2,(N-t.height)//2-8*S)); out['5 Tile on the full wheel']=im
# 6 tile on navy with wheel ring
im=base(NAVY); ring(im,N//2,N//2,378*S,140*S,156*S); t,p=tile(300*S,396*S,fl=0.66); im.alpha_composite(t,((N-t.width)//2,(N-t.height)//2-4*S)); out['6 Tile inside the wheel, navy']=im
names=list(out)
for k in names: out[k]=out[k].resize((1024,1024),Image.LANCZOS).convert('RGB'); out[k].save(f'/home/claude/hqsplit/icons/option-{k[0]}.png')
# sheet: each at large (rounded) + 120px home-screen size
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22); fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
def rounded(im,sz):
    im=im.resize((sz,sz),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(sz*4,sz*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz*4,sz*4),radius=int(sz*4*0.225),fill=255); im.putalpha(m.resize((sz,sz),Image.LANCZOS)); return im
BG=(232,236,243); W=560; sh=Image.new('RGB',(3*W,2*480+100),BG); d=ImageDraw.Draw(sh); d.text((30,24),'Find Your Mat-ch app icon: options (big, and at home-screen size)',font=fb,fill=NAVY)
for n,k in enumerate(names):
    x=(n%3)*W; y=90+(n//3)*480; big=rounded(out[k],360); sh.paste(big,(x+40,y+20),big); sm=rounded(out[k],120); sh.paste(sm,(x+420,y+260),sm); d.text((x+40,y+400),k,font=f,fill=NAVY)
sh.save('/home/claude/hqsplit/app-icon-options-dec20.jpg',quality=90)
