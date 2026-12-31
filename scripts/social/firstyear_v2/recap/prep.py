import json,glob,os,random,sys
from PIL import Image
sys.path.insert(0,'/home/claude/mahjmatchmaker-data/scripts/social/phone'); import iphone_white as ip
R='/home/claude/mahjmatchmaker-data/assets/'; O='a/'
o=json.load(open('/home/claude/w/still/order.json'))
for k,p in o.items(): Image.open(p).convert('RGB').resize((800,1000),Image.LANCZOS).save(O+f'c-{k}.jpg',quality=93)
H=['dear-santa','holly-jolly-red','holly-jolly-pink','nutcracker-ballet','tinselle-emerald','rackin-rudolph','nivalee-blue','cmc-apres-ski','tinselle-ruby','holly-jolly-green','december-1994','mahj-pit-merry-merry']
for h in H:
    im=Image.open(R+f'covers/holiday/{h}.jpg').convert('RGB'); print(h,im.size,end=' ')
    w,hh=im.size; t=min(w,int(hh*.8)); im=im.crop(((w-t)//2,(hh-int(t*1.25))//2,(w-t)//2+t,(hh-int(t*1.25))//2+int(t*1.25))); im.resize((800,1000),Image.LANCZOS).save(O+f'h-{h}.jpg',quality=93)
random.seed(4); P={}
for s in('deco-mulberry','deco-lagoon','deco-indigo','year-of-the-goat','oasis','beaumont'):
    fs=[f for f in sorted(glob.glob(R+f'cards/{s}/*.jpg')) if not any(x in f for x in('holiday','christmas','peppermint','clara','santa','merry','snow','winter','noel','hanukkah','cover','guide','color','nutcracker','tigre','plaid-tid','candy','joy'))]; random.shuffle(fs); P[s]=fs
seq=[]
for i in range(6):
    for s in('deco-mulberry','oasis','deco-indigo','beaumont','deco-lagoon','year-of-the-goat'): seq.append(P[s][i])
for i,f in enumerate(seq): Image.open(f).convert('RGB').resize((480,600),Image.LANCZOS).save(O+f'm-{i:02d}.jpg',quality=92)
T=sorted(glob.glob(R+'hub/build-2026-11-07/trim/*.png')); L=[t for t in T if os.path.basename(t) not in('06.png','36.png')]
B=R+'brand/partner-logos/'; L+=[B+x for x in('averill-mahjong.png','bird-bam-tiles.webp','brewtifully.png','mah-jongg-maven.png','mahjong-by-si.png','sweet-jojo-mahjong.png','lemondrop-mahjong-co.webp')]
n=0
for f in L:
    im=Image.open(f).convert('RGBA'); bb=im.getbbox(); im=im.crop(bb); im.thumbnail((420,220),Image.LANCZOS); im.save(O+f'l-{n:02d}.png'); n+=1
print('logos',n)
Image.new('RGB',(1170,2532),'white').save('/tmp/blank.png'); ip.phone('/tmp/blank.png',O+'phone.png')
import shutil
for a,b in(('brand/fym-lockup/find-your-mat-ch-lockup.png','fym.png'),('social/mat-maker/logo-main-no-tagline.png','logo.png'),('fonts/CaprasimoMM.ttf','cap.ttf'),('fonts/PlayfairDisplay-BoldItalic.ttf','pf.ttf')): shutil.copy(R+a,O+b)
