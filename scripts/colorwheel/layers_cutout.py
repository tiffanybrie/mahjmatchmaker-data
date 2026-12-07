"""Layer shot cutout for the 'Her colors' slide (Tiffany Dec 6 7:02pm: "the tile layer shots is ALWAYS isolated from its white background
for OMM sets"). Same method as juniper_joker_cutout.py (rembg isnet, biggest piece = the one tile, holes filled because the face is white on
white), but the canvas size is KEPT so the profile's layer label points stay where they are. Writes <src>-cutout.png.
Usage: python3 scripts/colorwheel/layers_cutout.py <photo>"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
from rembg import new_session, remove
p = sys.argv[1]; src = Image.open(p).convert('RGB')
a = np.asarray(remove(src, session=new_session('isnet-general-use')).convert('RGBA'))[..., 3] > 60
a = ndi.binary_opening(a, np.ones((9, 9)))   # thin slivers of the neighbouring tile come off
lab, n = ndi.label(a); sz = ndi.sum(a, lab, range(1, n + 1)); a = lab == (1 + int(np.argmax(sz)))
a = ndi.binary_fill_holes(ndi.binary_closing(a, np.ones((5, 5)), 2))
# nothing of the tile sits above its white face: per column, clear the mask above the first white face pixel (drops a neighbour's edge line)
_rgb = np.asarray(src).astype(int); _wh = a & (_rgb.min(2) > 200)
for _x in range(a.shape[1]):
    _ys = np.where(_wh[:, _x])[0]
    if len(_ys): a[:max(0, _ys[0] - 2), _x] = False
_ys = np.where(a.any(1))[0]; _top = _ys[0] + int(.12 * (_ys[-1] - _ys[0]))   # the top of the face is white: a dark/grey pixel there is a neighbour's edge
a[:_top][(_rgb[:_top].min(2) < 200)] = False
a = ndi.binary_opening(a, np.ones((3, 3)))
out = src.convert('RGBA'); out.putalpha(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)))
o = p.rsplit('.', 1)[0] + '-cutout.png'; out.save(o, optimize=True); print(o, out.size, 'opaque share', round(float(a.mean()), 3))
