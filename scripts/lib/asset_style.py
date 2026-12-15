"""Tell current-style brand art from old-style art by its tagline (Dec 15: old covers/cards reached a reel).
Templates live in config/card-style-refs/. Used by scripts/registers/build_current_assets.py, social_preflight.py
and album_card_style_check.py.
  cover_style(path) -> ('current'|'old'|'unknown', template, score)
     current = "FIND YOUR MATCH" (letter-spaced) or the "Find Your Mat-ch" pill; old = pink "MATCHING MAHJONG TILES, MATS & RACKS" pill
  card_style(path_or_bytes) -> same, from the tagline under the mahjmatchmaker logo box on a match card
     current = "Find Your Mat-ch"; old = "MAHJONG SOCIAL CLUB" or "MATCHING MAHJONG TILES, MATS & RACKS"
"""
import os, numpy as np, cv2
REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'config', 'card-style-refs')
def _load(name): return cv2.imread(os.path.join(REF, name), cv2.IMREAD_GRAYSCALE)
_COVER = {'current': ['cover-current-find-your-match-spaced.png', 'cover-current-mat-ch-pill.png'], 'old': ['cover-old-matching-pill.png']}
_CARD = {'current': ['current-find-your-match.png'], 'old': ['old-social-club.png', 'old-matching-tagline.png']}
_cache = {}
def _tpl(name, binz):
    k = (name, binz)
    if k not in _cache:
        g = _load(name); _cache[k] = ((g > 225).astype(np.uint8) * 255) if binz else g
    return _cache[k]
def _img(p):
    if isinstance(p, (bytes, bytearray)): g = cv2.imdecode(np.frombuffer(p, np.uint8), cv2.IMREAD_GRAYSCALE)
    else: g = cv2.imread(p, cv2.IMREAD_GRAYSCALE)
    if g is None: return None
    return cv2.resize(g, (1080, int(1080 * g.shape[0] / g.shape[1])))
def _match(reg, groups, binz, scales, floor):
    best = ('unknown', '', 0.0)
    for style, names in groups.items():
        for n in names:
            t = _tpl(n, binz)
            for s in scales:
                tt = cv2.resize(t, (max(1, int(t.shape[1] * s)), max(1, int(t.shape[0] * s))))
                if tt.shape[0] >= reg.shape[0] or tt.shape[1] >= reg.shape[1]: continue
                v = float(cv2.matchTemplate(reg, tt, cv2.TM_CCOEFF_NORMED).max())
                if v > best[2]: best = (style, n, round(v, 3))
    return best if best[2] >= floor else ('unknown', best[1], best[2])
def cover_style(p):
    g = _img(p)
    if g is None: return ('unknown', 'unreadable', 0.0)
    h = g.shape[0]; reg = g[int(h * 0.45):int(h * 0.95), 100:980]
    return _match(((reg > 225).astype(np.uint8) * 255), _COVER, True, (0.5, 0.56, 0.62, 0.7, 0.78, 0.85, 0.92, 1.0, 1.08, 1.16, 1.25), 0.8)
def card_style(p):
    g = _img(p)
    if g is None: return ('unknown', 'unreadable', 0.0)
    h = g.shape[0]; reg = g[int(h * 0.78):int(h * 0.97), 500:1080]
    return _match(reg, _CARD, False, (0.85, 0.92, 1.0, 1.08, 1.16), 0.55)
