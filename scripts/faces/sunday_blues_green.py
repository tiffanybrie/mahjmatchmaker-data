import sys,subprocess; sys.path.insert(0,'/home/claude/sbf')
src=open('/home/claude/sbf/build.py').read(); exec(src[:src.index("I=dict(edge=False")])   # helpers only
from warp import H
q=[(503.75,1096.5),(680.5,1090.75),(690.75,1363.75),(520.5,1371)]; im=Image.open(O+'gd.png'); b=(485,1075,712,1390); c=im.crop(b); c.save(O+'c-green.png')
subprocess.run(['python3',R+'scripts/albumcard/enlarge.py','art',O+'c-green.png',O+'e-green.png','1900'],check=True,cwd='/home/claude/md')
e=Image.open(O+'e-green.png').convert('RGB'); s=e.width/c.width; M=70
e.transform((760,1140),Image.PERSPECTIVE,H([(M,M),(M+620,M),(M+620,M+1000),(M,M+1000)],[((x-b[0])*s,(y-b[1])*s) for x,y in q]),Image.BICUBIC).save(O+'w-green.png')
g=load('green'); t=put(gap,g,[(78,44,210,200)],edge=False,small=300,thr=.24,hole=False,grow=2); t=put(t,g,[(160,150,570,850)],thr=.2,edge=False,small=2000,grow=2,cuts=[[(0,360),(172,360),(172,640),(0,640)]])
# the photo is in shade: lift the blues to match the other cut-outs' light, tile body untouched
Image.fromarray(np.dstack([np.clip(t,0,255),al]).astype('uint8')).save(O+'T-dragon-green.png')
S=Image.new('RGB',(1180,790),'#dfe7ee')
for i,f in enumerate((O+'T-dragon-green.png',R+'assets/tiles/faces/sunday-blues/cut/dragon-red.png')): a=Image.open(f).resize((570,760),3); S.paste(a,(590*i+5,15),a)
S.save('/tmp/gr.png')
