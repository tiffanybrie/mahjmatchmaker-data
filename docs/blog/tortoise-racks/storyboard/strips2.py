import cv2, numpy as np
from PIL import Image
def warp(f,q,w,h):
    a=cv2.cvtColor(np.array(Image.open(f).convert('RGB')),cv2.COLOR_RGB2BGR); M=cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[w,0],[w,h],[0,h]])); return Image.fromarray(cv2.cvtColor(cv2.warpPerspective(a,M,(w,h),flags=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB))
k=1600/740
warp('src/tdt9.img',[[160*k,628*k],[634*k,484*k],[640*k,545*k],[178*k,682*k]],1400,240).save('b/r/tdt.webp',quality=86)
Image.open('mth_look.png').resize((1400,556)).crop((0,60,1400,540)).resize((1400,300)).save('b/r/mth.webp',quality=86)
s=920/695
warp('src/house1.img',[[90+24*s,860+75*s+0],[90+722*s,860+62*s],[90+722*s,860+152*s],[90+24*s,860+160*s]],1400,210).save('b/r/house.webp',quality=86)
def clear(f,q,n):
    p=warp(f,q,1400,70).convert('RGB'); H=210; im=Image.new('RGB',(1400,H)); g=np.zeros((H,1400,3),np.float32)
    for y in range(H): g[y]= [232-18*np.sin(y/H*6.3),238-14*np.sin(y/H*6.3),242-10*np.sin(y/H*6.3)]
    g[118:124]=[255,255,255]; g[124:130]=[196,204,210]; g[-6:]=[206,213,219]; im=Image.fromarray(g.astype('uint8')); im.paste(p,(0,0)); im.save(f'b/r/{n}.webp',quality=86)
e=1600/740
clear('src/mfma.img',[[92*e,300+(908-862)*e],[597*e,300+2*e],[597*e,300+22*e],[92*e,300+58*e]],'mfca')
# tortoise: top bar of the sticker
clear('src/mfmt.img',[[80/260*1600,(348-284+4)/260*1600],[198/260*1600,(338-284)/260*1600],[198/260*1600,(344-284)/260*1600],[80/260*1600,(355-284+2)/260*1600]],'mfct')
im=Image.new('RGB',(1420,1500),'#bcd'); y=5
for n in('tdt','mth','house','mfca','mfct'): a=Image.open(f'b/r/{n}.webp').convert('RGB'); im.paste(a,(10,y)); y+=a.height+10
im.crop((0,0,1420,y)).save('look.jpg')
