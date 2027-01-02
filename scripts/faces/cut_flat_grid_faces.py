import numpy as np,os
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
OUT='/home/claude/mahjmatchmaker-data/assets/tiles/faces/miss-darling-cameo-blue/clean/'; os.makedirs(OUT,exist_ok=True)
J=['lady','tassel','champagne','urn','hat']; F=['roses','tulip-vase','hydrangea','bud-vase']
G={2:([316,570,826,1081,1340,1597],[308,674,1038],[['dot-%d'%i for i in range(1,6)],['dot-6','dot-7','dot-8','dot-9','soap']]),
3:([322,575,828,1082,1337,1592],[318,680,1036],[['bam-%d'%i for i in range(1,6)],['bam-6','bam-7','bam-8','bam-9','dragon-green']]),
4:([318,570,822,1073,1325,1575],[318,680,1046],[['crak-%d'%i for i in range(1,6)],['crak-6','crak-7','crak-8','crak-9','dragon-red']]),
5:([290,551,822,1095,1366,1640],[282,668,1052],[['joker-%s-1'%j for j in J],['joker-%s-2'%j for j in J]]),
6:([412,685,955,1230,1505],[285,682,1075],[['flower-%s-1'%j for j in F],['flower-%s-2'%j for j in F]]),
7:([420,690,960,1235,1505],[485,862],[['wind-north','wind-east','wind-west','wind-south']])}
W,H=660,960; names=[]
for n,(X,Y,N) in G.items():
    im=Image.open(f'big-c{n}.png').convert('RGB')
    for r,row in enumerate(N):
        for c,k in enumerate(row):
            p=3; b=im.crop((X[c]+p,Y[r]+p,X[c+1]-p,Y[r+1]-p)).resize((W-64,H-64),Image.LANCZOS); a=np.asarray(b).astype(float)
            # paper white evened out: local white level (bright, unprinted pixels) divided out, colours of the print untouched in ratio
            sat=a.max(2)-a.min(2); lum=a.mean(2); m=((sat<14)&(lum>225)).astype(float); w=gaussian_filter(m,60)+1e-4
            bg=np.stack([gaussian_filter(a[...,i]*m,60)/w for i in range(3)],-1); bg=np.where(w[...,None]>.02,bg,245); a=np.clip(a/np.maximum(bg,200)*np.array([252,252,253]),0,255)
            # thin tile-edge lines along the rim go to paper white
            yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; e=np.minimum(np.minimum(xx,a.shape[1]-1-xx),np.minimum(yy,a.shape[0]-1-yy)); pale=(sat<22)&(lum>190)&(e<60); a[pale]=[252,252,253]
            from scipy.ndimage import label,find_objects
            L,_n=label(np.abs(a-np.array([252,252,253])).max(2)>10)
            for _i,_s in enumerate(find_objects(L),1):   # leftovers of the seams between tiles: small or thin bits that touch the crop edge
                hh=_s[0].stop-_s[0].start; ww=_s[1].stop-_s[1].start
                if min(_s[0].start,_s[1].start,a.shape[0]-_s[0].stop,a.shape[1]-_s[1].stop)<14 and min(hh,ww)<22: a[_s][L[_s]==_i]=[252,252,253]
            cx=np.minimum(xx,a.shape[1]-1-xx)+np.minimum(yy,a.shape[0]-1-yy); a[cx<50]=[252,252,253]
            f=np.clip((e-2)/8,0,1)[...,None]; a=a*f+np.array([252,252,253])*(1-f)
            t=np.ones((H,W,3))*np.array([252,252,253.]); t[32:H-32,32:W-32]=a
            yy,xx=np.mgrid[0:H,0:W]; ed=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); t-=(np.clip(1-ed/16,0,1)**2)[...,None]*np.array([40,26,12])
            al=Image.new('L',(W*3,H*3),0); ImageDraw.Draw(al).rounded_rectangle((0,0,W*3-1,H*3-1),radius=200,fill=255); al=al.resize((W,H),Image.LANCZOS)
            q=Image.fromarray(np.clip(t,0,255).astype('uint8')).convert('RGBA'); q.putalpha(al); o=Image.new('RGBA',(720,960),(255,255,255,0)); o.paste(q,(30,0)); o.save(OUT+k+'.png'); names.append(k)
S=Image.new('RGB',(12*165,5*225),(150,150,160))
for i,k in enumerate(names): t=Image.open(OUT+k+'.png').resize((160,214),Image.LANCZOS); S.paste(t,(i%12*165,i//12*225),t)
S.save('faces.png'); print(len(names))
