import sys,os,json,subprocess,shutil,time
from mk import *
k=sys.argv[1]; t0=time.time(); html(k); fd=f'fr-{k}'; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
open('half.py','w').write('''
import sys; from mk import *
k,i,fd=sys.argv[1],int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b,g=openp(p,k); N=round(g.evaluate('TOTAL')*30)
    for n in range(i,N,2): g.evaluate(f'render({n/30})'); g.screenshot(path=f'{fd}/{n:05d}.jpg',type='jpeg',quality=94)
    b.close()
''')
P=[subprocess.Popen(['python3','half.py',k,str(i),fd]) for i in (0,1)]; [p.wait() for p in P]
D=f'/home/claude/mahjmatchmaker-data/assets/social/album-reels-2027/{k}'; os.makedirs(D,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',fd+'/%05d.jpg','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',f'{D}/{k}-reel.mp4'],check=True)
shutil.copy(f'cv/{k}-cover.jpg',D); import cap_txt; open(D+'/caption.txt','w').write(cap_txt.cap(k)[0])
with sync_playwright() as p: b,g=openp(p,k); st=g.evaluate('STARTS'); tot=g.evaluate('TOTAL'); b.close()
json.dump({'set':k,'brand_wide':True,'layout_skip':[f'{k}-cover.jpg'],'end_card_at':round(st[-1][1]-.1,1),'source':'scripts/social/album_reels_2027/year.html','phone':next([x[1],st[i+1][1]] for i,x in enumerate(st) if x[0]=='app'),'style':spec(k)['style'],'first':spec(k)['first'],'length':round(tot,1)},open(D+'/preflight.json','w')); shutil.rmtree(fd)
print(k,round(tot,1),'s, took',round(time.time()-t0),os.path.getsize(f'{D}/{k}-reel.mp4')//1000000,'MB',flush=True)
