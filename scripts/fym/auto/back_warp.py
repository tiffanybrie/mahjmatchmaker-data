"""Straighten tilted tile backs and join them (Tiffany Dec 28 2026, Miss Darling Tortoise: flat brown walls while the listing photo
showed seven sharp tortoise backs). quad = 4 points as fractions of the photo, clockwise round ONE tile's top face, first two points =
a SHORT edge. inset trims the rounded edge and its gloss line. 1 quad -> that back; 2 or 4 quads -> a feathered 2x2 sheet, so the app's
random 60% window gives every wall tile its own real piece of pattern."""
import cv2, numpy as np
from PIL import Image
def one(im, quad, inset=.12, w=150, h=200):
    H, W = im.shape[:2]; q = np.float32([[x * W, y * H] for x, y in quad])
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [1, 0], [1, 1], [0, 1]]), q)
    ins = inset if isinstance(inset, (list, tuple)) else [inset] * 4   # left, top, right, bottom
    s = np.float32([[[ins[0], ins[1]], [1 - ins[2], ins[1]], [1 - ins[2], 1 - ins[3]], [ins[0], 1 - ins[3]]]])
    src = cv2.perspectiveTransform(s, M)[0]
    k = 2 if max(np.linalg.norm(src[0] - src[1]), np.linalg.norm(src[1] - src[2])) > 2 * h else 1
    o = cv2.warpPerspective(im, cv2.getPerspectiveTransform(src, np.float32([[0, 0], [w * k, 0], [w * k, h * k], [0, h * k]])), (w * k, h * k), flags=cv2.INTER_CUBIC)
    return cv2.resize(o, (w, h), interpolation=cv2.INTER_AREA) if k > 1 else o
def px_short(im_size, quad, inset=.12):
    W, H = im_size; p = [np.array([x * W, y * H]) for x, y in quad]; i = inset if not isinstance(inset, (list, tuple)) else max(inset)
    return min(np.linalg.norm(p[0] - p[1]), np.linalg.norm(p[2] - p[3])) * (1 - 2 * i)
def sheet(path, quads, inset=.12, f=34, w=150, h=200):
    im = cv2.cvtColor(np.asarray(Image.open(path).convert('RGB')), cv2.COLOR_RGB2BGR)
    if len(quads) == 1: return Image.fromarray(cv2.cvtColor(one(im, quads[0], inset, 240, 320), cv2.COLOR_BGR2RGB))
    q = (quads * 4)[:4] if len(quads) != 2 else [quads[0], quads[1], quads[1], quads[0]]
    acc = np.zeros((2 * h, 2 * w, 3), np.float32); ws = np.zeros((2 * h, 2 * w, 1), np.float32)
    for n, qd in enumerate(q):
        t = one(im, qd, inset, w + f, h + f).astype(np.float32)
        if len(quads) == 2 and n > 1: t = t[::-1, ::-1]
        x, y = (n % 2) * (w - f), (n // 2) * (h - f)
        rx = np.minimum(1, (np.arange(w + f) + 1) / (2 * f)) if n % 2 else np.minimum(1, (w + f - np.arange(w + f)) / (2 * f))
        ry = np.minimum(1, (np.arange(h + f) + 1) / (2 * f)) if n // 2 else np.minimum(1, (h + f - np.arange(h + f)) / (2 * f))
        rx, ry = rx * rx * (3 - 2 * rx), ry * ry * (3 - 2 * ry); a = (ry[:, None] * rx[None])[..., None].astype(np.float32); acc[y:y + h + f, x:x + w + f] += t * a; ws[y:y + h + f, x:x + w + f] += a
    return Image.fromarray(cv2.cvtColor((acc / np.maximum(ws, 1e-4)).clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
