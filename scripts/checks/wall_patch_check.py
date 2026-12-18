#!/usr/bin/env python3
"""ONE TILE BACK, NOTHING ELSE (Tiffany Dec 18 2026 6:27am, Miss Darling Tortoise walls drawn as a grid of tiny tiles:
"How did this get past the checker? Those backs are atrocious.").
A Table view wall patch is drawn into ONE wall tile, so it must be ONE clean tile back. A crop that shows a tray, a row or a
pile of tiles turns every wall tile into a lattice. This is the machine check the by-eye step did not have.
bad(image) -> reason or '' :  edge share > 0.08 (seams, gaps, faces, several tiles)  or  longer side > 2.2 x shorter side (a strip).
Tuned Dec 18 on the 63 patches then live: flags exactly the 5 that are several tiles (Miss Darling Tortoise, My Fair Cafe Series,
Sunday Unlabeled Dragons, Averill Christmas Gift, Mac + Miller Ember Fire Ivory); logo, marble, glitter and wave backs pass.
usage: wall_patch_check.py <patch file> [more files]   exit 1 if any is bad"""
import sys
def bad(path_or_img):
    import cv2, numpy as np
    if isinstance(path_or_img, str): im = cv2.imread(path_or_img)
    else: im = cv2.cvtColor(np.array(path_or_img.convert('RGB')), cv2.COLOR_RGB2BGR)
    if im is None: return 'cannot read the patch'
    h, w = im.shape[:2]
    if max(w, h) > 2.2 * min(w, h): return 'a strip (%dx%d), not one tile back' % (w, h)
    s = 240 / max(h, w); im = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))))
    e = cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (5, 5), 0), 60, 140)
    share = float(e.mean()) / 255
    return ('shows more than one tile back (edge share %.3f)' % share) if share > 0.08 else ''
OK_FILE = __file__.rsplit('/scripts/', 1)[0] + '/config/fym-wall-patch-ok.json'


def passed_by_eye(slug, data):
    """A busy ONE-tile print (florals, glitter, confetti, wood) can trip the edge test. It passes only when a person or the by-eye
    check looked at THIS exact patch: config/fym-wall-patch-ok.json {slug: {sha256 of the patch bytes, why, by, date}}. A changed
    patch has a new sha and is checked again."""
    import json, hashlib, os
    if not data or not os.path.exists(OK_FILE): return ''
    e = json.load(open(OK_FILE)).get('ok', {}).get(slug)
    return e['why'] if e and e.get('sha256') == hashlib.sha256(data).hexdigest() else ''


if __name__ == '__main__':
    rc = 0
    for f in sys.argv[1:]:
        r = bad(f); print(('BAD  ' if r else 'ok   ') + f + ('  ' + r if r else '')); rc |= bool(r)
    sys.exit(rc)
