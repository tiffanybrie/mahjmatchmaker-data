#!/usr/bin/env python3
"""My collection (Tiffany Dec 19 5:26pm/5:32pm, docs/FOR-REBUILD.md BUILD ORDER): code patches on the FYM page.
slice1(h) -> h with "I own this" + My collection shelf + picker source + "My collection only" (coll1.js / coll1.css).
Idempotent (each text anchor applied once; the COLL1/COLL2 blocks are replaced with the current files), works on the full page and on a split page (dsplit). Every later release built from the live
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


SAVE_NEW2 = "data:{fym:{stars:STAR.get().slice(0,600),own:(window.OWN?OWN.get().slice(0,600):[]),cmode:(window.S&&S.cmode)||'',"
CODE_OLD = "function codeLine(){const ps0=[T[set().tile],M[S.fav],...S.rpick.map(r=>R[r])].filter(o=>o&&o.pa&&!o.nc)"
CODE_NEW = "function codeLine(){const ps0=[T[set().tile],M[S.fav],...S.rpick.map(r=>R[r])].filter(o=>o&&o.pa&&!o.nc&&!(typeof OWNO==='function'&&OWNO(o)))"


def rep(h, a, b, n=1):
    c = h.count(a)
    assert c == n, f'COLL patch anchor found {c}x (want {n}): {a[:80]}'
    return h.replace(a, b)


def once(h, a, b):
    """text patch, idempotent: skip when already applied, else the anchor must be there exactly once"""
    return h if b in h else rep(h, a, b)


def block(h, name, css, js):
    """put (or replace) the <style>+<script> block of one slice before the last </body>.
    New pages carry <!--NAME-->...<!--/NAME-->; 1.25.31 carried an unmarked block starting <script>/*NAME ."""
    # Dec 20 (gate [111] on 1.25.33): US spelling everywhere a shopper could read it; stop the build, not the gate
    assert 'olour' not in css + js, f'{name}: British "colour" in the collection code (use "color")'
    s0, s1 = f'<!--{name}-->', f'<!--/{name}-->'
    if s0 in h:
        a = h.index(s0); b = h.index(s1, a) + len(s1); h = h[:a] + h[b:]
    elif f'<script>/*{name} ' in h:
        j = h.index(f'<script>/*{name} '); a = h.rfind('<style>', 0, j)
        assert a > 0 and h[a:j].endswith('</style>') and h[a:j].count('<style>') == 1, 'COLL legacy block not found whole'
        b = h.index('</script>', j) + len('</script>'); h = h[:a] + h[b:]
    i = h.rfind('</body>'); assert i > 0
    return h[:i] + s0 + '<style>' + css + '</style><script>' + js + '</script>' + s1 + h[i:]


def rd(f): return open(os.path.join(HERE, f), encoding='utf-8').read()


def slice1(h):
    """My collection (spec sections 1, 2, 3, 5): text anchors once each, then the COLL1 block (replaced if present)."""
    h = once(h, STB_OLD, STB_NEW)
    if SAVE_NEW2 not in h: h = rep(h, SAVE_NEW, SAVE_NEW2) if SAVE_NEW in h else rep(h, SAVE_OLD, SAVE_NEW2)
    h = once(h, SHOP_OLD, SHOP_NEW)
    h = once(h, TV_OLD, TV_NEW)
    h = once(h, TVIT_OLD, TVIT_NEW)
    h = once(h, RGC_OLD, RGC_NEW)   # rack picker cards get + Mine (QA Dec 19)
    h = once(h, TD_OLD, TD_NEW)
    h = once(h, CODE_OLD, CODE_NEW)  # no code line for pieces you own
    sys.path.insert(0, HERE); import newmats
    css = rd('coll1.css') + '.tvit .tvown{position:absolute;left:4px;bottom:4px;background:#2f7f7a;color:#fff;border-radius:999px;padding:1px 6px;font:700 10.5px var(--body)}\n'
    return block(h, 'COLL1', css, newmats.js() + '\n' + rd('coll1.js'))


def slice2(h):
    """Add your own (spec section 4 + slice 2 items): needs slice 1; COLL2 block (replaced if present)."""
    h = slice1(h)
    h = once(h, TVPOOL_OLD, TVPOOL_NEW)
    return block(h, 'COLL2', rd('coll2.css'), rd('coll2.js'))


if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    f = slice2 if (sys.argv[3:] or ['slice1'])[0] == 'slice2' else slice1
    open(sys.argv[2], 'w', encoding='utf-8').write(f(h))
    print('COLL', f.__name__, 'patched', sys.argv[2])
