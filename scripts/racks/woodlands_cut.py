import cv2,numpy as np,os
os.makedirs('cut',exist_ok=True)
I={n:cv2.imread(n+'.jpg') for n in('s0','s12','s14','c0','f0','t0')}
k=2.4; s0=cv2.rotate(I['s0'],cv2.ROTATE_180); r=lambda a,b,x1,x2:(int(2400-b*k),int(2400-a*k),int(2400-x2*k),int(2400-x1*k))
B={'Clear':('s0',r(8,133,118,945)),'Hot Pink':('s0',r(262,388,124,939)),'Lavender':('s0',r(388,514,124,935)),'Spruce':('s0',r(513,636,126,930)),'Turquoise':('s0',r(636,760,128,925)),'Lime Green':('s0',r(760,881,131,922)),
'Orange':('s14',(872,1470,0,1724)),'Olive Green':('s14',(1462,2012,0,1690)),'B':('s14',(262,895,0,1724)),
'A':('s12r',None),'Cobalt':('s12r',None),'Jade':('s12r',None),
'Clear Green':('c0',(1335,2075,0,2035)),'Clear Brown':('c0',(170,632,0,2040)),'Clear Blue':('c0',(2065,2413,0,2035)),
'Opalescent':('f0',(228,620,0,1085)),'Frosted Cornflower Blue':('f0',(678,1046,0,1085)),
'Amber Tortoise':('t0',(85,287,0,668)),'Classic Tortoise':('t0',(304,502,0,664)),'Blonde Tortoise':('t0',(530,738,0,664))}
s12=I['s12'][560:3200]; s12r=cv2.rotate(s12,cv2.ROTATE_90_CLOCKWISE)  # left edge -> top, top -> right
sub={'A':(476,950),'Cobalt':(944,1416),'Jade':(1410,1872)}
H=230
for n,(src,b) in B.items():
    if src=='s12r': y0,y1=sub[n]; im=s12r[y0:y1]
    else: y0,y1,x0,x1=b; im=(s0 if src=='s0' else I[src])[y0:y1,x0:x1]
    w=int(im.shape[0]*3.5); im=im[:,max(0,im.shape[1]-w):]
    im=cv2.resize(im,(int(im.shape[1]*H/im.shape[0]),H),interpolation=cv2.INTER_AREA)
    m=np.full(im.shape[:2],cv2.GC_PR_FGD,np.uint8); m[int(H*.14):int(H*.94),:-26]=cv2.GC_FGD; m[:int(H*.035)]=cv2.GC_PR_BGD
    if n not in('Clear','Clear Green','Clear Blue','Clear Brown'):
        try:
            cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
        except cv2.error: a=np.full(im.shape[:2],255,np.uint8)
    else: a=np.full(im.shape[:2],255,np.uint8)
    a=cv2.GaussianBlur(a,(3,3),0); cv2.imwrite(f'cut/{n}.png',np.dstack([im,a]))
from PIL import Image,ImageDraw
L=list(B); s=Image.new('RGB',(4*560,5*270),'white'); d=ImageDraw.Draw(s)
for i,n in enumerate(L):
    im=Image.open(f'cut/{n}.png'); im.thumbnail((545,230)); s.paste(im,(i%4*560,i//4*270),im); d.text((i%4*560+5,i//4*270+235),n,fill='black',font_size=26)
s.save('cut.jpg')
