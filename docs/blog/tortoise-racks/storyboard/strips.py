from PIL import Image, ImageEnhance
import numpy as np
R='/home/claude/rg/'; C='/home/claude/mahjmatchmaker-data/assets/racks/card/'; W='/home/claude/wms/rk/fin/'; S='src/'
def bb(im): im=im.convert('RGBA'); return im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
def sv(n,im,w=1400): im=bb(im); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); im.save(f'b/r/{n}.webp',quality=86); print(n,im.size)
sv('mm',Image.open(C+'middle--main-hawksbill-heritage-tortoise.png')); sv('mfm',Image.open(R+'s/myfair.png')); sv('sunc',Image.open(R+'new/stort.png')); sv('sunl',Image.open(R+'new/sblonde.png').rotate(180))
sv('miss',Image.open(C+'miss-mahjong-dark-tortoise-classic.png')); sv('vir',Image.open(R+'s/virorange.png')); sv('omm',Image.open(C+'oh-my-mahjong-tortoise-shell.png')); sv('mood',Image.open(R+'new/mahjmood.png')); sv('bam',Image.open(C+'bam-bird-boutique-lucite-tortoise.png'))
for k,n in(('wmc','Classic Tortoise'),('wma','Amber Tortoise'),('wmb','Blonde Tortoise')): sv(k,Image.open(W+n+'.png'))
# Mahj Tile Haus: their own photo, watermark left on (private stand-in)
a=Image.open(S+'mth1.img').convert('RGB'); a.crop((0,690,1410,1250)).save('mth_look.png')
h=Image.open(S+'house1.img').convert('RGB'); h.crop((90,860,1010,1130)).save('house_look.png')
t=Image.open(S+'tdt9.img').convert('RGB'); t.save('tdt_look.png')
x=Image.open(S+'mfma.img').convert('RGBA'); x.crop((0,300,1600,900)).save('app_look.png')
im=Image.new('RGB',(1500,1300),'white'); y=0
for f in('mth_look.png','house_look.png','app_look.png'): a=Image.open(f).convert('RGB'); a.thumbnail((740,420)); im.paste(a,(0,y)); y+=430
a=Image.open('tdt_look.png'); a.thumbnail((740,740)); im.paste(a,(750,0)); im.save('look.jpg')
