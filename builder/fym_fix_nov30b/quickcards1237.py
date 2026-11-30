"""FYM 1.23.7 QUICK CARDS (Tiffany Nov 30 1:08pm note 1 + 3:51pm: "it's not that easy to just run a bunch of cards when you just want
to run a bunch of cards"; she makes social images from the app). On the match card screen, a strip right under Save/Share:
mat door  = "Next card: same mat + racks, new tiles": her tile suitors first, then the next tile sets in her deck (her filters and
            brand lock still apply). One tap = a new card with the same mat AND the same racks (pairUp() used to clear racks + rack filters).
tiles door = "Next card: same tiles + racks, new mat": her mat suitors first, then the next mats in her deck.
Usage: python3 quickcards1237.py <index.html>"""
import sys
p = sys.argv[1]; h = open(p).read()
a = """<button type="button" class="big" data-share>Save image / Share</button><p class="hint sharep">Share your match! Tag #mahjmatch, we love to see your matches!</p>"""
assert h.count(a) == 1
h = h.replace(a, a + "${QC()}")
js = r"""
/* v1237 quick cards */
const QDONE=new Set();
function QC(){try{const md=S.door==='mat'&&S.dmat&&M[S.dmat];let L,lab,img,nm;
 if(md){const all=tAll();L=[...S.tliked.slice().reverse(),...tq().map(r=>r.i)].filter((x,j,a)=>a.indexOf(x)===j&&x!==S.set&&D.sets[x]&&!QDONE.has('t'+x+'|'+S.dmat)).slice(0,14);lab='Next card: same mat + racks, new tiles';img=i=>pile(D.sets[i]);nm=i=>D.sets[i].name;}
 else{L=[...S.liked.slice().reverse(),...queue('m')].filter((x,j,a)=>a.indexOf(x)===j&&x!==S.fav&&M[x]&&!QDONE.has('m'+x+'|'+S.set)).slice(0,14);lab='Next card: same tiles + racks, new mat';img=id=>matTh(id);nm=id=>MN(id);}
 if(!L.length)return '';
 return `<div class="qcw" id="qcw"><h3 class="qch">${lab}</h3><p class="qcp">Tap one to make the next card. Your suitors come first; cards you already made drop off the list.</p><div class="qcg">${L.map(x=>`<button type="button" class="qcc" data-qc="${esc(String(x))}"><span class="qci"><img src="${img(x)}" alt="" loading="lazy"></span><b>${esc(nm(x))}</b></button>`).join('')}</div></div>`;}catch(e){return '';}}
function quickCard(v){if(S.door==='mat'&&S.dmat)QDONE.add('t'+S.set+'|'+S.dmat);else QDONE.add('m'+S.fav+'|'+S.set);const rp=S.rpick.slice(),rf=JSON.parse(JSON.stringify(S.f.r)),view=S.view,fmt=S.fmt;
 if(S.door==='mat'&&S.dmat){const i=+v,dm=S.dmat;if(!D.sets[i])return;trk('quickcard',{door:'mat',set:D.sets[i].slug,mat:dm});
  S.tseen[i]=1;S.set=i;S.dset=i;S.liked=[dm];S.seen[dm]=1;S.peek=null;S.fav=dm;S.ddeck=false;S.dkeep=null;S.tilesOpen=false;S.tpeek=null;}
 else{const id=v;if(!M[id])return;trk('quickcard',{door:'tiles',set:set().slug,mat:id});S.seen[id]=1;if(!S.liked.includes(id))S.liked.push(id);S.peek=id;S.fav=id;}
 S.rpick=rp;S.f.r=rf;S.rstage=false;S.rch=false;S.made=true;S.view=view;S.fmt=fmt;
 renderAll();requestAnimationFrame(()=>{const c=$('s-card');if(c)c.scrollIntoView({block:'start'});});}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-qc]');if(!b)return;e.preventDefault();e.stopPropagation();quickCard(b.dataset.qc);},true);
(function(){const st=document.createElement('style');st.textContent=`.qcw{margin:14px 0 6px;padding:14px 12px;border-radius:18px;background:#fdf0f3;border:1px solid #f3d3dc}.qch{margin:0 0 2px;font-size:19px;color:#1f3a6b}.qcp{margin:0 0 10px;font-size:13px;color:#6b5a66}.qcg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.qcc{display:flex;flex-direction:column;align-items:center;gap:4px;padding:6px;border:1px solid #ecd0d8;border-radius:12px;background:#fff;cursor:pointer;font:inherit}.qci{width:100%;aspect-ratio:1;border-radius:8px;overflow:hidden;display:block}.qci img{width:100%;height:100%;object-fit:cover}.qcc b{font-size:12px;line-height:1.2;color:#1f3a6b;text-align:center}@media(min-width:700px){.qcg{grid-template-columns:repeat(5,1fr)}}`;document.head.appendChild(st);})();
"""
# put the JS just before the last </script>
k = h.rindex('</script>'); h = h[:k] + js + h[k:]
open(p, 'w').write(h); print('ok')
