"""FYM (Tiffany Dec 29 2026 3:21am): rack LENGTH follows TILE SIZE. Large-format tiles (Maison Mahj, Miss Mahjong, Sunday Mahjong,
Mahj Tile House) get 20 inch racks only; small tiles (Oh My Mahjong, Bam Bird, Aurora) may use 18.5 inches or longer. Every other brand
is classed by measured tile width: under 0.935 in (closer to OMM's 0.87 than to Sunday's 1.0) = small; otherwise, or unmeasured = large.
Writes T[tile].lg (0 small / 1 large) and makes the auto-pick, rack deck and Table view use it. A rack the user picks, locks, owns or
filters to by brand still shows (with the fit note). Why it broke: Table view read a missing tile width as 0.9 (small), so Apres Mahj got
18 inch racks. Idempotent. usage: rackrule.py <index.html>  (the unsplit page)"""
import sys, json
LARGE = {'Maison Mahj', 'Miss Mahjong', 'Sunday Mahjong', 'Mahj Tile House'}
SMALL = {'Oh My Mahjong', 'LoveShackFancy x Oh My Mahjong', 'Bam Bird Boutique', 'Aurora', 'Lemondrop Mahjong Co.'}  # Lemondrop: .9 in wide (product page, Dec 29)
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
i = h.index('const D=') + 8; D, e = json.JSONDecoder().raw_decode(h[i:]); e += i
T = D['tiles']; lg = {}
for s in D['sets']:
    t = T.get(s['tile'])
    if t is None: continue
    brands = {s.get('maker'), t.get('bn')}
    large = bool(brands & LARGE) or (not brands & SMALL and not (t.get('tw') and t['tw'] < 0.935))
    t['lg'] = int(large); lg[large] = lg.get(large, 0) + 1
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[e:]
M = '/*v-dec29 rack length*/'
if M not in h:
    for a, b in [
        ("const RFIT=r=>!(R[r].len&&R[r].len<=18.5)||((T[set().tile]||{}).tw||9)<=0.95;",
         "const RFIT=r=>(R[r].len||20)>=((T[set().tile]||{}).lg===0?18.5:20);" + M),
        ("const fits=(k,s)=>!(s&&twOf(s)>.95&&((R[k]&&R[k].len)||20)<=18.5);",
         "const fits=(k,s)=>!s||((R[k]&&R[k].len)||20)>=((T[s.tile]||{}).lg===0?18.5:20);"),
        ("(RFIT(r)||hr.includes(r)?0:5e4)", "(RFIT(r)?0:5e4)"),
        ("Object.keys(R).filter(rackShow)])].filter(r=>R[r])",
         "Object.keys(R).filter((S.f.r.brand||S.blk)?rackShow:rackOK)])].filter(r=>R[r]&&(S.f.r.brand||S.blk||RFIT(r)))"),
        ("!U.includes(r)&&rackShow(r)).map(", "!U.includes(r)&&((S.f.r.brand||S.blk)?rackShow(r):rackOK(r))).map("),
        ("return ownLift([...new Set([...hr,...U,...rest])],hr,U,sc);",
         "return ownLift([...new Set([...hr,...U,...rest])].filter(r=>S.f.r.brand||S.blk||RFIT(r)),hr,U,sc);")]:
        assert h.count(a) == 1, 'anchor moved: ' + a[:50]
        h = h.replace(a, b)
# the small tile circle drawn on a mat (Table view) uses the card circle crop when the set has one, so the tile backs stay in it
for a, b in [('class="onmat" src="${tileFull(s)||pile(s)}"', 'class="onmat" src="${(!T[s.tile].soon&&T[s.tile].cf)||tileFull(s)||pile(s)}"'),
             ('class="onmat" src="${tileFull(set())||pile(set())}"', 'class="onmat" src="${(!T[set().tile].soon&&T[set().tile].cf)||tileFull(set())||pile(set())}"'),
             # the Table view picture is painted on a canvas: Maison Mahj only, so other sets' circles stay exactly as they were
             ("hdOr('t',s.tile,tileFull(s)||pile(s))).then(load)", "(T[s.tile].cf&&T[s.tile].bn==='Maison Mahj'?Promise.resolve(T[s.tile].cf):hdOr('t',s.tile,tileFull(s)||pile(s)))).then(load)")]:
    if b not in h:
        assert h.count(a) == 1, 'anchor moved: ' + a
        h = h.replace(a, b)
open(p, 'w', encoding='utf-8').write(h); print('rackrule dec29: sets small', lg.get(False, 0), 'large', lg.get(True, 0))
