"""FYM 1.25.17 (Dec 10 2026, Tiffany 2:36am): The Kerry (Betty June & Jeannette) gets the brand's own flat photo (true colours;
the old m/1985.webp was a too-saturated digital render). Photo-only change on top of the live fast-load 1.25.16.
Mechanics (no new pinned chunk): the full photo is an inline MC seed (special single file m/9900xx, the same way as OMM Lily/Starling),
the thumbnail is a new IMG key set right after the fast-load runtime (a new key, so chunk 81's old thumb can never overwrite it).
M.f0/th0 keep the old photo; M.ms re-measured from the new photo (v98_matflat kmeans_sw); colour families (mf/mt/sh) unchanged.
Usage: python3 kerry_photo.py <build_dir> <repo>   (patches <build_dir>/index.html in place; idempotent)"""
import sys, io, json, base64, re
import numpy as np
from PIL import Image
from sklearn.cluster import KMeans
from skimage.color import rgb2lab, lab2rgb
B, REPO = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/') + '/'
P = B + '/index.html'; h = open(P).read()
KEY = 'www.etsy.com/listing/4493549326/the-kerry-mahjong-mat-watercolor-pink'
F, TH = 'm/990010.webp', 'mt1710kerry'
def kmeans_sw(im, k=8, minw=.03):   # same as v98_matflat
    a = np.asarray(im.convert('RGB').resize((72, 72))).astype(float).reshape(-1, 3) / 255; a = a[~(a.min(1) > .94)]
    L = rgb2lab(a.reshape(-1, 1, 3)).reshape(-1, 3); km = KMeans(n_clusters=k, n_init=3, random_state=0).fit(L)
    cnt = np.bincount(km.labels_, minlength=k) / len(L); out = []
    for j in np.argsort(-cnt):
        if cnt[j] < minw: continue
        rgb = np.clip(lab2rgb(km.cluster_centers_[j].reshape(1, 1, 3)).reshape(3), 0, 1)
        out.append(['#%02x%02x%02x' % tuple(int(round(x * 255)) for x in rgb), round(float(cnt[j]), 3)])
    return out
if F in h: print('Kerry photo already patched')
else:
    im = Image.open(REPO + 'assets/mats/betty-june-jeannette-the-kerry-brand-dec10-square.jpg').convert('RGB')
    big = im.resize((800, 800), Image.LANCZOS); b = io.BytesIO(); big.save(b, 'WEBP', quality=86, method=6)
    th = im.resize((150, 150), Image.LANCZOS); tb = io.BytesIO(); th.save(tb, 'WEBP', quality=72, method=6)
    FULL = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
    THU = 'data:image/webp;base64,' + base64.b64encode(tb.getvalue()).decode()
    i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
    m = D['mats'][KEY]; assert m['n'] == 'The Kerry' and m['f'] == 'm/1985.webp', m.get('f')
    m['f0'], m['th0'] = m['f'], m['th']; m['f'], m['th'], m['w'], m['h'] = F, TH, 800, 800
    m['ms'] = kmeans_sw(big); m['w1710'] = 'brand photo Dec 10'
    h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
    a = 'MC["m/990001.webp"]='; assert h.count(a) == 1
    h = h.replace(a, 'MC[' + json.dumps(F) + ']=' + json.dumps(FULL) + ';' + a, 1)
    # thumbnail: right after the fast-load runtime script (window.IMG exists from there on)
    k = h.index('/*FYMLAZY*/'); k = h.index('</script>', k) + len('</script>')
    h = h[:k] + '<script>/*kerry1710*/window.IMG[' + json.dumps(TH) + ']=' + json.dumps(THU) + ';</script>' + h[k:]
    assert h.count('Find Your Mat-ch 1.25.16') == 1; h = h.replace('Find Your Mat-ch 1.25.16', 'Find Your Mat-ch 1.25.17')
    open(P, 'w').write(h); print('patched', P, 'ms', m['ms'][:4], 'full KB', len(b.getvalue()) // 1024, 'thumb KB', len(tb.getvalue()) // 1024)
# Same release (Main, Dec 10 ~3am): unhide Mahj Squad Pink Floral Chinoiserie (Tiffany added it to the Year of the Goat album tonight).
# Store read Dec 10 (mahjsquadshop.com product .js): available, $90, vendor Mahj Squad (not a Collective resale). Hidden since Oct 20 for a
# corner-crop photo (patch_round2.py partial_crop): the brand still has no flat full-mat photo, so Table view = C (greyed) with the usual reason.
h = open(P).read(); i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
PFC = 'mahjsquadshop.com/pink-chinoiserie-mahjong-mat-pink-floral-neoprene-mahjongg-mat-pink-chintz-mahj-mat-colorful-floral-mahj-ongg-mat-spring-1'
pm = D['mats'][PFC]; assert pm['n'] == 'Pink Floral Chinoiserie'
if pm.get('hid'):
    pm.pop('hid'); pm['unhid'] = 'dec10-v12517'
    D['tv']['cls'][PFC] = 'C'; D['tv']['why'][PFC] = 'no flat, top-down photo of this mat yet.'; D['tv']['pm'][PFC] = [90.0, 81.0, 1]
    h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]; open(P, 'w').write(h); print('unhid Pink Floral Chinoiserie')
# Tile order (D.tso, gate [168]): re-run the standard tilerank so the unhidden mat gets a list and The Kerry is ranked on its true colours
# (Dec 10 check: only these two mats' D.tso entries change; everything else in D is identical).
import subprocess
subprocess.run([sys.executable, REPO + 'builder/fym_fix_nov07/tilerank_v118.py', B], check=True)
