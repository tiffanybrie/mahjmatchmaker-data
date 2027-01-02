"""Dark Tortoise, Dark Tortoise & Brass and Jade & Brass from Miss Mahjong's own overhead photos (Tiffany Jan 1 2027 8:47pm: look at all their racks for a
horizontal shot). Each rack squared up on its five edge lines, laid end to end for the full length; exposure evened only, nothing recoloured.
Run in the folder holding 11r.png (dark brass overhead), 19r.png (jade overhead), 21r.png (dark classic overhead), 06r.png (blonde classic overhead), each turned 90 degrees."""
import cv2, numpy as np
J = {'miss-mahjong-brass--tortoise': ('11r.png', [0, 100, 150, 212, 262], [(0, 560, 726, [(395, 379.5), (483, 473), (531, 518), (596, 588), (634, 626)]), (0, 585, 726, [(66.5, 59), (137, 136), (178, 174), (215, 216), (278, 278)]), (0, 719, 719, [(768, 754), (862, 856), (911, 906), (971, 967), (1021, 1014)])]),
     'miss-mahjong-dark-tortoise-classic': ('21r.png', [0, 32, 155, 226, 265], [(0, 590, 730, [(39, 32), (76, 70), (172, 170), (247, 244), (275, 271)]), (230, 590, 737, [(728, 734), (757, 763), (901, 908), (966, 968), (1005, 1016)]), (0, 722, 722, [(366, 362), (393, 391), (517, 514), (588, 585), (624, 624)])]),
     'miss-mahjong-jade--brass': ('19r.png', [0, 24, 156, 214, 258], [(0, 770, 940, [(365, 370), (394, 397), (508, 511), (572, 574), (606, 608)]), (0, 944, 944, [(761, 763), (782, 785), (916, 919), (974, 977), (1018, 1018)])]),
     'miss-mahjong-blonde-tortoise': ('06r.png', [0, 29, 166, 231, 276], [(0, 580, 722, [(359, 357), (394, 392), (513, 511), (579, 581), (618, 616)]), (0, 585, 722, [(40, 27), (73, 68), (173, 169), (242, 242), (279, 270)]), (0, 720, 720, [(729, 730), (756, 758), (894, 901), (957, 966), (1005, 1009)])])}
def strip(im, ref, x0, x1, full, L):
    w, h = x1 - x0, ref[-1]; X = np.arange(x0, x1, dtype=np.float32); t = X / full; Y = np.stack([l + (r - l) * t for l, r in L], 0); my = np.zeros((h, w), np.float32)
    for i in range(w): my[:, i] = np.interp(np.arange(h) + .5, ref, Y[:, i])
    return cv2.remap(im, np.repeat(X[None], h, 0), my, cv2.INTER_CUBIC).astype(np.float32)
def join(l, r, o=150):
    m = (.5 - .5 * np.cos(np.linspace(0, np.pi, o)))[None, :, None]; return np.hstack([l[:, :-o], l[:, -o:] * (1 - m) + r[:, :o] * m, r[:, o:]])
for n, (f, ref, P) in J.items():
    im = cv2.imread(f); S = [strip(im, ref, *p) for p in P]; t = S[-1][:, :500].reshape(-1, 3).mean(0).mean()
    for i in range(len(S) - 1): S[i] *= np.clip(t / S[i].mean(), .8, 1.25)
    o = S[0]
    for s in S[1:]: o = join(o, s)
    o = o.clip(0, 255).astype(np.uint8); o = cv2.resize(o, (1400, int(o.shape[0] * 1400 / o.shape[1])), interpolation=cv2.INTER_AREA)
    cv2.imwrite(n + '.png', np.dstack([o, np.full(o.shape[:2], 255, np.uint8)])); print(n, o.shape)
