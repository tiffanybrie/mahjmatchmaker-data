"""FYM 1.24.1: Table view wall patches rebuilt as 2x2 sheets of four real backs (OVERDUE 'TABLE VIEW BACKS AUDIT'; Talulah was 1.24.0).
Slugs in argv[2:]; each reads assets/table-view/backs/<slug>.webp (built with builder/table_view/patch_sheet_nov20.py, boxes in
docs/fym/backs-boxes.md). Usage: python3 backs1241.py <index.html> <version label> slug [slug ...]"""
import sys, json, io, base64
from PIL import Image
R = __file__.rsplit('/builder/', 1)[0] + '/'
p, label = sys.argv[1], sys.argv[2]; h = open(p).read()
i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
for slug in sys.argv[3:]:
    b = io.BytesIO(); Image.open(R + f'assets/table-view/backs/{slug}.webp').save(b, 'WEBP', quality=80)
    D['tv']['backs'][slug]['p'] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(); print('patched', slug)
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
import re; h = re.sub(r'Find Your Mat-ch 1\.\d+\.\d+', 'Find Your Mat-ch ' + label, h, count=1)
open(p, 'w').write(h)
