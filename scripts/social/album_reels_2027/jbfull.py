import sys,os,json,subprocess,shutil
from mk import openp
from playwright.sync_api import sync_playwright
k='jbr'; fd='fr-jb'
if len(sys.argv)>1:
    i=int(sys.argv[1])
    with sync_playwright() as p:
        b,g=openp(p,k); N=round(g.evaluate('TOTAL')*30)
        for n in range(i,N,2): g.evaluate(f'render({n/30})'); g.screenshot(path=f'{fd}/{n:05d}.jpg',type='jpeg',quality=94)
        b.close()
    sys.exit()
shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd); P=[subprocess.Popen(['python3','jbfull.py',str(i)]) for i in (0,1)]; [x.wait() for x in P]
R='/home/claude/mahjmatchmaker-data/'; D='send/'
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',fd+'/%05d.jpg','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',D+'january-blues-intro-reel.mp4'],check=True)
