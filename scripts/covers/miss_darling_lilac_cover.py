"""Miss Darling Lilac cover: same layout as the approved Cameo Blue cover (half backs, half faces, one tile size, see-through white box)."""
import os,subprocess
from PIL import Image
R='/home/claude/mahjmatchmaker-data/'; F=R+'assets/tiles/faces/miss-darling-lilac/'; S=2; im=Image.new('RGB',(1080*S,1350*S),(112,92,140))
cw,ch,g,ox,sp=195*S,270*S,5*S,-45*S,675*S
def put(p,c,y):
    t=Image.open(p).crop((30,0,690,960)).resize((cw-g,ch-g),Image.LANCZOS); im.paste(t,(ox+c*cw+g//2,y+g//2),t)
for y in (sp-3*ch,sp-2*ch,sp-ch):
    for c in range(6): put(F+'back.png',c,y)
rows=[['dot-3','bam-1','crak-4','joker-urn','crak-1','dot-5'],['flower-roses-pink','dot-1','joker-hat','bam-4','joker-tassel','flower-tulip-vase'],['dragon-red','bam-9','joker-lady','crak-6','flower-hydrangea','wind-east']]
for r,row in enumerate(rows):
    for c,k in enumerate(row): put(F+'clean/'+k+'.png',c,sp+r*ch)
im.save('/home/claude/lil/bg.png')
env=dict(os.environ,PANEL_ALPHA='.88',COVER_DARK_FILTER='filter:brightness(0) invert(24%) sepia(38%) saturate(1900%) hue-rotate(222deg) brightness(88%)')
from PIL import ImageOps
import numpy as np
lg=Image.open('/home/claude/cb/logo-navy.png').convert('RGBA'); a=np.asarray(lg).copy(); a[...,:3]=(72,58,140); Image.fromarray(a).save('/home/claude/lil/logo.png')
subprocess.run(['python3',R+'scripts/covers/album_cover_back.py','/home/claude/lil/bg.png','/home/claude/lil/logo.png','124','<span style="font:700 44px/1.5 Montserrat;letter-spacing:.06em;display:block;margin-bottom:12px">MISS DARLING</span><span>Lilac</span><br>Tiles','255,255,255',R+'assets/covers/drafts-dec19/miss-darling-lilac-cover.jpg','50% 50%','#483a8c','0','dark'],env=env,check=True)
