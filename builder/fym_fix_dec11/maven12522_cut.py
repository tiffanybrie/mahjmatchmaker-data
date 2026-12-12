"""FYM 1.25.22 (Dec 11 2026): Mah Jongg Maven tile photos + real Table-view back patches. Sources = gallery images from the WooCommerce Store API (mahjonggmaven.com/wp-json/wc/store/v1/products/<id>) saved in assets/tiles/maven22/src/<slug>_<image index>.jpg.
PHOTO: piles (frame-filling, faces + backs) where the pile colour matches the set (Deep Sky Blue, Light Blue Sparkle, Royal Blue); otherwise the best listing photo cropped tight so the tiles fill ~83% of the frame. Colour never touched."""
import json,sys,numpy as np
from PIL import Image,ImageFilter
from skimage.color import rgb2lab
from scipy import ndimage as ndi
import os
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
IMG=REPO+'assets/tiles/maven22/src/'
# photo source per slug: (image index, mode) mode='tight' or ('box',x0,y0,x1,y1) square box on pile
PHOTO={
'maven-teal-blue':(0,'tight'),'maven-turquoise':(0,'tight'),'maven-black':(0,('bbox',380,225,900,545)),'maven-lavender':(0,'tight'),'maven-light-pink':(0,'tight'),
'maven-mauve':(0,'tight'),'maven-dark-pink':(0,'tight'),'maven-butterscotch-yellow':(0,'tight'),'maven-green':(0,'tight'),'maven-light-blue':(0,'tight'),
'maven-dark-pink-magenta-sparkle':(0,'tight'),'maven-burgundy-classic':(1,'tight'),'maven-green-classic':(1,'tight'),'maven-butter-yellow':(2,'tight'),
'maven-deep-sky-blue':(1,('box',0,200,1600,1800)),'maven-mint-green-sparkle':(0,'tight'),'maven-light-blue-sparkle':(3,('box',0,420,1600,2020)),
'maven-mediterranean-blue-sparkle':(1,('bbox',480,730,1180,1245)),'maven-black-with-pink-ink':(0,'tight'),'maven-blue-gray':(0,'tight'),'maven-emerald-jade-green':(0,'tight'),
'maven-bubble-gum-pink':(0,'tight'),'maven-tangerine-orange':(0,'tight'),'maven-royal-blue':(2,('box',0,150,1600,1750)),'maven-red':(0,'tight')}
def bgmask(im):
    a=np.asarray(im.resize((im.width//4,im.height//4)),float)/255
    lab=rgb2lab(a);h,w=lab.shape[:2];k=max(4,h//25)
    c=[np.median(lab[:k,:k].reshape(-1,3),0),np.median(lab[:k,-k:].reshape(-1,3),0),np.median(lab[-k:,:k].reshape(-1,3),0),np.median(lab[-k:,-k:].reshape(-1,3),0)]
    yy,xx=np.mgrid[0:h,0:w];fy=(yy/(h-1))[...,None];fx=(xx/(w-1))[...,None]
    bg=(c[0]*(1-fx)+c[1]*fx)*(1-fy)+(c[2]*(1-fx)+c[3]*fx)*fy
    d=np.sqrt(((lab-bg)**2).sum(2));m=d>9
    m=ndi.binary_opening(m,iterations=2);m=ndi.binary_closing(m,iterations=3)
    L,n=ndi.label(m)
    if n==0:return None
    sizes=ndi.sum(m,L,range(1,n+1));keep=np.zeros_like(m)
    for j,s in enumerate(sizes,1):
        if s>=max(sizes)*.04:keep|=(L==j)
    ys,xs=np.where(keep);return xs.min()*4,ys.min()*4,(xs.max()+1)*4,(ys.max()+1)*4
def square(im,box,fill=.83,out=1000):
    x0,y0,x1,y1=box;cx,cy=(x0+x1)/2,(y0+y1)/2;S=max(x1-x0,y1-y0)/fill
    sq=(cx-S/2,cy-S/2,cx+S/2,cy+S/2)
    # pad by edge replication if outside
    W,H=im.size;px0,py0=int(max(0,-sq[0])+1),int(max(0,-sq[1])+1);px1,py1=int(max(0,sq[2]-W)+1),int(max(0,sq[3]-H)+1)
    a=np.asarray(im);a=np.pad(a,((py0,py1),(px0,px1),(0,0)),mode='edge');p=Image.fromarray(a)
    c=p.crop((int(sq[0]+px0),int(sq[1]+py0),int(sq[0]+px0+S),int(sq[1]+py0+S)))
    return c.resize((out,out),Image.LANCZOS)
