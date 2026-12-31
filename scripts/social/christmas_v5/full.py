import sys,os,json,subprocess,shutil,re,glob
from rn import *
k=sys.argv[1]; html(k); fd=f'/home/claude/w/x/fr-{k}'; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
code='''
import sys; from rn import *
k,i,fd=sys.argv[1],int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b,g=openp(p,k); N=round(g.evaluate('TOTAL')*30)
    for n in range(i,N,2): g.evaluate(f'render({n/30})'); g.screenshot(path=f'{fd}/{n:05d}.jpg',type='jpeg',quality=95)
    b.close()
'''
open('half.py','w').write(code); P=[subprocess.Popen(['python3','half.py',k,str(i),fd]) for i in (0,1)]; [p.wait() for p in P]
D=f'/home/claude/mahjmatchmaker-data/assets/social/christmas-2026/v5/{k}'; os.makedirs(D,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',fd+'/%05d.jpg','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',f'{D}/{k}-reel.mp4'],check=True)
shutil.copy(f'cv/{k}-cover.jpg',D)
# caption: hers from HQ, count + code line brought up to date
caps={}
for l in open(max(glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-1798701111235*'))):
    try:x=json.loads(l[l.find('{'):])
    except: continue
    caps[x['id']]=x['data'].get('caption','')
i=[c for c in caps if (('12days' in c) or c.startswith('2026-12-30-christmas')) and c.endswith('holly-jolly' if k=='holly-jolly-red' else k)][0]; c=caps[i]; n=spec(k)['n']
c=re.sub(r"Save at (.+?) with code MAHJMATCH!",r"\1 discount code MAHJMATCH",c)
c=re.sub(r"\d+ holiday mahjong mats, with rack picks for each one\.",f"She has her pick of {n} holiday mahjong mats, with rack picks for every date.",c)
if k=='december-1994': c=c.replace('for every date.','for every date. Our discount code MAHJMATCH saves on her partner mats and racks.')
assert 'She has' in c and 'discount code MAHJMATCH' in c,c
open(D+'/caption.txt','w').write(c)
with sync_playwright() as p:
    b,g=openp(p,k); st=g.evaluate('STARTS'); b.close()
m={'set':k,'brand_wide':True,'layout_skip':[f'{k}-cover.jpg'],'end_card_at':round(st[-1][1]-.1,1),'hq':i,'source':'scripts/social/christmas_v5/holi.html','style':spec(k)['style']}
if k=='december-1994': m['no_code_on_face']='Sunday Mahjong takes no code of ours'
json.dump(m,open(D+'/preflight.json','w')); shutil.rmtree(fd)
