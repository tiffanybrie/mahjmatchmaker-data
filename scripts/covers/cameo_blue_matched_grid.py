import cv2,numpy as np
s=open('make.py').read(); exec(s[:s.index('def face')]); S=2; W,H=1080*S,1350*S
F='/home/claude/mahjmatchmaker-data/assets/tiles/faces/miss-darling-cameo-blue/clean/'   # faces are already at the lead photo's depth (Jan 1)
face=lambda n: cv2.imread(F+n+'.png',-1)[:,30:690,:3].astype(float)
b=back; base=np.median(b[:,60:400],1); L=b.min(2)-base.min(1)[:,None]
for y in range(540,568):
    for x in range(30,422):
        if y>=549 and L[y,x]>3: b[y,x]=base[566]
b[548:566,30:60]=b[548:566,62:63]; b[548:566,400:422]=b[548:566,398:399]
cw,ch=216,299; g=5; bg=np.ones((H,W,3))*np.array([128,104,84.])   # one grid, one tile size: backs on top, faces below, like Bam Bird
for r,y in enumerate((1350-ch*5,1350-ch*4,1350-ch*3)):
    for c in range(5): put(bg,b,c*cw+g/2,y+g/2,cw-g,ch-g,15)
for y,row in ((1350-ch*2,['dot-3','bam-2','crak-4','joker-hat-2','dragon-green']),(1350-ch,['dot-1','bam-9','joker-lady-2','crak-2','flower-hydrangea-1'])):
    for c,n in enumerate(row): put(bg,face(n),c*cw+g/2,y+g/2,cw-g,ch-g,15)
cv2.imwrite('bgD.png',np.clip(bg,0,255).astype(np.uint8))
