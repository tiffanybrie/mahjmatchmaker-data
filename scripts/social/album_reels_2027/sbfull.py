import sys,os,json,subprocess,shutil
from mk import openp
from playwright.sync_api import sync_playwright
k='sunday-blues'; fd='fr-sb'
if len(sys.argv)>1:
    i=int(sys.argv[1])
    with sync_playwright() as p:
        b,g=openp(p,k); N=round(g.evaluate('TOTAL')*30)
        for n in range(i,N,2): g.evaluate(f'render({n/30})'); g.screenshot(path=f'{fd}/{n:05d}.jpg',type='jpeg',quality=94)
        b.close()
    sys.exit()
shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd); P=[subprocess.Popen(['python3','sbfull.py',str(i)]) for i in (0,1)]; [x.wait() for x in P]
R='/home/claude/mahjmatchmaker-data/'; D=R+'assets/social/sunday-blues-launch/reel/'; os.makedirs(D,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',fd+'/%05d.jpg','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',D+'sunday-blues-reel.mp4'],check=True)
shutil.copy('cv/sunday-blues-cover.jpg',D); shutil.copy(R+'assets/social/sunday-blues-launch/reel-caption.txt',D+'caption.txt')
with sync_playwright() as p: b,g=openp(p,k); st=g.evaluate('STARTS'); tot=g.evaluate('TOTAL'); b.close()
a=[x[0] for x in st].index('app')
json.dump({'set':k,'brand_wide':True,'layout_skip':['sunday-blues-cover.jpg'],'no_code_on_face':'Sunday Mahjong takes no code of ours','end_card_at':round(st[-1][1]-.1,1),'source':'scripts/social/album_reels_2027/sb.html','phone':[st[a][1],st[a+1][1]],'length':round(tot,1)},open(D+'preflight.json','w')); print(tot)
