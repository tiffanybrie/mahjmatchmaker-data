import cv2,numpy as np
R='/home/claude/mahjmatchmaker-data/assets/racks/card/'
a=cv2.rotate(cv2.imread('04.png'),cv2.ROTATE_90_COUNTERCLOCKWISE)
# blonde tortoise & brass: three racks in Miss Mahjong's own overhead photo, squared up on the same five edge lines and laid end to end
K={3:(0,741,[(741,741),(839,840),(893,898),(957,960),(1005,1012)]),4:(0,560,[(1165,1168),(1278,1280),(1339,1349),(1390,1392),(1456,1460)]),2:(0,560,[(375,374),(461,462),(505,510),(576,576),(618,618)])}
ref=np.array([0,98,154,217,268.])
def strip(n):
    x0,x1,L=K[n]; w=x1-x0; out=np.zeros((268,w,3),np.float32); X=np.arange(x0,x1,dtype=np.float32); t=X/745.
    Y=np.stack([l+(r-l)*t for l,r in L],0); my=np.zeros((268,w),np.float32)
    for i in range(w): my[:,i]=np.interp(np.arange(268)+.5,ref,Y[:,i])
    return cv2.remap(a,np.repeat(X[None],268,0),my,cv2.INTER_CUBIC).astype(np.float32)
def join(l,r,o=130):
    m=(.5-.5*np.cos(np.linspace(0,np.pi,o)))[None,:,None]; return np.hstack([l[:,:-o],l[:,-o:]*(1-m)+r[:,:o]*m,r[:,o:]])
S=[strip(2),strip(4),strip(3)]
for i in (0,1): # same exposure on each rack
    S[i]*=(S[2][:,:560].reshape(-1,3).mean(0)/S[i].reshape(-1,3).mean(0))
o=join(join(S[0],S[1]),S[2]).clip(0,255); al=np.full(o.shape[:2],255,np.uint8)
o=cv2.resize(o,(1400,int(268*1400/o.shape[1])),interpolation=cv2.INTER_AREA); al=np.full(o.shape[:2],255,np.uint8); cv2.imwrite('blonde.png',np.dstack([o.astype(np.uint8),al])); print(o.shape)
# opal & brass: the curve taken out column by column, nothing recoloured
im=cv2.imread(R+'miss-mahjong-opal--brass.png',-1); h,w=im.shape[:2]; A=im[...,3]>128; tp=np.array([np.argmax(A[:,x]) if A[:,x].any() else -1 for x in range(w)]); bt=np.array([h-1-np.argmax(A[::-1,x]) if A[:,x].any() else -1 for x in range(w)])
print(tp[::200],bt[::200],w,h)
p=cv2.imread('07.png').astype(float); bgc=np.median(p[950:1100,900:1500].reshape(-1,3),0); body=np.median(p[330:420,330:560].reshape(-1,3),0); print('new opal',body[::-1],'paper',bgc[::-1])
q=cv2.imread(R+'miss-mahjong-scalloped-iridescent-opal.png',-1); m=q[...,3]>200; print('ours',np.median(q[...,:3][m],0)[::-1]); print(p[380:440,560:640].mean((0,1))[::-1],p[240:330,300:420].mean((0,1))[::-1],p[620:680,300:400].mean((0,1))[::-1])
