import sys,os,subprocess,shutil
from mk import *
k=sys.argv[1]; html(k); fd=f'fr-{k}'; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
P=[subprocess.Popen(['python3','half.py',k,str(i),fd]) for i in (0,1)]; [p.wait() for p in P]
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',fd+'/%05d.jpg','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',f'send/{k}-reel.mp4'],check=True); shutil.rmtree(fd)
