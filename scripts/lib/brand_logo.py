"""THE ONLY WAY a new social builder gets the Mahj Matchmaker logo (Tiffany Dec 30 2026 2:58pm: "I've said this many times
... there should never be a tagline under our name that is not legible. If you can't read it, then it shouldn't be there").
logo(width_px, canvas_w=1080) returns (path, has_tagline). The tagline version is returned ONLY when the tagline's letters
come out at least 20 px tall on a 1080-wide canvas, i.e. the logo is drawn at 900 px wide or more; in every other case the
no-tagline logo is returned. Both are the brand-suite main logo ("ribbon becomes tiles"), never the old pink-box lockup.
"""
import os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FULL = os.path.join(R, 'assets/brand/lockups-dec18/main-ribbon-becomes-tiles.png')      # 823x162, tagline letters ~18 px
PLAIN = os.path.join(R, 'assets/social/mat-maker/logo-main-no-tagline.png')             # same logo, rows 0-132
def logo(width_px, canvas_w=1080):
    w = width_px * 1080 / canvas_w
    return (FULL, True) if w >= 900 else (PLAIN, False)
