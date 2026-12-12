"""FYM 1.25.22: real back patches cut from the listing photos with builder/table_view/patch_sheet_nov20.py sheet() (2x2 feather-blended sheet of real back crops). Boxes = hand-checked back faces (slab upright/flat, or the sparkle backs in the pile)."""
import json,sys,io,numpy as np
_H=__import__('os').path.dirname(__import__('os').path.abspath(__file__))
sys.path.insert(0,_H+'/../table_view');sys.path.insert(0,_H)
from patch_sheet_nov20 import sheet
from PIL import Image
from maven12522_cut import IMG,PHOTO,bgmask,square
# slug: (gallery image index, back box) chosen by closest match of the patch to the set's measured colour (config/fym-adds-dec11-v12521.json 'tc'):
# the face-on back of the standing tile is in shadow (dE up to 24 off), the lit flat back/top of the lying tile or a lit region matches (dE 2-13). mode: slab = hand-checked box, auto = largest lit rectangle of pixels within dE16 of tc.
SL={
  'maven-teal-blue': (0, [300, 700, 520, 890]),  # slab dE 8.8 #005c7e
  'maven-turquoise': (0, [896, 880, 1180, 1044]),  # auto dE 5.0 #25b5b0
  'maven-black': (0, [412, 264, 544, 476]),  # auto dE 2.4 #222226
  'maven-lavender': (0, [384, 800, 508, 1100]),  # auto dE 10.2 #997dcf
  'maven-light-pink': (0, [360, 760, 496, 1120]),  # auto dE 3.6 #f0aab1
  'maven-mauve': (0, [360, 740, 540, 1104]),  # auto dE 4.1 #b97b81
  'maven-dark-pink': (0, [920, 992, 1172, 1056]),  # auto dE 10.3 #e56283
  'maven-butterscotch-yellow': (0, [448, 804, 600, 1104]),  # auto dE 7.7 #f5b800
  'maven-green': (0, [132, 256, 276, 332]),  # auto dE 3.5 #00a24e
  'maven-light-blue': (2, [464, 812, 612, 1088]),  # auto dE 11.4 #01a6de
  'maven-dark-pink-magenta-sparkle': (0, [490, 215, 700, 500]),  # slab dE 11.9 #d31874
  'maven-burgundy-classic': (1, [856, 984, 1084, 1264]),  # auto dE 3.6 #632324
  'maven-green-classic': (1, [848, 908, 1124, 1252]),  # slab dE 2.3 #17813c
  'maven-butter-yellow': (2, [368, 820, 460, 1160]),  # auto dE 7.2 #f2e385
  'maven-deep-sky-blue': (0, [460, 804, 548, 1088]),  # auto dE 13.1 #0083e2
  'maven-mint-green-sparkle': (0, [432, 760, 592, 1060]),  # auto dE 3.2 #01b98e
  'maven-light-blue-sparkle': (1, [866, 882, 1178, 1242]),  # hero dE 5.6 #61a0e4
  'maven-mediterranean-blue-sparkle': (1, [972, 1056, 1108, 1128]),  # auto dE 2.4 #0277e2
  'maven-black-with-pink-ink': (0, [740, 1250, 1340, 1440]),  # slab dE 1.0 #1a1b1d
  'maven-blue-gray': (0, [470, 800, 650, 1070]),  # slab dE 2.2 #89c1cf
  'maven-emerald-jade-green': (0, [532, 856, 592, 1112]),  # auto dE 5.1 #0a603c
  'maven-bubble-gum-pink': (0, [416, 804, 544, 1100]),  # auto dE 5.3 #f2b1bf
  'maven-tangerine-orange': (0, [400, 820, 600, 1100]),  # slab (the lying tile top is only 84 px high: blotchy)
  'maven-royal-blue': (0, [976, 1080, 1128, 1180]),  # auto dE 10.7 #0052a4
  'maven-red': (0, [408, 892, 564, 1216]),  # auto dE 9.2 #96011b
}
def windows(b,m=.15):
    x0,y0,x1,y1=b;w=x1-x0;h=y1-y0
    if w>h*1.15:   # landscape (flat back): four windows along it, each rotated 90 degrees (r flag of patch_sheet_nov20.sheet)
        m=.06;x0+=m*w;x1-=m*w;y0+=m*h;y1-=m*h;w=x1-x0;h=y1-y0;ww=max(min(w,1.55*h)*.8,10)
        return [[int(x0+(w-ww)*k/3),int(y0),int(x0+(w-ww)*k/3+ww),int(y1),1] for k in range(4)]
    x0+=m*w;x1-=m*w;y0+=m*h;y1-=m*h;w=x1-x0;h=y1-y0;ww=.7*w;hh=min(h,ww*1.55)
    return [[int(x0),int(y0),int(x0+ww),int(y0+hh)],[int(x1-ww),int(y0),int(x1),int(y0+hh)],[int(x0),int(y1-hh),int(x0+ww),int(y1)],[int(x1-ww),int(y1-hh),int(x1),int(y1)]]
def build(s):
    i,b=SL[s];boxes=windows(b)
    return sheet(IMG+f'{s}_{i}.jpg',boxes,tw=130,th=200,ov=44,inset=0),boxes
