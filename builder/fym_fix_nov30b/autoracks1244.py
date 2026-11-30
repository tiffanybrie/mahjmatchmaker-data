"""FYM 1.24.4 AUTO RACKS + ONE BRAND LOCK (Tiffany Nov 30 4:56pm): "I want to be able to just tell it to match only all Oh My Mahjong racks
and all Oh My Mahjong tiles with this mat, but I want it to change up the racks according to what matches... I don't want to have to make a
selection, because then every single card I'm going to have to come down and change the rack myself."
1. Table view racks are now COLOUR-MATCHED per tile + mat (closest rack colour to the mat's swatches and the tile back), in stock first;
   before, with no pick it took the first rack in catalogue order (scalloped ivory).
2. Brand lock: racks follow the tile brand lock at the mat door (and the mat brand lock at the tiles door) unless racks have their own.
3. A rack picked from the sheet applies to THAT card only (tile set + mat); the next swipe goes back to auto.
4. Quick cards and pairUp no longer carry the last card's racks: each new card gets its own auto-matched racks.
5. A visible 'Lock to <brand>: tiles + racks' switch on the mat door filters (one tap sets both).
Usage: python3 autoracks1244.py <index.html>"""
import sys, re
p = sys.argv[1]; h = open(p).read()
# 1-3 pickRack
a = "function pickRack(s,mat){if(S.rstage&&mat===S.fav){const p=(S.rpick||[]).find(k=>rackOK(k,s));if(p)return p}if(TV.rack&&rackOK(TV.rack,s))return TV.rack;\n  const cand=[...herFor(s,mat),...((D.lt&&D.lt[s.slug])||[]),...Object.keys(R)];\n  return cand.find(k=>rackOK(k,s)&&!OOS('r',k))||cand.find(k=>rackOK(k,s))}"
assert h.count(a) == 1, 'pickRack'
b = r"""function rkBrand(){try{if(S.f.r&&S.f.r.brand)return S.f.r.brand;if(S.door==='mat'&&S.f.t&&S.f.t.brand)return S.f.t.brand;if(S.door!=='mat'&&S.f.m&&S.f.m.brand)return S.f.m.brand;}catch(e){}return ''}
function rkScore(k,s,mat){const h=R[k]&&R[k].hx;if(!h)return 99;const L=hex2lab(h),d=c=>Math.hypot(L[0]-c[0],L[1]-c[1],L[2]-c[2]);const sw=((M[mat]&&M[mat].ms)||[]).filter(x=>x[1]>=.06).map(x=>hex2lab(x[0]));const bk=TVD.backs[s.slug]&&TVD.backs[s.slug].b;
  const dm=sw.length?Math.min(...sw.map(d)):60,db=bk?d(hex2lab(bk)):dm;return .65*db+.35*dm}/*v1244: the racks follow the TILE back first, then the mat*/
function pickRack(s,mat){if(S.rstage&&mat===S.fav){const p=(S.rpick||[]).find(k=>rackOK(k,s));if(p)return p}const key=s.slug+'|'+mat;if(TV.rack&&TV.rackKey===key&&rackOK(TV.rack,s))return TV.rack;
  const B=rkBrand(),inB=k=>!B||(R[k]&&R[k].bn===B);const her=herFor(s,mat).filter(k=>rackOK(k,s)&&inB(k));if(her.length&&!B)return her.find(k=>!OOS('r',k))||her[0];
  const all=Object.keys(R).filter(k=>rackOK(k,s)&&inB(k)).map(k=>[rkScore(k,s,mat)+(OOS('r',k)?40:0),k]).sort((x,y)=>x[0]-y[0]);if(all.length)return all[0][1];
  const cand=[...herFor(s,mat),...((D.lt&&D.lt[s.slug])||[]),...Object.keys(R)];return cand.find(k=>rackOK(k,s)&&!OOS('r',k))||cand.find(k=>rackOK(k,s))}/*v1244 colour-matched, brand-locked, per-card*/"""
