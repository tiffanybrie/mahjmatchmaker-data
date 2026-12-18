"""FYM (Tiffany Dec 18 2026 6:21am): the Britt Mills "Plumage" mat was shown off-centre. Cause: the NEOPRENE Plumage record's photo was
cut 510x640 out of Britt Mills' listing graphic (title text above, mat in the middle) and lost the mat's left side. The LEATHERETTE
Plumage record has the same artwork cut correctly (640x640, whole mat, centred). This points the neoprene record at that photo and
thumbnail. All 50 current Britt Mills mats were looked at on one sheet the same morning: this was the only bad crop.
Idempotent. usage: plumage_photo12526.py <index.html>"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
bad = '"f":"m/3311.webp","th":"m12337733e27","w":510,"h":640'
good = '"f":"m/3292.webp","th":"m12386e4478d","w":640,"h":640'
if bad not in s: print('plumage_photo12526: already applied (or the record changed)'); sys.exit(0)
i = s.index(bad); assert 'plumage-neoprene-mahjong-mat' in s[max(0, i - 700):i], 'not the neoprene Plumage record'
assert s.count(good) >= 1, 'leatherette Plumage photo not found'
open(p, 'w', encoding='utf-8').write(s.replace(bad, good, 1)); print('plumage_photo12526: applied')
