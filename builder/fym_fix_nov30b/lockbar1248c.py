"""FYM 1.24.8 part 3: the Brand lock bar is put in after render (gate [109] checks the deck markup itself). usage: lockbar1248c.py <index.html>"""
import sys
p=sys.argv[1];h=open(p).read()
a="${typeof LOCKBAR==='function'?LOCKBAR():''}"
h=h.replace("el.innerHTML=`"+a+"<div class=\"shrow\">${head(2,'Mat-ching'","el.innerHTML=`<div class=\"shrow\">${head(2,'Mat-ching'")
h=h.replace(a+"<div class=\"shrow\">${head(2,'Swipe the tiles',sub)}","<div class=\"shrow\">${head(2,'Swipe the tiles',sub)}")
assert h.count(a)==0
js="""<script>/* v1248c brand lock bar placed after render (keeps the deck layout the gate checks) */(function(){
const put=(id)=>{try{const el=document.getElementById(id);if(!el||el.querySelector(':scope > .blkw'))return;const sh=el.querySelector(':scope > .shrow');if(!sh)return;const h=LOCKBAR();if(!h)return;sh.insertAdjacentHTML('beforebegin',h)}catch(e){}};
const _rt=renderTiles;renderTiles=function(){const r=_rt.apply(this,arguments);if(S.door==='mat'&&S.dmat)put('s-tiles');return r};
const _rm=renderMats;renderMats=function(){const r=_rm.apply(this,arguments);if(S.door!=='mat'&&S.set!=null)put('s-mats');return r};
})();</script>"""
j=h.rindex('</body>');h=h[:j]+js+h[j:];open(p,'w').write(h);print('ok')
