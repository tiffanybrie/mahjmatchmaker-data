"""FYM 1.24.8 (Tiffany Nov 30 5:11pm live notes):
1 brand-filtered mat list: current mats newest first, retired last (never behind Show more)
2 one Brand lock button: only <brand> tiles/mats + racks, shown under the brand menu and above the deck
3 racks follow only the lock / racks filter (a tiles 'same brand' tap no longer moves the racks)
4 rack colour pick: pick up the mat's accent colours, never the tile back's own colour (no tonal agate+green);
  variety: near-ties rotate per tile set, the best one most often
5 multicolour racks: one of each colour at the 4 seats (OMM pink/yellow/teal/blue), card shows all 4
6 Table view 'Same brand as my mat' text wraps on a phone
7 a new mat / door clears an old match card
usage: lockracks1248.py <index.html> <mcdir>"""
import sys,base64
p,mc=sys.argv[1],sys.argv[2]
s=open(p).read()
du=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
K='www.ohmymahjong.com/acrylic-rack-and-pusher-set'
seats=[du(f'{mc}/omm_{n}.webp') for n in ('pink','yellow','teal','blue')]
stack=du(f'{mc}/omm_stack.webp')
# 1 + 2 hooks into the two deck headers
a="<div class=\"shrow\">${head(2,'Swipe the tiles',sub)}"
assert s.count(a)==1; s=s.replace(a,"${typeof LOCKBAR==='function'?LOCKBAR():''}"+a)
b="el.innerHTML=`<div class=\"shrow\">${head(2,'Mat-ching'"
assert s.count(b)==1; s=s.replace(b,"el.innerHTML=`${typeof LOCKBAR==='function'?LOCKBAR():''}<div class=\"shrow\">${head(2,'Mat-ching'")
# 3 rkBrand
o="function rkBrand(){try{if(S.f.r&&S.f.r.brand)return S.f.r.brand;if(S.door==='mat'&&S.f.t&&S.f.t.brand)return S.f.t.brand;if(S.door!=='mat'&&S.f.m&&S.f.m.brand)return S.f.m.brand;}catch(e){}return ''}"
assert s.count(o)==1; s=s.replace(o,"function rkBrand(){try{if(S.blk)return S.blk;if(S.f.r&&S.f.r.brand)return S.f.r.brand;}catch(e){}return ''}/*v1248: only the lock or the racks filter*/")
# 4 score + variety
o=s[s.index('function rkScore(k,s,mat){'):s.index('/*v1244: the racks follow the TILE back first, then the mat*/')]
s=s.replace(o,"""function rkScore(k,s,mat){const h=R[k]&&R[k].hx;if(!h)return 99;const L=hex2lab(h),d=c=>Math.hypot(L[0]-c[0],L[1]-c[1],L[2]-c[2]),C=c=>Math.hypot(c[1],c[2]);
  const sw=((M[mat]&&M[mat].ms)||[]).filter(x=>x[1]>=.04).map(x=>[hex2lab(x[0]),x[1]]);if(!sw.length)return 60;let fit;
  if(C(L)<14){const nn=sw.filter(x=>C(x[0])<14).map(x=>d(x[0]));fit=(nn.length?Math.min(...nn):60)+8}
  else fit=Math.min(...sw.map(([c,sh])=>d(c)-.3*C(c)-(sh<=.10?8:0)))-.12*C(L);
  const bk=TVD.backs[s.slug]&&TVD.backs[s.slug].b;const t=bk?d(hex2lab(bk)):99;return fit+Math.max(0,32-t)*.9+((TVD.mc&&TVD.mc[k])?3:0)}""")
