"""FYM deep link (rebuild ROUND 4, Dec 9): /find-your-match?set=<slug> opens the tiles door with that set picked;
?mat=<mat key> opens the mat door with that mat. Skips the tour when either is present.
Usage: python3 deeplink.py <build_dir>   (patches <build_dir>/index.html in place; idempotent)
Base it on the LIVE build (1.25.15, site-app/fym-v125-15 @2a08977c) or on the fast-load 1.25.16 on fym-site-preview
once Main has reviewed it: never ship two different 1.25.16s."""
import sys
P = sys.argv[1].rstrip('/') + '/index.html'; h = open(P).read()
if '/*deeplink-dec09*/' in h: print('already patched'); sys.exit(0)
old = "return /(^|[?&])tour=off\\b/.test(w.location.search)"
assert h.count(old) == 1, 'tour check not found once'
h = h.replace(old, "return /(^|[?&])(tour=off\\b|set=|mat=)/.test(w.location.search)")
JS = r"""<script>/*deeplink-dec09*/(function(){try{
const g=k=>{let v=null;try{v=new URLSearchParams(location.search).get(k)}catch(e){}if(!v){try{v=new URLSearchParams(window.parent.location.search).get(k)}catch(e){}}return v?String(v).trim():null};
const s=(g('set')||'').toLowerCase(),m=g('mat');if(!s&&!m)return;
const fake=(a,v)=>{const b=document.createElement('button');b.type='button';b.setAttribute(a,String(v));b.style.display='none';document.body.appendChild(b);b.click();b.remove()};
let n=0;const t=setInterval(()=>{n++;try{
 if(typeof S==='undefined'||typeof D==='undefined'||!document.querySelector('[data-door]')){if(n>60)clearInterval(t);return}
 if(s){let i=D.sets.findIndex(x=>x&&x.slug===s);if(i<0){const c=D.sets.map((x,j)=>x&&x.slug&&x.slug.endsWith('-'+s)?j:-1).filter(j=>j>=0);if(c.length===1)i=c[0]}if(i>=0){S.doorPicked=true;if(S.door!=='tiles'){S.door='tiles';S.ddeck=false;S.dkeep=null}fake('data-tile',i)}}
 else if(m&&D.mats[m]){S.doorPicked=true;S.door='mat';S.ddeck=false;S.dkeep=null;S.tilesOpen=true;fake('data-dmat',m)}
 clearInterval(t)}catch(e){if(n>60)clearInterval(t)}},300)}catch(e){}})();</script>"""
i = h.rindex('</body>'); h = h[:i] + JS + h[i:]
open(P, 'w').write(h); print('patched', P)
