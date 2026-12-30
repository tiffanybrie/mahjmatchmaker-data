import json,subprocess,sys,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1350,30; A='/home/claude/outbox/dz/a/'; B='/home/claude/outbox/dz/bm/'
L=[x for x in json.load(open(B+'list.json')) if 'NOIMG' not in x[4]]
order=[x[4] for x in L]; random.Random(11).shuffle(order)
# never two near-identical neighbours (Soirée / Soirée Scalloped, Plumage / Plumage II): fixed seed checked by eye on the contact sheet
order=order+order[:2]; COLS=4; N=13; S=256; G=14; P=S+G; LEN=N*P; V=6; NF=LEN//V
strips=[]
for c in range(COLS):
    st=Image.new('RGB',(S,LEN*2),'white')
    for i,f in enumerate(order[c*N:(c+1)*N]):
        im=Image.open(B+f).convert('RGB').resize((S,S),Image.LANCZOS)
        m=Image.new('L',(S,S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,S-1,S-1),10,fill=255)
        for k in (0,1): st.paste(im,(0,i*P+k*LEN),m)
    strips.append(st)
X0=(W-(COLS*S+(COLS-1)*G))//2
F=lambda n,s:ImageFont.truetype(n,s)
def plate():
    pw,ph=820,400; im=Image.new('RGBA',(W,H),(0,0,0,0)); x,y=(W-pw)//2,(H-ph)//2
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rectangle((x+4,y+14,x+pw+4,y+ph+14),fill=120); sh=sh.filter(ImageFilter.GaussianBlur(26))
    im.paste((40,50,80,255),(0,0),sh); d=ImageDraw.Draw(im); d.rectangle((x,y,x+pw,y+ph),fill='white')
    fr=Image.open(A+'frame-rainbow2.png').resize((pw-30,ph-30),Image.LANCZOS); im.alpha_composite(fr,(x+15,y+15))
    ink=(31,42,68)
    def c(t,f,yy):
        l,_,r,_=d.textbbox((0,0),t,font=f); d.text(((W-(r-l))/2-l,yy),t,font=f,fill=ink)
    c(sys.argv[2] if len(sys.argv)>2 else 'so many beautiful',F('/home/claude/mahjmatchmaker-data/assets/fonts/PlayfairDisplay-BoldItalic.ttf',70),y+78)
    c(sys.argv[3] if len(sys.argv)>3 else 'Britt Mills mats',F('/home/claude/mahjmatchmaker-data/assets/fonts/CaprasimoMM.ttf',86),y+184)
    return im
PL=plate()
def frame(i):
    im=Image.new('RGB',(W,H),'white'); off=(i*V)%LEN
    for c,st in enumerate(strips):
        o=off if c%2==0 else (LEN-off)%LEN
        im.paste(st.crop((0,o,S,o+H)),(X0+c*P,0))
    im.paste(PL,(0,0),PL); return im
if sys.argv[1]=='still': frame(40).save('r3/3 mats still.png'); print('still',NF)
else:
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','format=yuv420p','-c:v','libx264','-profile:v','high','-preset','slow','-crf','16','-movflags','+faststart','-an',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(NF): ff.stdin.write(frame(i).tobytes())
    ff.stdin.close(); ff.wait(); print('frames',NF,NF/30)
