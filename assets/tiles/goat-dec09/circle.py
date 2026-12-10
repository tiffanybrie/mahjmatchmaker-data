import cv2, numpy as np
src=cv2.imread('src/tile_yoga_a.jpg'); backs=cv2.imread('backs_full.png')
cell=lambda c,r: src[558+r*183:558+r*183+178,278+c*138:278+c*138+132]
# 3 face columns + 1 wood column, 3 rows; goat joker in the middle
picks=[(0,0),(1,0),(6,0),(8,0),(0,1),(3,1),(9,1),(2,0),(0,2),(4,2),(9,2),(5,4),(0,3),(2,3),(5,3),(4,3),(0,4),(1,4),(2,4),(3,4)]
fx=np.full((5*183,4*138,3),(196,200,204),np.uint8)
for i,(c,r) in enumerate(picks):
    x=(i%4)*138+3; y=(i//4)*183+2; fx[y:y+178,x:x+132]=cell(c,r)
wood=backs[0:5*183,0:5*183-4*138-8]; wood=cv2.copyMakeBorder(wood,0,fx.shape[0]-wood.shape[0],0,0,cv2.BORDER_REPLICATE)
sq=np.hstack([fx,np.full((fx.shape[0],8,3),255,np.uint8),wood])   # 560 x 549
S=max(sq.shape[:2]); pad=np.full((S,S,3),(196,200,204),np.uint8); pad[(S-sq.shape[0])//2:(S-sq.shape[0])//2+sq.shape[0],(S-sq.shape[1])//2:(S-sq.shape[1])//2+sq.shape[1]]=sq
sq=cv2.resize(pad,(800,800),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('oh-my-mahjong-year-of-the-goat-circle.jpg',sq,[cv2.IMWRITE_JPEG_QUALITY,93])
# preview as the match card circle
m=np.zeros((800,800),np.uint8); cv2.circle(m,(400,400),400,255,-1)
prev=np.full((800,800,3),255,np.uint8); prev[m>0]=sq[m>0]
cv2.circle(prev,(400,400),399,(225,225,225),3)
cv2.imwrite('goat-circle-preview.jpg',cv2.resize(prev,(500,500),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,92])