h = h.replace(a, b)
# TV.rack scoped to the card
a = "TV.rack=k;\n  if(CTX==='s-racks')"
assert h.count(a) == 1, 'swapRack'
h = h.replace(a, "TV.rack=k;TV.rackKey=(s?s.slug:'')+'|'+(S.fav||S.dmat||'');\n  if(CTX==='s-racks')")
a = "window.R2SETRACK=k=>{if(k&&!rackOK(k,curSet()))return;TV.rack=k||null;"
assert h.count(a) == 1, 'R2SETRACK'
h = h.replace(a, "window.R2SETRACK=k=>{if(k&&!rackOK(k,curSet()))return;TV.rack=k||null;try{const s_=curSet();TV.rackKey=(s_?s_.slug:'')+'|'+(S.fav||S.dmat||'')}catch(e){}")
h = h.replace("window.R2GETRACK=()=>TV.rack||null;", "window.R2GETRACK=()=>{try{const s_=curSet();return TV.rack&&TV.rackKey===(s_?s_.slug:'')+'|'+(S.fav||S.dmat||'')?TV.rack:null}catch(e){return null}};window.R2AUTORACK=(slug,mat)=>{const s=D.sets.find(x=>x.slug===slug);return s?pickRack(s,mat):null};")
# 4. quick cards: auto racks per card
a = "S.rpick=rp;S.f.r=rf;S.rstage=false;"
assert h.count(a) == 1, 'quickcard'
h = h.replace(a, "S.f.r=rf;S.rpick=[];try{const ar=window.R2AUTORACK&&window.R2AUTORACK(set().slug,S.fav);if(ar)S.rpick=[ar];}catch(e){}S.rstage=false;")
a = "if(_rp.length&&S.fav===dm)S.rpick=_rp;"
assert h.count(a) == 1, 'pairUp'
h = h.replace(a, "")
# 5. visible lock switch on the mat door tile filters, next to 'Same brand as my mat'
a = "const sameChip=(k,w,B,on)=>`"
assert h.count(a) == 1, 'sameChip'
h = h.replace(a, "const LOCKC=()=>{if(!(S.door==='mat'&&S.dmat&&M[S.dmat]))return '';const B=M[S.dmat].bn,on=!!(S.f.t&&S.f.t.brand===B&&S.f.r&&S.f.r.brand===B);return `<button type=\"button\" class=\"chip lockb${on?' on':''}\" data-lockb=\"${esc(B)}\" aria-pressed=\"${on}\">\\ud83d\\udd12 ${on?'Locked':'Lock'} to ${esc(BDN(B))}: tiles + racks</button>`};\nconst sameChip=(k,w,B,on)=>(k==='t'?LOCKC():'')+`")
k = h.rindex('</script>')
h = h[:k] + r"""
/* v1244 one brand lock: tiles + racks */
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-lockb]');if(!b)return;e.preventDefault();e.stopPropagation();const B=b.dataset.lockb;const on=S.f.t&&S.f.t.brand===B&&S.f.r&&S.f.r.brand===B;
 if(!S.f.t)S.f.t={fam:'',brand:'',her:false,mat:S.dmat};S.f.t.mat=S.dmat;S.f.t.brand=on?'':B;S.f.r.brand=on?'':B;S.tfE=1;S.tpeek=null;S.rpick=S.made?S.rpick:[];
 try{renderAll()}catch(x){renderTiles()}if(typeof toast==='function')try{toast(on?'Brand lock off':'Locked to '+B+': tiles and racks')}catch(x){}},true);
(function(){const st=document.createElement('style');st.textContent='.chip.lockb{border:2px solid #1f3a6b;font-weight:700}.chip.lockb.on{background:#1f3a6b;color:#fff}';document.head.appendChild(st);})();
""" + h[k:]
h = re.sub(r'Find Your Mat-ch 1\.\d+\.\d+', 'Find Your Mat-ch 1.24.4', h, count=1)
open(p, 'w').write(h); print('ok')
