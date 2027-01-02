from PIL import Image
import numpy as np,subprocess,os
R='/home/claude/mahjmatchmaker-data/'; O='/home/claude/sbf/'
def H(d,s):
    A=[];b=[]
    for (x,y),(u,v) in zip(d,s): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(b,float))
T={'dragon':(1,[(574.5,240),(675,249),(647,446),(531,426)]),'crane':(1,[(725,412),(905,468),(823,708),(661.8,654)]),'turtle':(2,[(788,315),(773.4,381.7),(665,362),(679.5,295.5)]),'J':(2,[(652,645.4),(709.5,614),(758,705.6),(700.6,737)]),
'north':(1,[(196,219.5),(291,287.5),(155,412.5),(50,337.5)]),'lotus':(2,[(595,722.4),(657,708),(679,808),(617,822.6)]),'lotus1':(1,[(136.3,479.4),(269.6,494),(220,704.4),(86.7,689.6)]),'bam5':(4,[(705,370),(778.7,326.7),(915.7,424.6),(842,468)]),'dot8':(1,[(299,113),(423,110),(430,296),(301,302.4)]),'bam7':(2,[(803,686),(865,711.8),(830,809.6),(768,784)])}
FW,FH=620,1000; M=70
def go():
    L=[]
    for k,(n,q) in T.items():
        im=Image.open(R+f'assets/albums/sunday-blues/page/sunday-blues-tiles-{n}.jpg').convert('RGB')
        xs=[p[0] for p in q]; ys=[p[1] for p in q]; x0,y0=int(max(0,min(xs)-12)),int(max(0,min(ys)-12)); c=im.crop((x0,y0,int(min(999,max(xs)+12)),int(min(999,max(ys)+12))))
        f,e=O+f'c-{k}.png',O+f'e-{k}.png'; c.save(f)
        if not os.path.exists(e): subprocess.run(['python3',R+'scripts/albumcard/enlarge.py','art',f,e,str(max(c.size)*6)],check=False,cwd='/home/claude/md' if os.path.isdir('/home/claude/md') else R)
        b=Image.open(e).convert('RGB') if os.path.exists(e) else c.resize((c.width*6,c.height*6),3); sx=b.width/c.width; sy=b.height/c.height
        src=[((x-x0)*sx,(y-y0)*sy) for x,y in q]
        o=b.transform((FW+2*M,FH+2*M),Image.PERSPECTIVE,H([(M,M),(M+FW,M),(M+FW,M+FH),(M,M+FH)],src),Image.BICUBIC); o.save(O+f'w-{k}.png'); L.append(o)
    S=Image.new('RGB',(5*390,2*580))
    for i,o in enumerate(L): S.paste(o.resize((380,570)),(390*(i%5),580*(i//5)))
    S.save('/tmp/w.png')
if __name__=='__main__': go()
