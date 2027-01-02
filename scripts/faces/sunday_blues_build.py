from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter,binary_dilation,binary_fill_holes,label,binary_closing
R='/home/claude/mahjmatchmaker-data/'; O='/home/claude/sbf/'
d=np.asarray(Image.open(R+'assets/tiles/faces/sunday-blues/clean/dot-1.png').convert('RGBA')).astype(float); rgb=d[...,:3].copy(); al=d[...,3]
IV=np.array([250,240,217.])
def wipe(a,box):
    a=a.copy(); x0,y0,x1,y1=box; m=np.ones(a.shape[:2]); m[y0:y1,x0:x1]=0; a[y0:y1,x0:x1]=IV+np.random.RandomState(1).normal(0,.6,(y1-y0,x1-x0,1)); 
    e=gaussian_filter(1-m,5)[...,None]; b=a.copy(); return b
CR={}
gap=wipe(rgb,(138,104,584,864))
for (x0,y0,x1,y1,fx,fy) in ((546,100,588,146,1,0),(134,822,176,868,0,1),(546,822,588,868,1,1)):
    yy,xx=np.mgrid[y0:y1,x0:x1]; dd=((x1-xx) if fx else (xx-x0))+((y1-yy) if fy else (yy-y0)); k=np.clip((40-dd)/4,0,1)[...,None]; gap[y0:y1,x0:x1]=gap[y0:y1,x0:x1]*(1-k)+rgb[y0:y1,x0:x1]*k; gap=wipe(gap,(70,36,182,190))
full=gap.copy(); full[:,:360]=gap[:,360:][:,::-1]
def load(k): return np.asarray(Image.open(O+f'w-{k}.png').convert('RGB').resize((652,978),3)).astype(float)
# warp image -> tile canvas: frame left 60px*0.858
OX,OY=94-60,50-60
from PIL import ImageDraw
def poly(ps):
    m=Image.new('L',(720,960),0); dr=ImageDraw.Draw(m)
    for p in ps: dr.polygon([tuple(q) for q in p],fill=255)
    return np.asarray(m)>0
def cv(ox,oy,pts): return [((x-ox)*1.716+34,(y-oy)*1.716-10) for x,y in pts]
def put(base,src,boxes,thr=.10,cuts=(),hole=True,grow=3,dy=0,small=90,edge=True,dx=0,white=None):
    A=np.zeros((960,720,3)); A[:]=IV; h,w=src.shape[:2]; oy=OY+dy
    sy0=max(0,-oy); A_=A[max(0,oy):,OX+dx:OX+dx+w]; t=src[sy0:sy0+A_.shape[0],:A_.shape[1]]; A_[:t.shape[0],:t.shape[1]]=t
    out=base.copy(); cm=poly(cuts) if cuts else np.zeros((960,720),bool)
    if white: wm=(A.min(2)>226)&((A.max(2)-A.min(2))<22); wm[white:]=0; lab,n=label(wm); sz=np.bincount(lab.ravel()); wm=np.isin(lab,[q for q in range(1,n+1) if sz[q]>150]); cm=cm|binary_dilation(wm,iterations=6)
    for (x0,y0,x1,y1) in boxes:
        c=A[y0:y1,x0:x1]; cc=cm[y0:y1,x0:x1]; iv=np.percentile(c[~cc].reshape(-1,3),75,axis=0)
        ok=(np.abs(c/iv-1).max(2)<.10)&~cc; W=gaussian_filter(ok.astype(float),40)
        bg=np.stack([gaussian_filter(c[...,i]*ok,40)/np.maximum(W,1e-3) for i in range(3)],2); bg=np.where(W[...,None]>.02,bg,iv)
        r=c/bg; dev=np.maximum(np.abs(r-1).max(2),(r.max(2)-r.min(2))*1.1); m=(dev>thr)&~cc
        if hole: m=binary_fill_holes(binary_closing(m,iterations=2))&~cc
        lab,n=label(m); keep=np.zeros_like(m)
        for q in range(1,n+1):
            ys,xs=np.where(lab==q)
            if len(ys)<small: continue
            if edge and (xs.min()<3 or ys.min()<3 or xs.max()>m.shape[1]-4 or ys.max()>m.shape[0]-4) : continue
            keep[lab==q]=1
        k=gaussian_filter(binary_dilation(keep,iterations=grow).astype(float),1.3)*~cc; k=np.clip((k-.15)/.7,0,1)[...,None]
        new=np.clip(np.clip(r,0,1.2)*IV,0,255); out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-k)+new*k
    return out
