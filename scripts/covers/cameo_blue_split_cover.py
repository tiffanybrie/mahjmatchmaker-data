import cv2,numpy as np
s=open('c2.py').read(); exec(s[:s.index('cw,ch=216')])
rows=[['dot-3','bam-2','crak-4','joker-urn-2','dragon-green','dot-5'],['flower-roses-1','dot-1','joker-hat-2','bam-3','joker-tassel-2','flower-tulip-vase-2'],['dragon-red','bam-9','joker-lady-2','crak-2','flower-hydrangea-1','dot-4']]
def make(name,cw,ch,split,ncol,ox,g=5):
    bg=np.ones((H,W,3))*np.array([128,104,84.]); y=split-ch
    while y>-ch:
        for c in range(ncol): put(bg,b,ox+c*cw+g/2,y+g/2,cw-g,ch-g,15)
        y-=ch
    for r in range(3):
        for c in range(ncol): put(bg,face(rows[r][c]),ox+c*cw+g/2,split+r*ch+g/2,cw-g,ch-g,15)
    cv2.imwrite(name,np.clip(bg,0,255).astype(np.uint8))
make('bgE.png',195,270,675,6,-45)      # two and a half rows of each
make('bgF.png',216,299,604,5,0)        # five across, faces get more
