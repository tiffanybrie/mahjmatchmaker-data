"""FYM (Tiffany Dec 29 2026 8:39pm, Luna mat + Miss Darling Tortoise screenshots):
1. "The tile backs of these have to match these racks. These racks and tile backs are the same blonde, so they have to be tonally the
   same." The Miss Darling Tortoise wall patch (Dec 28) was a soft tan sheet, paler and greyer than Miss Mahjong's blonde tortoise
   racks beside it. New patch: four REAL backs from the store's all-backs photo (missmahjong.com, 3rd product photo, 1500 px),
   straightened and joined by scripts/fym/auto/back_warp.py, then tone-matched in Lab to the blonde tortoise & brass rack cut-out the
   app draws (mean L 37 a 12 b 13). File: config/fym-fix-dec29b/patch-miss-miss-darling-tortoise-dec29b.webp.
   Dec 29 11:46pm (Tiffany, after 1.25.54): "those tiles and racks still do not match - the colors are different". dec29c: the same four
   real backs, every pixel recoloured through the rack cut-out's own colour ramp (darkest back pixel = darkest rack colour, lightest =
   lightest), so the wall is made of exactly the rack's colours (patch mean #725042, rack mean #725043).
   Dec 30 11:39 + 11:45am (Tiffany): tiles beige but racks' blonde much lighter, "those need to be the same color"; then, on a brighter
   tile: "you probably need to adjust the rack down ... They're not like cream. They're like beige and brown. And I think that's the same
   thing for the rack." dec30e: rack drawing AND walls both mapped to ONE beige-and-brown palette (builder/fym_fix_dec30/tone_blonde.py;
   the rack swap is config/fym-rack-tone-dec30.json, applied by fym_fix_dec30/sharp.py). RULE: check both against the store's own photos
   first; the rack drawing can be the wrong one.
2. "why is it that the picture for Miss Mahjong's tiles has space above it and below it on the aerial view? It needs to fill that
   entire circle." `.scard .ph img{object-fit:contain}` outranked `.onmat{object-fit:cover}`, so every WIDE tile photo was letterboxed
   in the Aerial circle (any set, not only this one). One rule puts the circle back to cover.
Idempotent. usage: tonal.py <index.html>  (the unsplit page in the release folder; the patch is copied into its auto<n>/ folder)"""
import sys, os, re, json, glob, shutil
p = sys.argv[1]; h = open(p, encoding='utf-8').read(); REPO = os.path.dirname(os.path.abspath(__file__)).rsplit('/builder/', 1)[0] + '/'
SL = 'miss-miss-darling-tortoise'; FN = 'patch-miss-miss-darling-tortoise-dec30e.webp'; BK = '#745641'; out = []
CSS = '.scard .ph img.onmat{object-fit:cover}/*dec29b: the Aerial tile circle is always filled*/'
if CSS not in h:
    a = '.onmat{position:absolute;'
    assert h.count(a) == 1, 'the .onmat rule changed'
    h = h.replace(a, CSS + a); out.append('circle fills')
i = h.index('const D=') + 8; D, e = json.JSONDecoder().raw_decode(h[i:]); e += i
B = D['tv']['backs']
if os.environ.get('FYM_HOLD_DEC29C'): out.append('dec29c walls HELD for this build (waiting on her yes)')
elif SL in B and FN not in str(B[SL].get('p', '')):
    tags = [d for d in glob.glob(os.path.dirname(os.path.abspath(p)) + '/auto*') if os.path.isdir(d)]
    pin = re.search(r'V\d+PIN/', h)
    assert len(tags) == 1 and pin, 'release folder not as expected (auto<n>/ folder, V<n>PIN/)'
    shutil.copy(REPO + 'config/fym-fix-dec29b/' + FN, tags[0] + '/' + FN)
    B[SL] = {'b': BK, 'p': pin.group(0) + os.path.basename(tags[0]) + '/' + FN}
    h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[e:]; out.append('Miss Darling Tortoise walls re-cut to the rack tone')
open(p, 'w', encoding='utf-8').write(h); print('tonal dec29b: ' + (', '.join(out) or 'already applied'))
