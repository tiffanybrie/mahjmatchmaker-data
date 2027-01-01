import numpy as np
from PIL import Image,ImageDraw
def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def warp(f,q,W,H):
    im=Image.open(f).convert('RGB').resize((2000,2000),Image.LANCZOS); q=[(a*2,b*2) for a,b in q]
    return im.transform((W,H),Image.PERSPECTIVE,coeffs([(0,0),(W,0),(W,H),(0,H)],q),Image.BICUBIC)
Q={'cola':('Sunday-Cola-Racks-2_c14ffd96-91b3-4a85-b6df-b1a4ee293770.jpg',[(100,256),(654,445),(554,695),(0,476)]),
'cherry':('Cherry-Cola-Racks-1.jpg',[(0,621),(734,352),(868,536),(60,900)]),
'georgia':('Georgia-Racks-2.jpg',[(130,118),(857,108),(864,350),(130,360)]),
'emerald':('Emerald-Racks-1.jpg',[(209,465),(860,35),(1000,172),(392,669)]),
'candy':('Candy-Blue-Racks-5.jpg',[(190,100),(851,398),(745,609),(90,262)]),
'blonde':('blonde-2.jpg',[(250,232),(688,799),(418,1000),(0,430)]),
'tort':('Updated-Tortoise-Sunday-Mahjong-Racks-2.jpg',[(60,387),(750,204),(895,432),(60,695)])}
if __name__=='__main__':
    C=Image.new('RGB',(1560,1000),'white')
    for i,(k,(f,q)) in enumerate(Q.items()):
        w=warp(f,q,760,260); w.save(k+'_s.png'); C.paste(w.resize((510,175)),(i%3*520,i//3*190))
    b=Image.open('sb4.jpg').convert('RGB'); C.paste(b.resize((400,400)),(530,590)); C.save('/home/claude/w.jpg')
    a=Image.open('/home/claude/mahjmatchmaker-data/assets/tiles/album/sunday-blues.png').convert('RGB').crop((90,170,420,450)).resize((1320,1120)); d=ImageDraw.Draw(a)
    for k in range(0,330,30): d.line((k*4,0,k*4,1120),fill='yellow'); d.text((k*4,0),str(k+90),fill='red')
    for k in range(0,280,30): d.line((0,k*4,1320,k*4),fill='yellow'); d.text((0,k*4),str(k+170),fill='red')
    a.save('/home/claude/t.jpg')
