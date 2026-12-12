"""FYM 1.25.22 (Dec 11 2026): Mah Jongg Maven tile photos + REAL Table-view back patches for the 25 sets of 1.25.21 (Tiffany Dec 11 6:53pm: tiny tiles on a big backdrop; walls flat colour).
Usage: python3 maven12522.py <build_dir>   (build_dir/index.html = the UNPINNED 1.25.21 build: still holds V12521PIN/ placeholders)
Writes <build_dir>/t12522/<slug>.jpg (1000x1000), swaps the 25 photo URLs to V12522PIN/t12522/, rewrites D.tv.backs[slug] = {b: median of the patch, p: real patch (webp, inline)},
rebuilds the 25 pile thumbs (window.IMG keys p12521...) from the new photos, footer 1.25.22; repo records (config/tableview-back-colors.json, builder/fym_flags/tile_photo_flags.json, config/fym-maven-12522.json)."""
import sys, os, io, json, base64, hashlib, re
from PIL import Image
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import maven12522_cut as CUT, maven12522_patch as PAT
REPO = os.path.abspath(os.path.join(HERE, '..', '..')) + '/'
B = os.path.abspath(sys.argv[1]); P = B + '/index.html'
SPEC = json.load(open(REPO + 'config/fym-adds-dec11-v12521.json'))['tiles']
dec = json.JSONDecoder()
h = open(P).read(); i = h.index('const D=') + 8; D, e = dec.raw_decode(h[i:]); end = e + i
assert h.count('Find Your Mat-ch 1.25.21') == 1
os.makedirs(B + '/t12522', exist_ok=True)
T, TV = D['tiles'], D['tv']; rec = {}
def webp(im, q): b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6); return b.getvalue()
for x in SPEC:
    slug, key = x['slug'], x['key']; assert T[key]['add'] == 'dec11-v12521'
    i0, mode = CUT.PHOTO[slug]
    im = Image.open(CUT.IMG + f'{slug}_{i0}.jpg').convert('RGB')
    if mode == 'tight': ph = CUT.square(im, CUT.bgmask(im))
    elif mode[0] == 'bbox': ph = CUT.square(im, mode[1:])
    else: ph = im.crop(mode[1:]).resize((1000, 1000), Image.LANCZOS)
    ph.save(f'{B}/t12522/{slug}.jpg', quality=88)
    T[key]['full'] = f'V12522PIN/t12522/{slug}.jpg'; T[key]['src'] = f'assets/tiles/maven22/src/{slug}_{i0}.jpg'
    pat, boxes = PAT.build(slug); pb = webp(pat, 80); med = np.median(np.asarray(pat).reshape(-1, 3), 0)
    open(f'{B}/t12522/patch-{slug}.webp', 'wb').write(pb)   # a FILE (jsDelivr), not inline: the two sparkle sheets are 20 KB each and the inline version took the first screen over gate [175] 2 MB
    bk = {'b': '#%02x%02x%02x' % tuple(int(v) for v in med), 'p': f'V12522PIN/t12522/patch-{slug}.webp'}
    TV['backs'][slug] = bk
    PK = 'p12521' + hashlib.md5(slug.encode()).hexdigest()[:10]; assert T[key]['pile'] == PK
    sq = ph.resize((120, 120), Image.LANCZOS); new = "data:image/webp;base64," + base64.b64encode(webp(sq, 38)).decode()
    m = re.search(r'window\.IMG\["' + PK + r'"\]="data:image/webp;base64,[^"]+"', h); assert m, PK
    h = h[:m.start()] + 'window.IMG["' + PK + '"]="' + new[:] + '"' + h[m.end():]
    rec[slug] = {'photo_src': f'{slug}_{i0}.jpg', 'photo_mode': mode if mode == 'tight' else list(mode), 'patch_src': f'{slug}_{PAT.SL[slug][0]}.jpg', 'patch_boxes': boxes, 'patch_b': bk['b'], 'patch_bytes': len(pb)}
    # D was parsed before the IMG edit above; re-dump D at the end (the IMG block is outside D)
# the IMG edits changed offsets: re-locate D
i2 = h.index('const D=') + 8; _, e2 = dec.raw_decode(h[i2:]); end2 = e2 + i2
h = h[:i2] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end2:]
h = h.replace('Find Your Mat-ch 1.25.21', 'Find Your Mat-ch 1.25.22', 1)
open(P, 'w').write(h)
json.dump({'_about': '1.25.22 Maven photo + back-patch sources (builder/fym_fix_dec11/maven12522.py)', 'sets': rec}, open(REPO + 'config/fym-maven-12522.json', 'w'), indent=1)
BC = json.load(open(REPO + 'config/tableview-back-colors.json'))
for x in SPEC: BC[x['slug']] = {'back': TV['backs'][x['slug']]['b'], 'src': 'Dec 11 v12522: real back patch cut from the Maven listing photo (' + rec[x['slug']]['patch_src'] + ')'}
json.dump(BC, open(REPO + 'config/tableview-back-colors.json', 'w'), indent=1, ensure_ascii=False)
TF = json.load(open(REPO + 'builder/fym_flags/tile_photo_flags.json'))
for x in SPEC:
    TF[x['slug']]['photo'] = f"V12522PIN/t12522/{x['slug']}.jpg"; TF[x['slug']]['note'] = 'Dec 11 v12522: Maven listing photo (' + rec[x['slug']]['photo_src'] + '), tiles fill ~83% of the frame or frame-filling pile; colour untouched'
json.dump(TF, open(REPO + 'builder/fym_flags/tile_photo_flags.json', 'w'), indent=1, ensure_ascii=False)
print('done', len(SPEC), 'sets; patch bytes total', sum(r['patch_bytes'] for r in rec.values()))
