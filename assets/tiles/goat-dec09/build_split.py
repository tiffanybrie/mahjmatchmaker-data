import cv2, numpy as np, random
from PIL import Image
random.seed(7)
src=cv2.imread('src/tile_yoga_a.jpg')
# 1) straighten the one wooden back (corners from minAreaRect, outset 3px so the rounded edge is kept)
TL,TR,BR,BL=np.float32([[1626.0,1476.7],[1728.2,1572.1],[1601.6,1707.8],[1499.4,1612.4]])
W,H=140,186
M=cv2.getPerspectiveTransform(np.float32([TL,TR,BR,BL]),np.float32([[0,0],[W,0],[W,H],[0,H]]))
wood=cv2.warpPerspective(src,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite('wood_flat.png',wood)
# alpha: wood vs white background inside the box (rounded corners)
hsv=cv2.cvtColor(wood,cv2.COLOR_BGR2HSV)
a=((hsv[...,1]>45)&(hsv[...,2]<248)).astype(np.float32)
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); a=cv2.erode(a,np.ones((5,5),np.uint8)); a=cv2.GaussianBlur(a,(3,3),0)
# 2) faces crop (rows 2-5, columns 3-9 incl. the goat jokers)
fx0,fy0,fw,fh=276,556,692,914
faces=src[fy0:fy0+fh,fx0:fx0+fw]
bg=np.array([150,158,165],np.float32)
# 3) backs grid at the same pitch as the face tiles (138 x 183 source px)
canvas=np.zeros((fh,fw,3),np.float32)+bg
shadow=np.zeros((fh,fw),np.float32)
tw,th=136,181; px,py=138,183
inner=wood[14:H-14,12:W-12]
tile=cv2.resize(inner,(tw,th),interpolation=cv2.INTER_CUBIC).astype(np.float32)
yy0,xx0=np.mgrid[0:th,0:tw].astype(np.float32); rr=9.0
cx=np.clip(xx0,rr,tw-1-rr); cy=np.clip(yy0,rr,th-1-rr); ta=np.clip(rr+0.5-np.hypot(xx0-cx,yy0-cy),0,1)
bl=cv2.GaussianBlur(tile,(0,0),1.2); tile=np.clip(tile*1.6-bl*0.6,0,255)
yy,xx=np.mgrid[0:th,0:tw].astype(np.float32); d=np.minimum(np.minimum(xx,tw-1-xx),np.minimum(yy,th-1-yy))
bev=np.clip(d/7.0,0,1); SH=(0.82+0.18*bev)
HL=np.clip(1-yy/5.0,0,1)*np.clip(d/2.0,0,1)*14
places=[]
for r in range(0,5):
  for c in range(0,5):
    x=int(c*px+2); y=int(r*py+2); places.append((x,y))
def paste(img,alpha,x,y,dst,dsta=None):
  h,w=alpha.shape; x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,fw),min(y+h,fh)
  if x1<=x0 or y1<=y0: return
  sub=alpha[y0-y:y1-y,x0-x:x1-x]
  if dsta is not None: dsta[y0:y1,x0:x1]=np.maximum(dsta[y0:y1,x0:x1],sub); return
  dst[y0:y1,x0:x1]=dst[y0:y1,x0:x1]*(1-sub[...,None])+img[y0-y:y1-y,x0-x:x1-x]*sub[...,None]
for x,y in places: paste(None,ta,x+3,y+5,None,shadow)
shadow=cv2.GaussianBlur(shadow,(0,0),2)*0.35
canvas*= (1-shadow[...,None])
for x,y in places:
  v=random.choice([0,1,2,3])
  t=tile.copy(); al=ta.copy()
  if v&1: t=t[:,::-1]; al=al[:,::-1]
  if v&2: t=t[::-1]; al=al[::-1]
  t=np.clip(t*random.uniform(0.97,1.03),0,255)
  t=np.clip(t*SH[...,None]+HL[...,None],0,255); al=ta
  paste(t,al,x,y,canvas)
backs=canvas.astype(np.uint8); cv2.imwrite("backs_full.png",backs)
# 4) join: faces | backs, edge to edge, thin line down the middle (as the approved Deco splits)
out=np.hstack([faces,np.full((fh,10,3),255,np.uint8),backs])
sc=700/out.shape[0]; out=cv2.resize(out,(round(out.shape[1]*sc),700),interpolation=cv2.INTER_AREA)
cv2.imwrite('oh-my-mahjong-year-of-the-goat-split-draft.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,92])
