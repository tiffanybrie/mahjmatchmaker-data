"""FYM 1.24.0: Talulah Table view walls (Tiffany Nov 30 1:08pm note 5: 'Talulah's back looks bad'). Its wall patch was ONE 45x34 crop of
a back, so every wall tile drew the same flat brown (the Nov 20 Bam Bird Tortoise problem). Now a 2x2 sheet of four real Talulah backs from
its album photo (builder/table_view/patch_sheet_nov20.py), so the walls show the soft tortoise blotches like the real set.
Usage: python3 talulah1240.py <index.html>"""
import sys, json, io, base64
from PIL import Image
R = __file__.rsplit('/builder/', 1)[0] + '/'
p = sys.argv[1]; h = open(p).read()
i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
b = io.BytesIO(); Image.open(R + 'assets/table-view/backs/talulah.webp').save(b, 'WEBP', quality=80)
D['tv']['backs']['talulah']['p'] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
h = h.replace('Find Your Mat-ch 1.23.9', 'Find Your Mat-ch 1.24.0')
open(p, 'w').write(h); print('ok')
