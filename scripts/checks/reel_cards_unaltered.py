#!/usr/bin/env python3
"""Every match card used in a reel must be the finished album card, untouched, code line included.
Tiffany Jan 2 2027: the code is ALWAYS on the match card; only the caption explains a no-code brand.
Usage: reel_cards_unaltered.py <set> <folder of <set>-<i>.jpg> ; <i> counts the album order the reel used (idx json optional)."""
import sys,json,os,glob
import numpy as np
from PIL import Image
def main(k,d):
    R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
    m=json.load(open(R+f'assets/cards/{k}/manifest.json')); m=m.get('cards',m) if isinstance(m,dict) else m
    def band(im): im=im.convert('RGB').resize((1080,1350),Image.LANCZOS); return np.asarray(im.crop((0,1235,1080,1350)).resize((216,23))).astype(float)
    src=[(c['file'],band(Image.open(R+f'assets/cards/{k}/'+c['file'])),np.asarray(Image.open(R+f'assets/cards/{k}/'+c['file']).convert('RGB').resize((54,68))).astype(float)) for c in m]
    bad=[];F=sorted(glob.glob(d+f'/{k}-[0-9]*.jpg'))
    for f in F:
        im=Image.open(f); t=np.asarray(im.convert('RGB').resize((54,68))).astype(float); n,b,_=min(src,key=lambda x:np.abs(x[2]-t).mean())
        e=np.abs(band(im)-b).mean()
        if e>6: bad.append((os.path.basename(f),n,round(e,1)))
    print('FAIL: code line altered on',bad) if bad else print(f'PASS: {len(F)} cards, code line untouched')
    return 1 if bad or not F else 0
if __name__=='__main__': sys.exit(main(*sys.argv[1:3]))
