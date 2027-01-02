import cv2,numpy as np
from scipy.interpolate import splprep,splev
U='/mnt/user-data/uploads/'; S='/home/claude/w/y/sb/'
K=(2724/2576)*(1320/900)   # shown -> photo
def px(pts,panel): return [((x*2724/2576-4-panel*908)*1320/900,(y*2724/2576-4)*1320/900+350) for x,y in pts]
def cut(f,pts,out,smooth=0):
    a=cv2.imread(U+f); p=np.float32(pts); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4)
    m=cv2.erode(m,np.ones((3,3))); m=cv2.GaussianBlur(m,(0,0),1.2); x0,y0=np.maximum(p.min(0).astype(int)-4,0); x1,y1=p.max(0).astype(int)+5
    cv2.imwrite(out,np.dstack([a,m])[y0:y1,x0:x1]); print(out,x1-x0,y1-y0)
# box in perspective and its front face, straightened
cut('d451d0d6-image.jpg',px([(1720,378),(1776,304),(1821,239),(2366,302),(2318,534),(2303,656),(1720,569)],2),S+'box.png')
a=cv2.imread(U+'d451d0d6-image.jpg')
# front face: from the left margin that mirrors the right-hand one
q=np.float32(px([(1722,449),(2317,535),(2302,654),(1722,567)],2)); H=cv2.getPerspectiveTransform(q,np.float32([[0,0],[1240,0],[1240,250],[0,250]])); cv2.imwrite(S+'front.png',cv2.warpPerspective(a,H,(1240,250),flags=cv2.INTER_LANCZOS4))
bag=[(268,242),(303,247),(318,242),(342,205),(362,165),(387,131),(415,121),(450,121),(483,131),(508,161),(542,205),(577,247),(603,266),(640,262),(668,264),(675,290),(682,340),(690,400),(700,470),(708,540),(708,640),(705,686),(600,693),(450,697),(330,699),(250,695),(194,688),(178,600),(164,540),(171,475),(196,405),(222,330),(246,270)]
cut('3b941aac-image.jpg',px(bag,0),S+'bag.png')
