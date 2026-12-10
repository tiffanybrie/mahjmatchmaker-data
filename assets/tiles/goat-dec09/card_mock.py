import cv2, numpy as np
src=cv2.imread('src/tile_yoga_a.jpg'); split=cv2.imread('oh-my-mahjong-year-of-the-goat-split-draft.jpg')
BW,BH=422,526
def cover(img,w,h):
    s=max(w/img.shape[1],h/img.shape[0]); r=cv2.resize(img,(round(img.shape[1]*s),round(img.shape[0]*s)),interpolation=cv2.INTER_AREA)
    x=(r.shape[1]-w)//2; y=(r.shape[0]-h)//2; return r[y:y+h,x:x+w]
def frame(img):  # the card's tile box: white 9px border top/left, rounded top-left corner
    c=np.full((BH+9,BW+9,3),255,np.uint8); c[9:,9:]=img
    m=np.zeros(c.shape[:2],np.uint8); cv2.rectangle(m,(34,0),(c.shape[1],c.shape[0]),255,-1); cv2.rectangle(m,(0,34),(c.shape[1],c.shape[0]),255,-1); cv2.circle(m,(34,34),34,255,-1)
    out=np.full_like(c,235); out[m>0]=c[m>0]; return out
cell=lambda c,r: src[558+r*183:558+r*183+178,278+c*138:278+c*138+132]
# picked faces, 2 columns x 4 rows: 7 dot, peacock 1 bam, green dragon, red dragon, pink peony, blue peony, E, goat joker
picks=[(6,0),(0,1),(9,1),(9,2),(0,3),(4,3),(1,4),(5,4)]
fx=np.full((4*183,2*138,3),(196,200,204),np.uint8)
for i,(c,r) in enumerate(picks):
    x=(i%2)*138+3; y=(i//2)*183+2; fx[y:y+178,x:x+132]=cell(c,r)
# backs 2 x 4 from the approved split's wood half
w0=split.shape[1]-split.shape[1]//2+5
bk=split[:,w0:]; bk=bk[:, :int(bk.shape[1]*2/5)]; bk=bk[:int(split.shape[0]*4/5)]
bk=cv2.resize(bk,(fx.shape[1],fx.shape[0]))
picked=np.hstack([fx,np.full((fx.shape[0],8,3),255,np.uint8),bk])
a=frame(cover(split,BW,BH)); b=frame(cover(picked,BW,BH))
gap=np.full((a.shape[0],40,3),255,np.uint8)
lab=np.full((60,a.shape[1]*2+40,3),255,np.uint8)
cv2.putText(lab,'A  full split as is',(10,42),cv2.FONT_HERSHEY_SIMPLEX,1,(60,60,60),2); cv2.putText(lab,'B  picked tiles',(a.shape[1]+50,42),cv2.FONT_HERSHEY_SIMPLEX,1,(60,60,60),2)
cv2.imwrite('goat-card-tile-box-preview.jpg',np.vstack([lab,np.hstack([a,gap,b])]),[cv2.IMWRITE_JPEG_QUALITY,92])
cv2.imwrite('goat-split-card-picked.jpg',picked,[cv2.IMWRITE_JPEG_QUALITY,92])
