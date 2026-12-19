#!/usr/bin/env python3
"""My collection (Tiffany Dec 19 5:26pm/5:32pm, docs/FOR-REBUILD.md BUILD ORDER): code patches on the FYM page.
slice1(h) -> h with "I own this" + My collection shelf + picker source + "My collection only" (coll1.js / coll1.css).
Idempotent (marker /*COLL1*/), works on the full page and on a split page (dsplit). Every later release built from the live
page carries it. usage: patch.py <in.html> <out.html> [slice1]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STB_OLD = "function STB(t,id){const x=t+':'+id,on=STAR.has(x);return `<span class=\"stb\""
STB_NEW = "function STB(t,id){return (typeof OWB==='function'?OWB(t,id):'')+STB0(t,id);}function STB0(t,id){const x=t+':'+id,on=STAR.has(x);return `<span class=\"stb\""
SAVE_OLD = "data:{fym:{stars:STAR.get().slice(0,600),"
SAVE_NEW = "data:{fym:{stars:STAR.get().slice(0,600),own:(window.OWN?OWN.get().slice(0,600):[]),"
SHOP_OLD = "${M[id]&&o.tw&&!o.rt?TWGO(id):o.u?"
# The badge goes in FRONT of the shop expression, which stays byte-identical: scripts/checks/fym_twin_names.py [176] looks for it.
# coll1.css hides the row's Shop link(s) when the badge is there.
SHOP_NEW = "${typeof OWNP==='function'&&OWNP(id)?'<span class=\"go own\">✓ In my collection</span>':''}" + SHOP_OLD
TV_OLD = "rows.sort((a,b)=>((a.off?1:0)-(b.off?1:0))||((a.short?1:0)-(b.short?1:0)));return [rows,info,q]}"
TV_NEW = "rows.sort((a,b)=>((a.off?1:0)-(b.off?1:0))||((a.short?1:0)-(b.short?1:0)));if(typeof OWNTV==='function')rows=OWNTV(rows,SW.tab);return [rows,info,q]}"
TD_OLD = "return chipIns(ie)+pr+`<div class=\"frow\" role=\"group\" aria-label=\"Tile set filters\">"
TD_NEW = "return chipIns(ie)+(typeof OWNSTRIP==='function'?OWNSTRIP('td'):'')+pr+`<div class=\"frow\" role=\"group\" aria-label=\"Tile set filters\">"
RGC_OLD = '<span class="rgi"><img src="${rackSrc(id)}" alt="" loading="lazy">'
RGC_NEW = '<span class="rgi">${typeof OWB==='+"'function'"+'?OWB('+"'r'"+',id):'+"''"+'}<img src="${rackSrc(id)}" alt="" loading="lazy">'
TVIT_OLD = "${it.pk?'<span class=\"tvpk\">♥</span>':''}"
TVIT_NEW = "${it.pk?'<span class=\"tvpk\">♥</span>':''}${it.own?'<span class=\"tvown\">✓ Mine</span>':''}"


TVPOOL_OLD = "for(const k of [...ord,...Object.keys(M)])"
TVPOOL_NEW = "for(const k of [...ord,...Object.keys(M),...(window.MINEM?MINEM():[])])"


def rep(h, a, b, n=1):
    c = h.count(a)
    assert c == n, f'COLL patch anchor found {c}x (want {n}): {a[:80]}'
    return h.replace(a, b)


def slice1(h):
    if '/*COLL1*/' in h: return h
    h = rep(h, STB_OLD, STB_NEW)
    h = rep(h, SAVE_OLD, SAVE_NEW)
    h = rep(h, SHOP_OLD, SHOP_NEW)
    h = rep(h, TV_OLD, TV_NEW)
    h = rep(h, TVIT_OLD, TVIT_NEW)
    h = rep(h, RGC_OLD, RGC_NEW)   # rack picker cards get + Mine (QA Dec 19)
    h = rep(h, TD_OLD, TD_NEW)
    css = open(os.path.join(HERE, 'coll1.css'), encoding='utf-8').read() + '.tvit .tvown{position:absolute;left:4px;bottom:4px;background:#2f7f7a;color:#fff;border-radius:999px;padding:1px 6px;font:700 10.5px var(--body)}\n'
    js = open(os.path.join(HERE, 'coll1.js'), encoding='utf-8').read()
    i = h.rfind('</body>'); assert i > 0
    return h[:i] + '<style>' + css + '</style><script>' + js + '</script>' + h[i:]


def slice2(h):
    """Add your own (coll2.js/css). Needs slice 1 in the page (the live page from 1.25.31 on)."""
    h = slice1(h)
    if '/*COLL2*/' in h: return h
    h = rep(h, TVPOOL_OLD, TVPOOL_NEW)
    css = open(os.path.join(HERE, 'coll2.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'coll2.js'), encoding='utf-8').read()
    i = h.rfind('</body>'); assert i > 0
    return h[:i] + '<style>' + css + '</style><script>' + js + '</script>' + h[i:]


if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    f = slice2 if (sys.argv[3:] or ['slice1'])[0] == 'slice2' else slice1
    open(sys.argv[2], 'w', encoding='utf-8').write(f(h))
    print('COLL', f.__name__, 'patched', sys.argv[2])
