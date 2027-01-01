import sys,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps
from scipy.ndimage import map_coordinates,gaussian_filter
im=Image.open('p0.png').convert('RGB')
C={'joker-sunglasses':((520,310),[(14,182),(301,28),(600,357),(322,512)]),'soap-greek-key':((305,430),[(10,182),(312,25),(610,380),(318,545)]),
'dot-7':((935,430),[(10,183),(308,27),(618,372),(363,532)]),'bam-5':((730,210),[(12,178),(292,25),(592,348),(326,484)]),'bam-4':((115,195),[(8,178),(306,22),(586,366),(296,512)]),'wind-w':((1135,320),[(6,180),(306,22),(612,366),(356,500)]),'flower-horse':((540,5),[(8,155),(275,25),(552,310),(296,442)])}
W,Hh=720,960
def H(d,s):
    A=[];b=[]
    for (x,y),(u,v) in zip(d,s): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(b,float))
def line(p,q,g,side):   # slide both ends, keep the line with the strongest average bright-inside to darker-outside step
    p,q=np.array(p,float),np.array(q,float); t=(q-p)/np.linalg.norm(q-p); n=np.array([t[1],-t[0]]); F=np.linspace(.17,.83,90); best=None
    for R,st in ((36,4),(5,1)):
        a0,b0=(0,0) if best is None else best[1:3]
        for a in np.arange(a0-R,a0+R+1,st):
            for b in np.arange(b0-R,b0+R+1,st):
                c=p+np.outer(F,q-p)+np.outer(a*(1-F)+b*F,n); i,o=c-4*n,c+4*n
                d=map_coordinates(g,[i[:,1],i[:,0]],order=1)-map_coordinates(g,[o[:,1],o[:,0]],order=1); v=np.clip(d,-20,40 if side>1 else 14).mean()
                if best is None or v>best[0]: best=(v,a,b)
    v,a,b=best; P,Q=p+a*n,q+b*n; return P,(Q-P)/np.linalg.norm(Q-P),(round(v,1),a,b)
def X(a,b): (m,u,_),(k,v,_)=a,b; s=np.linalg.solve(np.array([u,-v]).T,k-m); return m+s[0]*u
out=[];Ks={}
for n,((bx,by),q) in C.items():
    f=f'c-{n}.png'; e=f'e-{n}.png'
    if not os.path.exists(e): im.crop((bx,by,bx+320,by+290)).save(f); subprocess.run(['python3','/home/claude/mahjmatchmaker-data/scripts/albumcard/enlarge.py','art',f,e,'1280'],cwd='/home/claude/md',check=True)
    big=Image.open(e).convert('RGB'); s=big.width/640; g=gaussian_filter(np.asarray(big.convert('L')).astype(float),2.5); Q=[(x*s,y*s) for x,y in q]
    L=[line(Q[i],Q[(i+1)%4],g,i) for i in range(4)]; K=[X(L[3],L[0]),X(L[0],L[1]),X(L[1],L[2]),X(L[2],L[3])]
    Ks[n]=K
    o=big.transform((W,Hh),Image.PERSPECTIVE,H([(0,0),(W,0),(W,Hh),(0,Hh)],K),Image.BICUBIC)
    o.save(f'r-{n}.png'); out.append(o)
S=Image.new('RGB',(7*370,490),(200,120,120))
for i,o in enumerate(out): S.paste(o.resize((360,480)),(i*370+5,5))
S.save('new.png')
# --- second pass: the window of the real tile face, print kept, everything round it clean white, real rounded corners
WIN={'joker-sunglasses':(24,-6,364,480),'soap-greek-key':(22,-36,384,478),'dot-7':(6,-6,364,480),'bam-5':(26,-32,374,480),'flower-horse':(-4,-6,376,480),'bam-4':(0,-6,364,480),'wind-w':(0,-6,364,480)}
TW,TH=702,960
fin=[]
for n,((bx,by),q) in C.items():
    big=Image.open(f'e-{n}.png').convert('RGB'); K=Ks[n]; h0=H([(0,0),(360,0),(360,480),(0,480)],K)
    f=lambda x,y:((h0[0]*x+h0[1]*y+h0[2])/(h0[6]*x+h0[7]*y+1),(h0[3]*x+h0[4]*y+h0[5])/(h0[6]*x+h0[7]*y+1))
    a,b,c,d=WIN[n]; src=[f(a,b),f(c,b),f(c,d),f(a,d)]
    o=np.asarray(big.transform((TW,TH),Image.PERSPECTIVE,H([(0,0),(TW,0),(TW,TH),(0,TH)],src),Image.BICUBIC)).astype(float)
    # ink = clearly darker or more coloured than the white field
    white=np.percentile(o[200:700,150:550].reshape(-1,3),88,axis=0); r=o/white; mn=r.min(2); sat=r.max(2)-mn
    m=np.clip((np.maximum(1-mn,sat*1.15)-.045)/.06,0,1)
    from scipy.ndimage import label
    lab,k=label(m>.3); keep=np.zeros_like(m)
    for i in range(1,k+1):
        ys,xs=np.where(lab==i)
        if len(ys)<60: continue
        edge=xs.min()<4 or xs.max()>TW-5 or ys.min()<4 or ys.max()>TH-5
        if edge: continue
        keep[lab==i]=1
    from scipy.ndimage import binary_dilation
    keep=gaussian_filter(binary_dilation(keep>0,iterations=4).astype(float),1.5)*m; keep=keep[...,None]
    field=np.full_like(o,253.); yy,xx=np.mgrid[0:TH,0:TW]
    e=np.minimum(np.minimum(xx,TW-1-xx),np.minimum(yy,TH-1-yy)); sh=np.clip(1-e/26,0,1)**2   # the soft roll of the tile's edge
    field-=sh[...,None]*np.array([20,16,12])
    out_=np.clip(r*253,0,255)*keep+field*(1-keep)
    al=Image.new('L',(TW*3,TH*3),0); ImageDraw.Draw(al).rounded_rectangle((0,0,TW*3-1,TH*3-1),radius=72*3,fill=255); al=al.resize((TW,TH),Image.LANCZOS)
    t=Image.fromarray(out_.astype('uint8')).convert('RGBA'); t.putalpha(al); cv=Image.new('RGBA',(720,960),(255,255,255,0)); cv.paste(t,((720-TW)//2,0)); cv.save(f'f-{n}.png'); fin.append(cv)
S=Image.new('RGB',(7*370,490),(200,120,120))
for i,o in enumerate(fin): t=o.resize((360,480),Image.LANCZOS); S.paste(t,(i*370+5,5),t)
S.save('new2.png')
