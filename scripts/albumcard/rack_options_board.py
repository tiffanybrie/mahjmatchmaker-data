import sys; sys.path.insert(0,'.')
from warp import warp,Q
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/mahjmatchmaker-data/assets/'
import glob,subprocess
F=lambda n,s: ImageFont.truetype(n,s)
fonts=subprocess.run("fc-list | grep -iE 'bitter|poppins' | cut -d: -f1; find /home/claude/mahjmatchmaker-data/assets/fonts -name '*.?tf'",shell=True,capture_output=True,text=True).stdout.split('\n')
def pick(*k):
    for f in fonts:
        if all(x.lower() in f.lower() for x in k): return f
    return '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B=pick('poppins','bold'); M=pick('poppins','medium'); H=pick('caprasimo')
print(B,M,H)
CW,RH=760,260
Q['cola']=(Q['cola'][0],[(100,256),(645,442),(551,682),(0,458)])
Q['emerald']=(Q['emerald'][0],[(237,481),(880,50),(1000,166),(402,655)])
def sm(k):
    w=warp(*Q[k],CW+40,RH+10); return w.crop((8,4,CW+8,RH+4))
def cut(f,part=.5,side='r'):
    im=Image.open(R+f).convert('RGBA'); im=im.crop(im.getbbox()); w,h=im.size
    nw=min(w,int(h*CW/RH)); 
    im=im.crop((w-nw,0,w,h)) if side=='r' else im.crop((0,0,nw,h))
    return im.resize((CW,int(h*CW/nw)),Image.LANCZOS)
def mais():
    im=Image.open('mm_8.51.08.png').convert('RGB').crop((380,470,905,646)); return im.resize((CW,RH),Image.LANCZOS)
def clear():
    from PIL import ImageChops
    im=Image.open(R+'racks/v98/mr/mr-crystal-clear.webp').convert('RGB'); w,h=im.size; top=int(h*.06); im=im.crop((w-int((h-top)*CW/RH),top,w,h)).resize((CW,RH),Image.LANCZOS)
    return ImageChops.multiply(im,Image.new('RGB',(CW,RH),'#f3efe8'))
# tiles
faces=[Image.open(R+'tiles/faces/sunday-blues/clean/'+n+'.png').convert('RGB') for n in('bam-5','crak-8','dot-1')]
alb=Image.open(R+'tiles/album/sunday-blues.png').convert('RGB'); back=alb.crop((172,338,232,378)).rotate(90,expand=True).resize((300,400),Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
TW,TH=100,134
def tile(im,edge):
    S=4; t=Image.new('RGBA',((TW)*S,(TH+14)*S),(0,0,0,0)); d=ImageDraw.Draw(t)
    d.rounded_rectangle((0,8*S,TW*S-1,(TH+14)*S-1),11*S,fill=edge)
    m=Image.new('L',(TW*S,TH*S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,TW*S-1,TH*S-1),11*S,fill=255)
    i=im.crop((8,6,292,394)) if im is not back else im
    t.paste(i.resize((TW*S,TH*S),Image.LANCZOS),(0,0),m); return t.resize((TW,TH+14),Image.LANCZOS)
ts=[tile(f,(24,52,80)) for f in faces]+[tile(back,(238,228,200))]*2
def cell(C,x,y,n,name,sub,rk):
    d=ImageDraw.Draw(C)
    d.ellipse((x,y,x+54,y+54),fill='#054689'); d.text((x+27,y+27),n,font=F(B,30),fill='white',anchor='mm')
    d.text((x+68,y-4),name,font=F(B,33),fill='#0b2547'); d.text((x+68,y+36),sub,font=F(M,23),fill='#4a5a70')
    ry=y+84; h=rk.size[1]
    oy=ry+(RH-h)//2
    if rk.mode=='RGBA': C.paste(rk,(x,oy),rk)
    else: C.paste(rk,(x,oy))
    bot=oy+int(h*.70); tx=x+34
    for t in ts:
        sh=Image.new('RGBA',t.size,(0,0,0,110)); sh.putalpha(t.split()[3].point(lambda v:int(v*.4))); sh2=Image.new('RGBA',C.size,(0,0,0,0)); 
        C.paste(Image.new('RGB',t.size,(0,0,0)),(tx+4,bot-TH-14+4),sh.split()[3]); C.paste(t,(tx,bot-TH-14),t); tx+=TW+8
def board(title,items,fn,n0):
    rows=(len(items)+1)//2; C=Image.new('RGB',(1640,150+rows*400),'#f3efe8'); d=ImageDraw.Draw(C)
    d.text((40,34),title,font=F(H,62),fill='#054689')
    for i,(nm,sub,rk) in enumerate(items): cell(C,40+i%2*800,150+i//2*400,str(n0+i),nm,sub,rk)
    C.save(fn,quality=93)
board('Sunday Blues: wood tones',[('Peace Love Oak','20" · the one you like',cut('racks/card/peace-love-mahjong-oak.png')),('My Fair Natural Wood','20" · warm red-brown',cut('racks/v98/mfm-natural-wood-single-holes.webp')),('Maison Mahj Dark Wood','"Extra long" · length not on their page',mais()),('Peace Love Burl','20" · acrylic with a wood look',cut('racks/card/peace-love-mahjong-acrylic-burl.png'))],'/home/claude/rack-options-1-woods.jpg',1)
board('Sunday Blues: ivory and clear',[('Mahjong Register Ivory Oyster','20" scalloped · sold out right now',cut('racks/v96c/register-ivory-oyster.webp')),('Mahjong Register White Opal','20" scalloped',cut('racks/v119/mr-white-opal.webp')),('Peace Love White','20" · painted wood',cut('racks/card/peace-love-mahjong-white.png')),('Mahjong Register Crystal Clear','20" acrylic',clear())],'/home/claude/rack-options-2-ivory-clear.jpg',5)
board("Sunday Mahjong's own racks",[('Sunday Cola','Deep brown, see-through',sm('cola')),('Blonde Tortoise','Cream and brown',sm('blonde')),('Tortoise','Orange and brown',sm('tort')),('Georgia','Red-orange brown',sm('georgia')),('Cherry Cola','Deep red, see-through',sm('cherry')),('Sunday Emerald','Dark green · glossy, photo has glare',sm('emerald')),('Candy Blue','Bright light blue',sm('candy'))],'/home/claude/rack-options-3-sunday.jpg',9)
