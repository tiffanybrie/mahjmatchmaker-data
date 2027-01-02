import sys; sys.path.insert(0,'/home/claude/sbf')
src=open('/home/claude/sbf/build.py').read(); exec(src[:src.index("I=dict(edge=False")])
from warp import H
import subprocess
pts=[(93,118),(763,83),(776,1150),(115,1175)]; im=Image.open(O+'gd.png').crop((740,1030,960,1350)); im.save(O+'c-r2.png'); subprocess.run(['python3',R+'scripts/albumcard/enlarge.py','art',O+'c-r2.png',O+'e-r2.png','1900'],check=True,cwd='/home/claude/md')
e=Image.open(O+'e-r2.png').convert('RGB'); s=e.width/880; M=70
e.transform((760,1140),Image.PERSPECTIVE,H([(M,M),(M+620,M),(M+620,M+1000),(M,M+1000)],[(x*s,y*s) for x,y in pts]),Image.BICUBIC).save(O+'w-r2.png')
g=put(gap,load('r2'),[(78,44,210,200)],edge=False,small=300,thr=.24,hole=False,grow=2)
g=put(g,load('dragon'),[(128,120,594,870)],cuts=[cv(0,0,[(283,0),(390,0),(390,190),(287,190)])])
p=R+'assets/tiles/faces/sunday-blues/cut/dragon-red.png'; Image.fromarray(np.dstack([np.clip(g,0,255),al]).astype('uint8')).save(p)