def save(a,n): Image.fromarray(np.dstack([np.clip(a,0,255),al]).astype('uint8')).save(O+f'T-{n}.png')
I=dict(edge=False,small=150)
dr=load('dragon'); save(put(put(gap,dr,[(50,34,184,196)],cuts=[[(0,0),(57,0),(57,300),(0,300)]],**I),dr,[(128,120,594,870)],cuts=[cv(0,0,[(283,0),(390,0),(390,190),(287,190)])]),'dragon-red')
b7=load('bam7'); save(put(put(gap,b7,[(84,60,190,196)],**I),b7,[(165,170,574,800)],hole=False,edge=False),'bam-7')
no=load('north'); top=[(0,0),(720,0),(720,228),(0,228)]
n1=put(full,no,[(142,130,566,806)],cuts=[top,[(440,0),(720,0),(720,256),(440,256)],[(558,0),(720,0),(720,420),(558,420)],[(0,0),(262,0),(262,232),(206,262),(160,250),(0,250)]],edge=False,thr=.17); AR=poly([[(312,134),(384,134),(350,206)]])
n2=put(full,no,[(142,130,566,806)],cuts=[cv(1560,0,[(1500,0),(1812,0),(1730,90),(1648,160),(1500,170)])],edge=False,thr=.17); k=gaussian_filter(AR.astype(float),1)[...,None]
save(n1*(1-k)+n2*k,'wind-north')
tu=load('turtle'); J=load('J')
t4=load('turtle4'); jb=put(put(gap,J,[(84,34,192,200)],**I),t4,[(180,676,292,800)],dx=-34,dy=12,edge=False,cuts=[[(286,600),(720,600),(720,900),(250,900),(262,760),(292,712)]])
save(put(jb,tu,[(166,190,584,800)],cuts=[cv(780,0,[(700,0),(836,0),(840,190),(866,240),(868,350),(880,372),(880,446),(906,470),(912,600),(700,600)]),[(0,630),(212,630),(250,672),(0,672)],[(0,470),(197,470),(197,632),(0,632)],[(0,672),(262,672),(292,712),(262,760),(250,900),(0,900)]],edge=False),'joker')
c1=load('crane'); c2=load('crane2'); one=rgb[30:190,66:182]; g1=gap.copy(); g1[30:190,66:182]=one
g2=put(g1,c2,[(200,660,500,800)],cuts=[[(0,0),(328,0),(328,712),(0,712)],[(374,0),(720,0),(720,712),(374,712)]],dy=40,dx=18,edge=False,small=40)
save(put(g2,c1,[(128,150,528,694)],cuts=[[(0,0),(720,0),(720,158),(0,158)],cv(390,0,[(583,394),(650,369),(760,321),(760,600),(583,600)]),[(326,662),(720,662),(720,900),(326,900)]],edge=False),'bam-1')
lo=load('lotus'); save(put(full,lo,[(140,112,584,862)],cuts=[cv(0,580,[(300,500),(400,500),(400,715),(300,706)]),cv(0,580,[(0,500),(400,500),(400,660),(0,660)]),[(0,0),(269,0),(263,182),(204,177),(0,182)],[(310,0),(582,0),(582,236),(503,236),(483,201),(439,175),(412,154),(381,166),(361,154),(337,164),(310,159)],[(284,0),(316,0),(314,172),(284,160)]],white=240,edge=False,small=400),'flower')
d8=load('dot8b'); save(put(put(gap,d8,[(66,34,184,196)],**I),d8,[(140,108,584,856)]),'dot-8')
import glob
fs=sorted(glob.glob(O+'T-*.png')); S=Image.new('RGB',(5*375,2*495),(120,140,160))
for i,f in enumerate(fs): a=Image.open(f).resize((360,480)); S.paste(a,(375*(i%5)+5,495*(i//5)+5),a); print(i,f)
S.save('/tmp/T.png')
