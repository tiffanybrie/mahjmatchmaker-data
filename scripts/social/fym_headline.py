"""Find *Your* Mat-ch headline line, drawn with ONE baseline (Tiffany Dec 6 7:02pm: "Your is constantly not aligned and I'm sick of giving
this feedback"). Caprasimo for 'Find' and 'Mat-ch', Playfair Display 700 italic for 'Your', all three drawn with anchor 'ls' on the same
baseline y, 'Your' sized so its x-height matches Caprasimo's. Every reel / cover / slide that writes the name in pixels uses draw_fym().
check_baseline() is the gate: it fails when 'Your' sits off the shared baseline by more than 2 px."""
import os
from PIL import ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
CAP = R + 'assets/fonts/CaprasimoMM.ttf'; PF = R + 'assets/fonts/PlayfairDisplay-BoldItalic.ttf'
def fonts(size):
    c = ImageFont.truetype(CAP, size)
    xh_c = c.getbbox('x', anchor='ls'); xh_c = -xh_c[1]
    s = size
    while True:
        p = ImageFont.truetype(PF, s); xh = -p.getbbox('x', anchor='ls')[1]
        if xh >= xh_c or s > size * 2: return c, p
        s += 1
def width(size, pre='Find ', post=' Mat-ch'):
    c, p = fonts(size); return c.getlength(pre) + p.getlength('Your') + c.getlength(post)
def draw_fym(d, cx, baseline, size, fill, pre='Find ', post=' Mat-ch'):
    c, p = fonts(size); x = cx - width(size, pre, post) / 2
    d.text((x, baseline), pre, font=c, fill=fill, anchor='ls'); x += c.getlength(pre)
    d.text((x, baseline), 'Your', font=p, fill=fill, anchor='ls'); x += p.getlength('Your')
    d.text((x, baseline), post, font=c, fill=fill, anchor='ls')
def check_baseline(img, box, fill, tol=2):
    """box = (x0,y0,x1,y1) around the line; returns (ok, bottoms) comparing the lowest ink row of 'Find', 'Your' (no descender) and 'Mat-ch'
    split in thirds by ink columns."""
    import numpy as np
    a = np.asarray(img.convert('RGB').crop(box)).astype(int); m = (np.abs(a - np.array(fill)).sum(2) < 90)
    cols = np.where(m.any(0))[0]; segs = np.split(cols, np.where(np.diff(cols) > 18)[0] + 1)
    bots = [int(np.where(m[:, s].any(1))[0].max()) for s in segs if len(s) > 4]
    return (max(bots) - min(bots) <= tol if bots else False), bots
