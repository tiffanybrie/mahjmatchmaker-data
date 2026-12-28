"""Mahj Mood 'Wooden Racks with Scalloped Pushers' (5 colours): one flat single rack each, straightened from the brand's own photo
(IMG_3254, all five side by side). usage: cut_mahjmood_wood_dec28.py <photo.png> <outdir>"""
import cv2, numpy as np, sys
im = cv2.imread(sys.argv[1])[350:1950]; H = {}
Q = {'mint': (71, 14, 243, 312), 'almost-black': (348, 278, 520, 596), 'mauve': (628, 554, 805, 881), 'slate-blue': (923, 836, 1096, 1186), 'greige': (1235, 1138, 1406, 1505)}
for n, (a, b, c, d) in Q.items():
    M = cv2.getPerspectiveTransform(np.float32([[0, a + 4], [1599, b + 4], [1599, c - 4], [0, d - 4]]), np.float32([[0, 0], [1399, 0], [1399, 235], [0, 235]]))
    o = cv2.warpPerspective(im, M, (1400, 236), flags=cv2.INTER_AREA); al = np.zeros((236, 1400), 'uint8'); cv2.rectangle(al, (5, 5), (1394, 230), 255, -1); al = cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    cv2.imwrite(f'{sys.argv[2]}/mahj-mood-{n}-wood-scalloped.png', np.dstack([o, al])); m = np.median(o.reshape(-1, 3), 0).astype(int); print(n, '#%02x%02x%02x' % tuple(m[::-1]))
