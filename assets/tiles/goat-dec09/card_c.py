import cv2, numpy as np
exec(open('card_mock.py').read().split('# picked faces')[0])
picks=[(6,0),(0,1),(8,0),(9,1),(4,2),(9,2),(0,3),(2,3),(4,3),(1,4),(2,4),(5,4)]
fx=np.full((4*183,3*138,3),(196,200,204),np.uint8)
for i,(c,r) in enumerate(picks):
    x=(i%3)*138+3; y=(i//3)*183+2; fx[y:y+178,x:x+132]=cell(c,r)
bk=cv2.imread('backs_full.png')[0:4*183,0:138]
C=np.hstack([fx,np.full((fx.shape[0],8,3),255,np.uint8),bk])
cv2.imwrite('oh-my-mahjong-year-of-the-goat-card-tiles.jpg',C,[cv2.IMWRITE_JPEG_QUALITY,93])
c=frame(cover(C,BW,BH)); a=frame(cover(split,BW,BH))
gap=np.full((a.shape[0],40,3),255,np.uint8); lab=np.full((60,a.shape[1]*2+40,3),255,np.uint8)
cv2.putText(lab,'Now: full split cropped',(10,42),cv2.FONT_HERSHEY_SIMPLEX,0.9,(60,60,60),2); cv2.putText(lab,'New: 12 faces + 1 wood column',(a.shape[1]+50,42),cv2.FONT_HERSHEY_SIMPLEX,0.9,(60,60,60),2)
cv2.imwrite('goat-card-tile-box-preview.jpg',np.vstack([lab,np.hstack([a,gap,c])]),[cv2.IMWRITE_JPEG_QUALITY,92])
print(C.shape)
