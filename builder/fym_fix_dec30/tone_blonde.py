"""Tone the blonde tortoise rack drawing and the Miss Darling walls to ONE beige-and-brown palette read from the store photos."""
import numpy as np
from PIL import Image
from skimage.color import rgb2lab,lab2rgb
from scipy.ndimage import gaussian_filter
PAL=np.array([[24,13,9],[54,30,20],[92,60,42],[132,98,73],[162,133,104],[187,162,131],[198,176,147]])/255.
pl=rgb2lab(PAL.reshape(-1,1,3)).reshape(-1,3)
def ab(L): return np.stack([np.interp(L,pl[:,0],pl[:,i]) for i in(1,2)],-1)
def rack(im):
    a=np.asarray(im.convert('RGBA')).astype(float); lab=rgb2lab(a[...,:3]/255); H,W=lab.shape[:2]
    yy,xx=np.mgrid[:H,:W]
    keep=(((xx<62)&(yy<58))|((xx>842)&(yy<42))).astype(float)      # brass feet
    keep*=((lab[...,2]>14)&(lab[...,1]<9))                         # brass is yellow, never red
    keep=np.clip(gaussian_filter(keep,1.2)*1.6,0,1)
    L=lab[...,0]; L2=np.interp(L,[0,8,25,45,65,85,100],[4,8,21,38,55,66,72])
    o=np.dstack([L2,.12*lab[...,1:]*np.array([.4,.8])+.88*ab(L2)])
    o=o*(1-keep[...,None])+lab*keep[...,None]
    return Image.fromarray(np.dstack([np.clip(lab2rgb(o),0,1)*255,a[...,3]]).round().astype('uint8'),'RGBA')
def wall(im,hi=69.,lo=13.):
    L=rgb2lab(np.asarray(im.convert('RGB')).astype(float)/255)[...,0]; L=gaussian_filter(L,.8)
    a,b=np.percentile(L,[1,98]); t=np.clip((L-a)/(b-a),0,1.03); L2=lo+(hi-lo)*t
    return Image.fromarray((np.clip(lab2rgb(np.dstack([L2,ab(L2)])),0,1)*255).round().astype('uint8'))
if __name__=='__main__':
    rack(Image.open('rackcut.png')).save('rack-30e.png'); w=wall(Image.open('/tmp/fymrepo/config/fym-fix-dec29b/patch-miss-miss-darling-tortoise-dec29c.webp')); w.save('patch-30e.png'); w.save('patch-30e.webp',quality=92)
    print('#%02x%02x%02x'%tuple(np.asarray(w).reshape(-1,3).mean(0).astype(int)))
    s=Image.new('RGB',(920,560),(200,215,235)); r=Image.open('rack-30e.png'); s.paste(r,(5,5),r); w.thumbnail((980,360)); s.paste(w,(5,190)); s.save('ros2.jpg',quality=93)
