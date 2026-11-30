import numpy as np,sys,json
from PIL import Image
def period(p,lo,hi):
    p=p-p.mean();best=None
    for T in range(lo,hi):
        c=np.dot(p[:-T],p[T:])/(len(p)-T)
        if best is None or c>best[0]: best=(c,T)
    return best[1]
def phase(p,T):
    # groove = most extreme deviation summed over periods
    n=len(p)//T;acc=np.zeros(T)
    for k in range(n): acc+=p[k*T:(k+1)*T]
    return int(np.argmax(np.abs(acc-np.median(acc))))
def sprite(fn,x0=805,x1=1600,cx=2,cy=1):
    im=np.asarray(Image.open(fn).convert('L'),float)[:,x0:x1]
    # edge energy profiles
    gx=np.abs(np.diff(im,axis=1)).mean(0);gy=np.abs(np.diff(im,axis=0)).mean(1)
    Tx=period(gx,95,175);Ty=period(gy,130,230)
    px=phase(gx,Tx);py=phase(gy,Ty)
    X=x0+px+cx*Tx;Y=py+cy*Ty
    return (X,Y,X+Tx,Y+Ty),Tx,Ty
if __name__=='__main__':
    out=[]
    for fn in sys.argv[1:]:
        b,Tx,Ty=sprite(fn);out.append((fn,b,Tx,Ty));print(fn,b,Tx,Ty)
    S=Image.new('RGB',(130*len(out),190),'white')
    for i,(fn,b,_,_) in enumerate(out):
        im=Image.open(fn).convert('RGB').crop(b);im.thumbnail((120,180));S.paste(im,(i*130,5))
    S.save('/tmp/mcr/spr.jpg')
