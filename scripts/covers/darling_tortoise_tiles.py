import cv2,numpy as np
src=open('split.py').read(); exec(open('make.py').read()[:open('make.py').read().index('def backs')]); S=1; W,H=1200,1500
im=cv2.imread('/home/claude/mahjmatchmaker-data/assets/launches/miss-mahjong-miss-darling-tortoise/02.png'); bk=cv2.imread('/home/claude/md/bg.jpg')
Q={'dot3':('L',(560,203),(800,203),(812,570),(575,570),(728,436)),'tassel':('L',(882,60),(1130,60),(1133,420),(888,420)),'E':('L',(728,440),(980,440),(988,812),(735,812)),
'lady':('L',(1355,252),(1612,255),(1612,622),(1355,620)),'ghorse':('L',(1030,692),(1292,692),(1308,1075),(1042,1075)),'vase':('L',(46,862),(308,856),(320,1240),(60,1250),(298,1000)),
'N':('L',(300,1008),(575,1008),(580,1410),(304,1410)),'crak4':('L',(726,1118),(998,1118),(1018,1515),(742,1517)),'dot7':('L',(1302,1085),(1565,1088),(1568,1475),(1305,1475)),'W':('L',(1610,1103),(1875,1100),(1880,1500),(1612,1500)),
'rhorse':('R',(380,212),(630,212),(632,578),(384,574)),'bam7':('R',(795,70),(1048,70),(1055,443),(800,437)),'S':('R',(950,453),(1212,455),(1216,835),(955,832)),'crak8':('R',(1267,682),(1532,682),(1540,1072),(1276,1072)),
'bam1':('R',(352,813),(608,813),(612,1193),(360,1190)),'dot1':('R',(650,958),(912,962),(918,1360),(655,1342)),'tulips':('R',(46,1102),(318,1102),(320,1500),(50,1498)),'soap':('R',(1020,1100),(1288,1100),(1298,1502),(1025,1490)),'champ':('R',(1425,1102),(1708,1105),(1706,1508),(1428,1500))}
def tf(n):
    q=Q[n]; o=50 if q[0]=='L' else 780; f=lambda p:(p[0]/2.6+o,p[1]/2.6+370)
    M=cv2.getPerspectiveTransform(np.float32([f(p) for p in q[1:5]]),np.float32([(0,0),(480,0),(480,680),(0,680)]))
    t=cv2.warpPerspective(im,M,(480,680),flags=cv2.INTER_CUBIC).astype(float)
    if len(q)>5:
        c=cv2.perspectiveTransform(np.float32([[f(q[5])]]),M)[0,0]; t[int(c[1])-8:,int(c[0])-10:]=(250,250,250)
    sat=t.max(2)-t.min(2); m=((sat<20)&(t.mean(2)>205)).astype(np.float32); w=cv2.GaussianBlur(m,(0,0),45)+1e-4
    b=np.stack([cv2.GaussianBlur((t[...,i]*m).astype(np.float32),(0,0),45)/w for i in range(3)],-1); t=np.clip(t/np.maximum(b,195)*251,0,255)
    yy,xx=np.mgrid[0:680,0:480]; e=np.minimum(np.minimum(xx,479-xx),np.minimum(yy,679-yy)); pale=(t.max(2)-t.min(2)<30)&(t.mean(2)>165)
    pale2=(t.max(2)-t.min(2)<34)&(t.mean(2)>95); t[(e<30)&(pale|((e<46)&(yy>600)&pale2)|((xx>440)&pale2))]=(252,251,250); t[(yy>636)&pale2]=(252,251,250); t[(xx>446)&pale2]=(252,251,250); t[e<14]=(252,251,250)
    t=np.clip(cv2.addWeighted(t,1.3,cv2.GaussianBlur(t,(0,0),2.2),-.3,0),0,255); t-=((np.clip(1-e/12,0,1)**2)[...,None]*np.array([14,26,38.])); return np.clip(t,0,255)
bg=np.ones((H,W,3))*np.array([46,52,66.]); cw,ch=241,334
k=cw/226.; row=cv2.resize(bk[229:229+int(510/k)+2],None,fx=k,fy=ch/296.,interpolation=cv2.INTER_CUBIC); yb=3*ch; h=min(H-yb,row.shape[0]); x=0
bg[yb:yb+h]=row[:h,int(201*k)-0:int(201*k)+1200] if row.shape[1]>=int(201*k)+1200 else cv2.resize(row[:h],(1200,h))
for r,R_ in enumerate([['dot1','dot7','soap','N','tulips'],['bam1','bam7','ghorse','W','vase'],['crak4','crak8','rhorse','E','lady']]):
    for c,n in enumerate(R_): put(bg,tf(n),c*cw,r*ch,cw-5,ch-5,16)
cv2.imwrite('t3.png',bg)
x0,y0=342/2.6+780,446/2.6+370; w=531; hh=int(w*930/1200); c=cv2.resize(im[int(y0):int(y0)+hh,int(x0):int(x0)+w],(1200,930),interpolation=cv2.INTER_CUBIC); c=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),1.8),-.35,0)
o=cv2.imread('t1.png'); o[:930]=c; cv2.imwrite('t4.png',o)
cv2.imwrite('tt.jpg',np.hstack([cv2.resize(o,(800,1000)),cv2.resize(cv2.imread('t3.png'),(800,1000))]))