s=s.replace('/*v1244: the racks follow the TILE back first, then the mat*/','/*v1248 (Tiffany Nov 30 5:11pm): pick up the MAT’s accent colours; a rack the same colour as the tile backs is tonal and loses*/')
o="const all=Object.keys(R).filter(k=>rackOK(k,s)&&inB(k)).map(k=>[rkScore(k,s,mat)+(OOS('r',k)?40:0),k]).sort((x,y)=>x[0]-y[0]);if(all.length)return all[0][1];"
assert s.count(o)==1
s=s.replace(o,"const all=Object.keys(R).filter(k=>rackOK(k,s)&&inB(k)).map(k=>[rkScore(k,s,mat)+(OOS('r',k)?40:0),k]).sort((x,y)=>x[0]-y[0]);if(all.length){const top=all.filter(x=>x[0]<=all[0][0]+6).slice(0,3);const slots=[top[0][1],top[0][1],top[0][1],...top.slice(1).map(x=>x[1])];let hh=0;for(const ch of s.slug+'|'+mat)hh=(hh*31+ch.charCodeAt(0))>>>0;return slots[hh%slots.length]}")
# 5 multicolour seats in Table view
o="rack2?rackImg(rack2):Promise.resolve(null)]);"
assert s.count(o)==1
s=s.replace(o,o+"const MCI=(TVD.mc&&TVD.mc[rack])?await Promise.all(TVD.mc[rack].map(u=>load(u).then(shaveA))):null;")
o="c.drawImage(ri2&&(p.sd==='E'||p.sd==='W')?ri2:ri,-L/2,-Dp/2,L,Dp)"
assert s.count(o)==1
s=s.replace(o,"c.drawImage(MCI?MCI[['S','E','N','W'].indexOf(p.sd)]||ri:(ri2&&(p.sd==='E'||p.sd==='W')?ri2:ri),-L/2,-Dp/2,L,Dp)")
js=r"""<script>/* v1248 brand lock + list order + multicolour racks (Tiffany Nov 30 5:11pm) */
(function(){
TVD.mc=TVD.mc||{};TVD.mc[%(K)s]=%(SEATS)s;TVD.ro=TVD.ro||{};TVD.ro[%(K)s]=%(STACK)s;
S.blk=S.blk||'';
const _dm0=doorMats0;doorMats0=function(){const ids=_dm0();if(!S.mbr||(S.dfams||[]).filter(x=>x!=='holiday').length)return ids;const P=new Map(Object.keys(M).map((k,i)=>[k,i]));return ids.slice().sort((a,b)=>(!!M[a].rt-!!M[b].rt)||(P.get(b)-P.get(a)));};
function BLS(){if(!S.blk)return;if(S.door==='mat'){if(S.dmat)S.f.t.mat=S.dmat;S.f.t.brand=S.blk;S.mbr=S.blk;}else{S.f.m.brand=S.blk;S.tbrand=S.blk;}S.f.r.brand=S.blk;}
window.BLS=BLS;
const LBR=()=>S.blk||(S.door==='mat'?((S.dmat&&M[S.dmat]&&M[S.dmat].bn)||S.mbr||''):(S.tbrand||(S.set!=null&&D.sets[S.set]?D.sets[S.set].maker:'')));
window.LOCKBAR=function(){const B=LBR();if(!B)return '';const on=S.blk===B;const what=S.door==='mat'?'tiles + racks':'mats + racks';return `<div class="blkw"><button type="button" class="blkb${on?' on':''}" data-blk="${esc(B)}" aria-pressed="${on}">🔒 Brand lock${on?': on':''}</button><span class="blkt">${on?`Only ${esc(BDN(B))} ${what}. Tap to turn off.`:`Show only ${esc(BDN(B))} ${what}`}</span></div>`};
['renderTiles','renderMats','renderRacks'].forEach(n=>{const f=window[n];if(typeof f!=='function')return;window[n]=function(){try{BLS()}catch(e){}return f.apply(this,arguments)}});
const _mbm=matBrandMenu;matBrandMenu=function(){const h=_mbm();return S.mbr&&!S.dmat?h+LOCKBAR():h};
const _bm=brandMenu;brandMenu=function(){const h=_bm();return S.tbrand&&S.set==null?h+LOCKBAR():h};
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-blk]');if(!b)return;e.preventDefault();e.stopPropagation();const B=b.dataset.blk,on=S.blk===B;
 if(on){S.blk='';if(S.f.t)S.f.t.brand='';if(S.f.m)S.f.m.brand='';S.f.r.brand='';}else{S.blk=B;}S.tpeek=null;S.peek=null;try{BLS()}catch(x){}
 try{renderAll()}catch(x){}try{toast(on?'Brand lock off':'Brand lock on: only '+BDN(B))}catch(x){}try{trk('brandlock',{x:on?'':B,door:S.door})}catch(x){}},true);
/* a new mat, a new door or a restart clears an old card (Tiffany: swiped and the deck was stuck on an old card) */
document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('[data-dmat],[data-dchange],[data-door],[data-restart],[data-startover]');if(!t)return;if(t.matches('[data-door],[data-restart],[data-startover]'))S.blk='';S.made=false;},true);
document.addEventListener('change',e=>{if(e.target.id==='mbr'&&S.blk&&e.target.value!==S.blk)S.blk='';if(e.target.id==='tbr'&&S.blk&&e.target.value!==S.blk)S.blk='';},true);
const st=document.createElement('style');st.textContent='.chip.lockb{display:none!important}.blkw{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:10px 0 6px}.blkb{border:2px solid #1f3a6b;background:#fff;color:#1f3a6b;border-radius:999px;padding:8px 14px;font:700 14px/1.2 var(--body);cursor:pointer}.blkb.on{background:#1f3a6b;color:#fff}.blkt{font:13px/1.35 var(--body);color:#444;flex:1 1 160px}.tvpop .tvsame{white-space:normal!important;text-align:left;line-height:1.3;height:auto!important;max-width:100%%}';document.head.appendChild(st);
})();</script>"""%{'K':repr(K).replace("'",'"'),'SEATS':str(seats).replace("'",'"'),'STACK':'"'+stack+'"'}
i=s.rindex('</body>');s=s[:i]+js+s[i:]
s=s.replace('Same brand as my ${w} \\u00b7 ${esc(BD(b))}','Only ${esc(BD(b))} (same as my ${w})')
open(p,'w').write(s);print('ok')
