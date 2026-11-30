"""FYM 1.23.9: one brand lock (Tiffany Nov 30 1:08pm notes 3+4: two menus, brand lock clunky). The swap sheet (Tiles / Mat / Racks tabs
that opens from the card) had its own brand filter, separate from the page's Brand / 'Same brand as my mat'. Now the sheet opens with
the page's brand lock for that tab, and a brand picked in the sheet becomes the page's brand lock too (same filter, both places).
Usage: python3 brand1239.py <index.html>"""
import sys
p = sys.argv[1]; h = open(p).read()
PF = "({tiles:S.f.t,mat:S.f.m,racks:S.f.r})[SW.tab]"
a = "function openP(mode,tab){const p=panel();fitP();p.dataset.tvmode=mode;if(tab&&tab!==SW.tab){SW.tab=tab;resetFilters()}"
assert h.count(a) == 1
h = h.replace(a, a + "try{const pf=" + PF + ";if(pf&&pf.brand)SW.brand=pf.brand;const bb=$i('tvbrand');if(bb)bb.textContent=(SW.brand?BD(SW.brand):'All brands')+' \\u25be';}catch(e){}")
a = "if(t.dataset.tvb!==undefined){SW.brand=t.dataset.tvb;"
assert h.count(a) == 1
h = h.replace(a, a + "try{const pf=" + PF + ";if(pf){pf.brand=SW.brand;if(SW.tab==='tiles'){S.tfE=1;renderTiles()}else if(SW.tab==='racks')renderRacks();else renderMats();}}catch(e){}")
a = "t.dataset.tvtab;resetFilters();tabSync();return}"
assert h.count(a) == 1
h = h.replace(a, "t.dataset.tvtab;resetFilters();try{const pf=" + PF + ";if(pf&&pf.brand)SW.brand=pf.brand;}catch(e){}tabSync();return}")
a = "function pairUp(i){const dm=S.dmat;"
assert h.count(a) == 1
h = h.replace(a, "function pairUp(i){const dm=S.dmat;const _rb=S.f.r&&S.f.r.brand,_rp=S.rpick.slice();")
a = "S.f.m.her=false;S.tilesOpen=false;renderAll();jump('s-mats');}"
assert h.count(a) == 1
h = h.replace(a, "S.f.m.her=false;S.tilesOpen=false;if(_rb)S.f.r.brand=_rb;/*v1239 the rack brand lock and racks stay when you switch tiles*/if(_rp.length&&S.fav===dm)S.rpick=_rp;renderAll();jump('s-mats');}")
h = h.replace('Find Your Mat-ch 1.23.8', 'Find Your Mat-ch 1.23.9')
open(p, 'w').write(h); print('ok')
