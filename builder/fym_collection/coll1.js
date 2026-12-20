/*COLL1 My collection (Tiffany Dec 19 5:26pm + 5:32pm, docs/FOR-REBUILD.md): "I own this" on every catalog tile set, mat and rack
  (separate from hearts), a My collection shelf synced like hearts, search-first add, My collection in every picker, and a
  "My collection only" switch that shows nothing but what you own. See your own table. Then see what's new on it.*/
(function(){
const OWN=window.OWN={k:'fym_own_v1',mem:null,get(){if(this.mem)return this.mem;let v=null;try{v=JSON.parse(LS.get(this.k)||'null');}catch(e){}this.mem=Array.isArray(v)?v.filter(x=>typeof x==='string'):[];return this.mem;},
 has(x){return this.get().includes(x);},
 tog(x){const a=this.get(),i=a.indexOf(x);if(i>=0)a.splice(i,1);else{a.unshift(x);if(a.length>600)a.length=600;}LS.set(this.k,JSON.stringify(a));try{if(ACCT.user)acctSave();}catch(e){}return i<0;}};
/* spec 2: one control, three positions. off = the app as it was; on = mine first + the catalog; only = nothing but mine */
const MODES=['off','on','only'],MLAB={off:'Off',on:'On',only:'Only mine'};
S.cmode=(()=>{const v=LS.get('fym_coll_mode');if(MODES.includes(v))return v;if(LS.get('fym_own_only')==='1')return 'only';return OWN.get().length?'on':'off';})();
S.own=S.cmode==='only';try{document.body.classList.toggle('collonly',S.own);}catch(e){}
const KN={t:'tile set',m:'mat',r:'rack'};
const okT=slug=>{const i=D.sets.findIndex(s=>s.slug===slug);return i>=0&&VIS(D.sets[i])?i:-1;};
const okM=id=>{try{return !!(M[id]&&!M[id].hid);}catch(e){return false;}};
const okR=id=>{try{return !!(R[id]&&!R[id].hid);}catch(e){return false;}};
function ownList(k){const o=[];OWN.get().forEach(x=>{const j=x.indexOf(':'),t=x.slice(0,j),id=x.slice(j+1);if(t!==k)return;if(t==='t'){const i=okT(id);if(i>=0)o.push({i,s:D.sets[i]});}else if(t==='m'){if(okM(id))o.push(id);}else if(t==='r'){if(okR(id))o.push(id);}});return o;}
function ownItems(){return {t:ownList('t'),m:ownList('m'),r:ownList('r')};}
window.ownItems=ownItems;
const OWNS=(t,id)=>OWN.has(t+':'+id);
window.OWNP=function(id){try{if(T[id]&&set())return OWNS('t',set().slug);if(M[id])return OWNS('m',id);if(R[id])return OWNS('r',id);}catch(e){}return false;};
window.OWB=function(t,id){const x=t+':'+id,on=OWN.has(x);return `<span class="owb" role="button" tabindex="0" data-own="${esc(x)}" aria-pressed="${on}" aria-label="${on?'In my collection. Tap to take it out':'I own this: add this '+KN[t]+' to My collection'}" title="${on?'In my collection':'I own this'}">${on?'✓ Mine':'+ Mine'}</span>`;};
function ownCount(){return OWN.get().length;}/* raw count: no catalog lookups on the first screen */
function ownSync(x,on){document.querySelectorAll('[data-own]').forEach(el=>{if(x&&el.dataset.own!==x)return;const v=x?on:OWN.has(el.dataset.own);el.setAttribute('aria-pressed',v);el.textContent=v?'✓ Mine':'+ Mine';el.setAttribute('aria-label',v?'In my collection. Tap to take it out':'I own this: add to My collection');el.title=v?'In my collection':'I own this';});
 const n=ownCount();document.querySelectorAll('.tbx [data-cmenu]').forEach(el=>{el.innerHTML=CIC+(n?`<b>${n}</b>`:'');el.dataset.m=S.cmode;el.setAttribute('aria-label','My collection: '+MLAB[S.cmode]);});document.querySelectorAll('[data-mycoll]').forEach(el=>{if(el.classList.contains('tbb'))return;if(el.classList.contains('mystars')||el.closest('.stabs'))el.innerHTML=`${CIC} My collection${n?` <b>${n}</b>`:''}`;});}
window.ownSync=ownSync;
const CIC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 12h18M8 8h2M8 16h2"/></svg>';
window.collLink=function(){const n=ownCount();return `<button type="button" class="mystars mycoll" data-mycoll>${CIC} My collection${n?` <b>${n}</b>`:''}</button>`;};
/* the shelf */
const SH={tab:'t',q:''};
function rerenderAll(){try{S.peek=null;renderAll();}catch(e){}}
function shelfHTML(){const o=ownItems(),n=o.t.length+o.m.length+o.r.length,tab=SH.tab;
 const who=(typeof ACCT!=='undefined'&&ACCT.user)?`<p class="shint">Saved to your account (${esc(ACCT.user.email||'')}).</p>`:`<p class="shint">Saved on this device. <button type="button" class="alnk" data-acct style="padding:0;color:#2f7f7a;font-weight:700">Sign in</button> to keep it on every device.</p>`;
 const tabs=`<div class="stabs ctabs" role="tablist">${[['t','Tiles',o.t.length],['m','Mats',o.m.length],['r','Racks',o.r.length]].map(([k,l,c])=>`<button type="button" data-ctab="${k}" aria-pressed="${tab===k}">${l}${c?` (${c})`:''}</button>`).join('')}</div>`;
 const sw=`${seg()}<small class="ownh">${{off:'Off: the app as it was, just the catalog.',on:'On: your pieces first in every list, the catalog after them.',only:'Only mine: nothing but what you own, and nothing to buy on screen.'}[S.cmode]}</small>`;
 const add=`<div class="cadd"><label for="cq">Add something you own</label><input id="cq" type="search" enterkeyhint="search" autocomplete="off" placeholder="Search any tile set, mat or rack by name or brand" value="${esc(SH.q)}"><div id="cqr" class="cqr" role="listbox"></div>${typeof COLLADD==='function'?COLLADD():''}</div>`;
 const it=(img,nm,br,x,act,lab,contain,more)=>`<div class="cit"><button type="button" class="sit" ${act}><img src="${img}" alt="" loading="lazy"${contain?' style="object-fit:contain"':''}><span>${esc(nm)}</span><small>${esc(br)}</small></button>${OWB(x.split(':')[0],x.slice(x.indexOf(':')+1))}<button type="button" class="cgo" ${act}>${lab}</button>${more||''}</div>`;
 const tmore=r=>`<div class="cgo2">${window.COLLNEW?`<button type="button" data-ownnew="${r.i}">New for my tiles</button>`:''}<button type="button" data-ownstyle="${r.i}">Shop my collection</button></div>`;
 let body='';
 if(tab==='t')body=o.t.length?`<div class="sgrid">${o.t.map(r=>it(pile(r.s),r.s.name,BDN(r.s.maker),'t:'+r.s.slug,`data-ownt="${r.i}"`,'Find mats for these tiles',0,tmore(r))).join('')}</div>`:'<p class="sempty">No tile sets yet. Search above, or tap + Mine on any tile set in the app.</p>';
 if(tab==='m')body=o.m.length?`<div class="sgrid">${o.m.map(id=>it(matTh(id),MN(id),BDN(M[id].bn||''),'m:'+id,`data-ownm="${esc(id)}"`,'Try on my tiles')).join('')}</div>`:'<p class="sempty">No mats yet. Search above, or tap + Mine on any mat in the app.</p>';
 if(tab==='r')body=o.r.length?`<div class="sgrid">${o.r.map(id=>it(rackSrc(id),shortR(id),BDN(R[id].bn||''),'r:'+id,`data-ownr="${esc(id)}"`,'Use these racks',1)).join('')}</div>`:'<p class="sempty">No racks yet. Search above, or tap + Mine on any rack in the app.</p>';
 return `<div class="sbox cbox" role="dialog" aria-label="My collection"><button type="button" class="sclose" data-starsclose aria-label="Close">✕</button><h2>${CIC} My collection</h2><p class="ctag">See your own table. Then see what’s new on it.</p>${who}<div class="ownw sh">${sw}</div>${add}${wot()}${tabs}${body}</div>`;}
/* spec 3.2: "What's on your table?" pick a brand, tap everything you own */
let BRANDS=null;
function brands(){if(BRANDS)return BRANDS;const c={};const add=(b,k)=>{if(!b||b==='Mahjong Studios'||b==='My own')return;(c[b]=c[b]||{t:0,m:0,r:0})[k]++;};
 D.sets.forEach(s=>{if(VIS(s)&&!s.mine)add(s.maker,'t');});
 try{const L=(window.FYMLAZY&&FYMLAZY.mids?FYMLAZY.mids():Object.keys(M));for(const id of L){const mr=window.FYMLAZY&&FYMLAZY.mrow?FYMLAZY.mrow(id):M[id];if(mr&&!mr.hid&&!mr.mine)add(mr.bn,'m');}}catch(e){}
 try{Object.keys(R).forEach(k=>{if(!R[k].hid&&!R[k].mine)add(R[k].bn,'r');});}catch(e){}
 BRANDS=Object.keys(c).sort((a,b)=>BDN(a).localeCompare(BDN(b))).map(b=>[b,c[b]]);return BRANDS;}
function wot(){const v=SH.brand||'';
 let g='';if(v){const it=(x,img,n,k,c)=>{const on=OWN.has(x);return `<button type="button" class="cqi wti" data-ownadd="${esc(x)}" aria-pressed="${on}"><img src="${img}" alt=""${c?' style="object-fit:contain"':''}><span><b>${esc(n)}</b><small>${k}</small></span><em>${on?'✓ Mine':'+ Mine'}</em></button>`;};
  const ts=D.sets.map((s,i)=>[s,i]).filter(([s])=>VIS(s)&&!s.mine&&s.maker===v).map(([s])=>it('t:'+s.slug,pile(s),s.name,'Tiles'+((T[s.tile]||{}).rt?' · retired':'')));
  let ms=[];try{const L=(window.FYMLAZY&&FYMLAZY.mids?FYMLAZY.mids():Object.keys(M));for(const id of L){const mr=window.FYMLAZY&&FYMLAZY.mrow?FYMLAZY.mrow(id):M[id];if(mr&&!mr.hid&&mr.bn===v){ms.push(id);if(ms.length>=120)break;}}}catch(e){}
  ms=ms.map(id=>it('m:'+id,matTh(id),MN(id),'Mat'+(M[id]&&M[id].rt?' · retired':'')));
  let rs=[];try{rs=Object.keys(R).filter(k=>!R[k].hid&&R[k].bn===v).map(k=>it('r:'+k,rackSrc(k),shortR(k),'Racks',1));}catch(e){}
  const sec=(l,a)=>a.length?`<h4>${l} (${a.length})</h4><div class="wtg">${a.join('')}</div>`:'';
  g=`<div class="wtr">${sec('Tile sets',ts)}${sec('Mats',ms)}${sec('Racks',rs)}</div>`;}
 const opts=SH.wt||v?brands().map(([b,c])=>`<option value="${esc(b)}"${b===v?' selected':''}>${esc(BDN(b))} (${c.t+c.m+c.r})</option>`).join(''):'';
 return `<details class="cwt" ${SH.wt||v?'open':''}><summary>What’s on your table? Pick a brand, tap all you own</summary><select id="cbr" aria-label="Brand"><option value="">Choose a brand</option>${opts}</select>${g}</details>`;}
document.addEventListener('toggle',e=>{if(e.target&&e.target.classList&&e.target.classList.contains('cwt')){const was=SH.wt;SH.wt=e.target.open;if(SH.wt&&!was)collRefresh();}},true);
document.addEventListener('change',e=>{if(e.target&&e.target.id==='cbr'){SH.brand=e.target.value;trk('own',{x:'brand:'+SH.brand.slice(0,40)});collRefresh();}});
function openColl(tab){if(tab)SH.tab=tab;else if(!SH.tab0){const o=ownItems();SH.tab=o.t.length||!(o.m.length||o.r.length)?'t':o.m.length?'m':'r';}SH.tab0=1;
 let ov=document.getElementById('starsov');if(!ov){ov=document.createElement('div');ov.id='starsov';document.body.appendChild(ov);}ov.dataset.k='coll';ov.innerHTML=shelfHTML();if(SH.q)cqSearch();trk('coll',{x:SH.tab+':'+ownCount()});}
window.openColl=openColl;
function collRefresh(){const ov=document.getElementById('starsov');if(ov&&ov.dataset.k==='coll'){const f=document.activeElement&&document.activeElement.id,y=ov.scrollTop;ov.innerHTML=shelfHTML();if(SH.q)cqSearch();ov.scrollTop=y;if(f){const e=document.getElementById(f);if(e){e.focus();try{if(f==='cq')e.setSelectionRange(e.value.length,e.value.length);}catch(x){}}}}}
/* search-first add: the whole catalog by name + brand */
function cqSearch(){const box=document.getElementById('cqr');if(!box)return;const v=NRM(SH.q.trim());if(v.length<2){box.innerHTML='';return;}const toks=v.split(/\s+/);const hit=s=>toks.every(t=>NRM(s).includes(t));
 const ts=D.sets.map((s,i)=>[s,i]).filter(([s])=>VIS(s)&&hit(s.name+' '+(s.maker||''))).slice(0,8).map(([s,i])=>({x:'t:'+s.slug,img:pile(s),n:s.name,b:BDN(s.maker||''),k:'Tiles'}));
 let ms=[];try{const L=(window.FYMLAZY&&FYMLAZY.mids?FYMLAZY.mids():Object.keys(M));for(const id of L){const mr=window.FYMLAZY&&FYMLAZY.mrow?FYMLAZY.mrow(id):M[id];if(!mr||mr.hid||mr.bn==='Mahjong Studios')continue;if(hit(mr.n+' '+(mr.bn||'')+' '+(mr.ak||''))){ms.push(id);if(ms.length>=8)break;}}}catch(e){}
 ms=ms.map(id=>({x:'m:'+id,img:matTh(id),n:MN(id),b:BDN(M[id].bn||''),k:'Mat'}));
 let rs=[];try{rs=Object.keys(R).filter(k=>!R[k].hid&&hit(R[k].n+' '+(R[k].bn||''))).slice(0,6).map(k=>({x:'r:'+k,img:rackSrc(k),n:shortR(k),b:BDN(R[k].bn||''),k:'Racks',c:1}));}catch(e){}
 const all=[...ts,...ms,...rs];
 box.innerHTML=all.length?all.map(r=>{const on=OWN.has(r.x);return `<button type="button" class="cqi" data-ownadd="${esc(r.x)}" aria-pressed="${on}"><img src="${r.img}" alt=""${r.c?' style="object-fit:contain"':''}><span><b>${esc(r.n)}</b><small>${esc(r.k)} · ${esc(r.b)}</small></span><em>${on?'✓ In my collection':'+ Add'}</em></button>`;}).join(''):`<div class="none">Nothing in our catalog by that name. Try the brand name.${typeof COLLADD==='function'?'':''}</div>`;}
/* filters: My collection only (isolation) + My collection first */
const ownT=r=>OWNS('t',(r.s||r).slug);
const pin=(a,f)=>{const y=[],n=[];a.forEach(x=>(f(x)?y:n).push(x));return y.length?[...y,...n]:a;};
{const _f=INSF;INSF=function(k,ids){let a=_f(k,ids);const t=k==='d'?'m':k;if(t==='m'&&S.cnew&&window.COLLNEW){const nw=a.filter(x=>COLLNEW[x]||(M[x]&&M[x].mine));if(nw.length)a=nw;}if(S.own){const f=a.filter(x=>OWNS(t,x));if(k==='d')return f;const have=new Set(f),more=ownList(t).filter(x=>!have.has(x)&&(t!=='r'||!S.rpick||!S.rpick.includes(x)));return [...f,...more];}/* Only mine: every piece you own, ranked ones first */if(S.cmode==='on')return pin(a,x=>OWNS(t,x));return a;};}
{const _g=INSG;INSG=function(g){const a=_g(g);if(S.own){const f=v=>(v||[]).filter(ownT);return Object.assign({},a,{her:f(a.her),alb:f(a.alb),cat:f(a.cat)});}if(S.cmode==='on'&&ownCount()){/* owned rows ahead of every group */const all=[...(a.her||[]),...(a.alb||[]),...(a.cat||[])],o=all.filter(ownT);if(!o.length)return a;const n=v=>(v||[]).filter(r=>!ownT(r));return Object.assign({},a,{her:[...o,...n(a.her)],alb:n(a.alb),cat:n(a.cat)});}return a;};}
if(typeof window.TGF==='function'){const _t=window.TGF;window.TGF=function(all){const a=_t(all);return S.own?a.filter(x=>OWNS('t',x[0].slug)):S.cmode==='on'&&ownCount()?pin(a,x=>OWNS('t',x[0].slug)):a;};}
if(typeof window.TGON==='function'){const _o=window.TGON;window.TGON=()=>_o()||!!S.own;}
window.OWNTV=function(rows,tab){try{const t=tab==='tiles'?'t':tab==='mat'?'m':'r',key=it=>t==='t'?(D.sets[it.k]||{}).slug:it.k;rows.forEach(it=>{if(OWNS(t,key(it))){it.own=1;}});if(S.own)return rows.filter(it=>it.own);if(S.cmode==='off')return rows;return [...rows.filter(it=>it.own),...rows.filter(it=>!it.own)];}catch(e){return rows;}};
/* the chip row in every picker: the switch + "From my collection" quick picks */
function seg(){return `<span class="cseg" role="group" aria-label="My collection"><small>${CIC} My collection</small>${MODES.map(m=>`<button type="button" data-cmode="${m}" aria-pressed="${S.cmode===m}">${MLAB[m]}</button>`).join('')}</span>`;}
window.COLLSEG=seg;
function strip(k){const n=ownCount();if(!n)return `<div class="ownw"><button type="button" class="chip ownadd0" data-mycoll>+ Add what you own</button><small class="ownh">See your own table. Then see what’s new on it.</small></div>`;
 const kk=k==='d'?'m':k==='td'?'t':k,L=ownList(kk);
 const th=x=>kk==='t'?`<button type="button" class="owq" data-ownpick="${k}|${x.i}" title="${esc(x.s.name)}"><img src="${pile(x.s)}" alt="${esc(x.s.name)}"></button>`:kk==='m'?`<button type="button" class="owq" data-ownpick="${k}|${esc(x)}" title="${esc(MN(x))}"><img src="${matTh(x)}" alt="${esc(MN(x))}"></button>`:`<button type="button" class="owq" data-ownpick="${k}|${esc(x)}" title="${esc(shortR(x))}"><img src="${rackSrc(x)}" alt="${esc(shortR(x))}" style="object-fit:contain"></button>`;
 const emp=S.own&&!L.length?`<small class="inse">No ${kk==='t'?'tile sets':kk==='m'?'mats':'racks'} in your collection yet. <button type="button" class="alnk" data-mycoll data-ctabto="${kk}">Add ${kk==='t'?'tile sets':kk==='m'?'mats':'racks'}</button> or <button type="button" class="alnk" data-cmode="on">borrow from the catalog for this table</button>.</small>`:'';
 const nw=k==='m'&&S.set!=null&&window.COLLNEW&&!S.own?`<button type="button" class="chip cnew" data-cnew aria-pressed="${!!S.cnew}">${S.cnew?'✓ ':''}${OWNS('t',(set()||{}).slug)?'New for my tiles':'New mats for these tiles'}</button>${S.cnew?`<small class="ownh">Mats added since ${NEWD()}, best match first.</small>`:''}`:'';
 if(S.cmode==='off')return `<div class="ownw off">${seg()}${nw}</div>`;
 return `<div class="ownw">${seg()}<button type="button" class="chip mini" data-mycoll>Open${n?` (${n})`:''}</button>${nw}${emp}${L.length&&!S.own?`<div class="owr"><small>From my collection</small><div class="ows">${L.slice(0,12).map(th).join('')}</div></div>`:''}</div>`;}
const NEWD=()=>{try{const d=new Date((window.COLLNEWS||'2026-12-02')+'T12:00:00');return d.toLocaleDateString('en-US',{month:'short',day:'numeric'});}catch(e){return 'recently';}};
window.OWNSTRIP=strip;
{const _b=INSB;INSB=function(k){return _b(k)+strip(k);};}
if(typeof window.TINS==='function'){const _t=window.TINS;window.TINS=function(){return _t()+strip('t');};}
/* empty decks in My collection only */
{const _d=deck;deck=function(k){const h=_d(k);if(!S.own||k==='t')return h;try{const L=k==='m'?matDeck():rackDeck();if(!L.length)return `<div class="deck ${k}"><div class="empty">No ${k==='m'?'mats':'racks'} in your collection yet. <button type="button" class="big gh" style="width:auto;padding:10px 16px" data-mycoll data-ctabto="${k}">Add ${k==='m'?'mats':'racks'}</button> <button type="button" class="big gh" style="width:auto;padding:10px 16px" data-cmode="on">Borrow from the catalog for this table</button></div></div>`;}catch(e){}return h;};}
{const _g=tileGrid;tileGrid=function(){const h=_g();if(S.own&&!/data-tile=/.test(h))return `<div class="tvempty owne" style="grid-column:1/-1">No tile sets in your collection${S.tcol&&S.tcol!=='az'?' in this color':''}${S.tbrand?' from this brand':''} yet. <button type="button" class="alnk" data-mycoll data-ctabto="t">Add tile sets</button> or <button type="button" class="alnk" data-cmode="on">borrow from the catalog</button>.</div>`;return h;};}
/* search results: mark + filter */
document.addEventListener('input',e=>{const id=e.target&&e.target.id;if(id==='cq'){SH.q=e.target.value;cqSearch();return;}
 setTimeout(()=>{['msr','tdr','rsr','tsr','dsr','mdr','tgrid','mdgrid'].forEach(bid=>{const box=document.getElementById(bid);if(!box)return;let cut=0;box.querySelectorAll('button').forEach(b=>{let x=null;if(b.dataset.rown)x='r:'+b.dataset.rown;else if(b.dataset.mfront)x='m:'+b.dataset.mfront;else if(b.dataset.tfront!=null&&D.sets[+b.dataset.tfront])x='t:'+D.sets[+b.dataset.tfront].slug;else if(b.dataset.dmat)x='m:'+b.dataset.dmat;else if(b.dataset.tile!=null&&D.sets[+b.dataset.tile])x='t:'+D.sets[+b.dataset.tile].slug;else if(b.dataset.rfront)x='r:'+b.dataset.rfront;if(!x)return;if(S.own&&!OWN.has(x)){b.remove();cut++;return;}if(!b.querySelector('.owb')){const t=x.slice(0,1),i=x.slice(2);b.insertAdjacentHTML('beforeend',OWB(t,i));}});if(cut&&S.own&&!box.querySelector('button[data-tile],button[data-dmat],button[data-mfront],button[data-tfront],button[data-rfront],button[data-rown]')&&!box.querySelector('.owne')){[...box.querySelectorAll('.none,.dempty')].forEach(n=>n.remove());box.insertAdjacentHTML('beforeend',`<div class="tvempty owne" style="grid-column:1/-1">Nothing in your collection matches that. <button type="button" class="alnk" data-ownonly>Search the whole catalog</button> or <button type="button" class="alnk" data-mycoll>add what you own</button>.</div>`);}});},0);},false);
/* clicks (capture, before the card and grid handlers, like the hearts) */
['pointerdown','mousedown','touchstart'].forEach(ev=>document.addEventListener(ev,e=>{if(e.target.closest&&e.target.closest('[data-own],[data-gotit]'))e.stopPropagation();},{capture:true,passive:true}));
document.addEventListener('click',e=>{const q=s=>e.target.closest&&e.target.closest(s);let b;
 if(b=q('[data-own]')){e.preventDefault();e.stopImmediatePropagation();const x=b.dataset.own,on=OWN.tog(x);ownSync(x,on);afterOwn(x,on);trk('own',{x:x.slice(0,1)+(on?':on':':off'),set:x[0]==='t'?x.slice(2):'',mat:x[0]==='m'?x.slice(2):'',rack:x[0]==='r'?x.slice(2):''});
  if(on&&typeof toast==='function'&&!document.querySelector('.utoast'))toast('Added to My collection');collRefresh();if(S.cmode!=='off')rerenderAll();return;}
 if(b=q('[data-ownadd]')){e.preventDefault();e.stopImmediatePropagation();const x=b.dataset.ownadd,on=OWN.tog(x);ownSync(x,on);afterOwn(x,on,1);trk('own',{x:x.slice(0,1)+(on?':add':':off')});if(on&&!SH.brand){SH.tab=x[0];}collRefresh();if(S.cmode!=='off')rerenderAll();return;}
 if(b=q('[data-mycoll]')){e.preventDefault();e.stopImmediatePropagation();cmenuClose();openColl(b.dataset.ctabto||'');return;}
 if(b=q('[data-cmenu]')){e.preventDefault();e.stopImmediatePropagation();cmenuToggle(b);return;}
 if(b=q('[data-cmode]')){e.preventDefault();e.stopImmediatePropagation();const m=b.dataset.cmode;if(m==='only'&&!ownCount()){openColl();if(typeof toast==='function')toast('Add what you own first');return;}setMode(m,'tap');cmenuRefresh();return;}
 if(b=q('[data-cnew]')){e.preventDefault();e.stopImmediatePropagation();S.cnew=!S.cnew;trk('cnew',{x:S.cnew?'on':'off',set:(set()||{}).slug||''});rerenderAll();return;}
 if(b=q('[data-ownnew]')){e.preventDefault();e.stopImmediatePropagation();const i=b.dataset.ownnew;closeStars();S.cnew=true;if(S.cmode==='only')setMode('on','new',1);trk('cnew',{x:'shelf',set:(D.sets[+i]||{}).slug||''});if(S.door!=='tiles'){S.door='tiles';S.ddeck=false;S.dkeep=null;}starFake('data-tile',i);return;}
 if(b=q('[data-ownstyle]')){e.preventDefault();e.stopImmediatePropagation();const i=b.dataset.ownstyle;closeStars();S.cnew=false;setMode('only','shopmine',1);trk('own',{x:'shopmine'});if(S.door!=='tiles'){S.door='tiles';S.ddeck=false;S.dkeep=null;}starFake('data-tile',i);return;}
 if(b=q('[data-cbrg]')){e.preventDefault();e.stopImmediatePropagation();SH.brand='';collRefresh();return;}
 if(b=q('[data-ctab]')){e.preventDefault();e.stopImmediatePropagation();SH.tab=b.dataset.ctab;collRefresh();return;}
 if(q('[data-ownonly]')){e.preventDefault();e.stopImmediatePropagation();if(!S.own&&!ownCount()){openColl();if(typeof toast==='function')toast('Add what you own first');return;}setMode(S.own?'on':'only','tap');return;}
 if(b=q('[data-ownt]')){e.preventDefault();e.stopImmediatePropagation();const i=b.dataset.ownt;closeStars();if(S.door!=='tiles'){S.door='tiles';S.ddeck=false;S.dkeep=null;}starFake('data-tile',i);return;}
 if(b=q('[data-ownm]')){e.preventDefault();e.stopImmediatePropagation();const id=b.dataset.ownm;closeStars();
  if(S.set!=null&&S.door!=='mat'){starFake('data-mfront',id);return;}S.door='mat';S.ddeck=false;S.dkeep=null;S.tilesOpen=true;starFake('data-dmat',id);window.scrollTo({top:0,behavior:'smooth'});return;}
 if(b=q('[data-ownr]')){e.preventDefault();e.stopImmediatePropagation();const id=b.dataset.ownr;
  if(S.set==null||!S.fav){if(typeof toast==='function')toast('Pick your tiles and a mat first. Your racks will be waiting.');return;}closeStars();S.tvrf=id;delete S.rseen[id];renderRacks();steps();try{jump('s-racks');}catch(x){}return;}
 if(b=q('[data-ownpick]')){e.preventDefault();e.stopImmediatePropagation();const v=b.dataset.ownpick,j=v.indexOf('|'),k=v.slice(0,j),id=v.slice(j+1);trk('own',{x:'pick:'+k});
  if(k==='t'){starFake('data-tile',id);return;}if(k==='td'){starFake('data-tfront',id);return;}if(k==='d'){starFake('data-dmat',id);return;}if(k==='m'){starFake('data-mfront',id);return;}
  if(k==='r'){S.tvrf=id;delete S.rseen[id];renderRacks();return;}return;}
},true);
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.closest&&e.target.closest('[data-own],[data-gotit]')){e.preventDefault();e.target.click();}});
/* My hearts sheet: a My collection tab beside it */
{const _o=openStars;openStars=function(){_o.apply(this,arguments);const t=document.querySelector('#starsov .stabs');if(t&&!t.querySelector('[data-mycoll]'))t.insertAdjacentHTML('beforeend',`<button type="button" data-mycoll aria-pressed="false">${CIC} My collection${ownCount()?` (${ownCount()})`:''}</button>`);};}
/* the account carries the collection too */
{const _m=acctMerge;acctMerge=function(){try{const c=acctMeta(),co=Array.isArray(c.own)?c.own:[],loc=OWN.get();let ch=false;co.forEach(x=>{if(typeof x==='string'&&!loc.includes(x)){loc.push(x);ch=true;}});if(ch){LS.set(OWN.k,JSON.stringify(loc));ownSync('',false);}if(!LS.get('fym_coll_mode')&&MODES.includes(c.cmode)&&c.cmode!==S.cmode)setMode(c.cmode,'acct',1);}catch(e){}return _m.apply(this,arguments);};}
/* top bar: My collection beside My hearts */
try{{const tb=document.querySelector('.tbx [data-mystars]');const old=document.querySelector('.tbx [data-mycoll]');if(old)old.remove();if(tb&&!document.querySelector('.tbx [data-cmenu]'))tb.insertAdjacentHTML('afterend',`<button type="button" class="tbb tbc" data-cmenu data-m="${S.cmode}" aria-haspopup="dialog" aria-label="My collection: ${MLAB[S.cmode]}">${CIC}${ownCount()?`<b>${ownCount()}</b>`:''}</button>`);}}catch(e){}
{const _s=starsLink;starsLink=function(){return _s()+collLink();};}
/* the match card: a piece you own says so instead of Shop; the shopping list leaves it out */
{const _t=shopText;shopText=function(){let t;const _pc=pieces;try{pieces=function(){return _pc().filter(id=>!OWNP(id));};t=_t();}catch(e){t=null;}finally{pieces=_pc;}if(t==null)t=_t();t=t.replace(/\n{3,}/g,'\n\n');/* owned pieces: no link, no code line */try{const own=pieces().filter(id=>OWNP(id));if(!own.length)return t;const nm=id=>T[id]?set().name:R[id]?shortR(id):MN(id);return t+'\n\nAlready in my collection: '+own.map(nm).join(', ');}catch(e){return t;}};}
/* ---- spec 1-3, 5 (Dec 19 5:40pm, docs/fym/MY-COLLECTION-SPEC.md) ---- */
function setMode(m,why,quiet){if(!MODES.includes(m))return;const was=S.cmode;S.cmode=m;S.own=m==='only';if(m==='only')S.cnew=false;LS.set('fym_coll_mode',m);LS.set('fym_own_only',S.own?'1':'0');
 try{document.body.classList.toggle('collonly',S.own);}catch(e){}try{if(ACCT.user)acctSave();}catch(e){}if(was!==m)trk('cmode',{x:m+(why?':'+why:'')});
 ownSync('',false);collRefresh();rerenderAll();try{if(typeof grid==='function'&&document.body.classList.contains('tvmode'))grid();}catch(x){}
 if(!quiet&&was!==m&&typeof toast==='function')toast({off:'My collection off: just the catalog',on:'Your pieces first, then the catalog',only:'Only what you own'}[m]);}
window.collMode=setMode;
/* after a piece goes in or out: the first piece turns the collection on; taking one out can be undone; signed out, offer to save after 3 */
function afterOwn(x,on){
 if(on&&S.cmode==='off'&&!LS.get('fym_coll_mode'))setMode('on','first',1);
 if(!on)utoast('Taken out of My collection','Undo',()=>{if(!OWN.has(x)){OWN.tog(x);ownSync(x,true);collRefresh();if(S.cmode!=='off')rerenderAll();}});
 if(on&&ownCount()===3&&!(typeof ACCT!=='undefined'&&ACCT.user)&&!LS.get('fym_own_saveask')){LS.set('fym_own_saveask','1');setTimeout(()=>utoast('Save my collection on every device','Sign in',()=>{const a=document.querySelector('.tbb[data-acct]');if(a)a.click();}),1900);}}
function utoast(t,lab,fn){document.querySelectorAll('.toast').forEach(x=>x.remove());const d=document.createElement('div');d.className='toast utoast';d.setAttribute('role','status');
 d.innerHTML=`<span>${esc(t)}</span><button type="button">${esc(lab)}</button>`;d.querySelector('button').addEventListener('click',ev=>{ev.preventDefault();ev.stopPropagation();d.remove();try{fn();}catch(e){}},true);
 document.body.appendChild(d);setTimeout(()=>d.remove(),6000);}
window.utoast=utoast;
/* the header control: one tap shows the three positions + the shelf */
function cmenuHTML(){const n=ownCount();return `<div class="cmh">${CIC} My collection</div>${seg()}<p class="cmp">${{off:'Off: just the catalog, as before.',on:'On: your pieces first in every list, then the catalog.',only:'Only mine: nothing but what you own, nothing to buy on screen.'}[S.cmode]}</p><button type="button" class="cmo" data-mycoll>${n?`Open My collection (${n})`:'Add what you own'}</button>`;}
function cmenuToggle(b){let m=document.getElementById('cmenu');if(m){m.remove();return;}m=document.createElement('div');m.id='cmenu';m.setAttribute('role','dialog');m.setAttribute('aria-label','My collection');m.innerHTML=cmenuHTML();document.body.appendChild(m);
 try{const r=b.getBoundingClientRect();m.style.top=(r.bottom+8)+'px';m.style.right=Math.max(8,innerWidth-r.right-40)+'px';}catch(e){}trk('own',{x:'menu:'+S.cmode});}
function cmenuRefresh(){const m=document.getElementById('cmenu');if(m)m.innerHTML=cmenuHTML();}
function cmenuClose(){const m=document.getElementById('cmenu');if(m)m.remove();}
document.addEventListener('click',e=>{const m=document.getElementById('cmenu');if(m&&!(e.target.closest&&e.target.closest('#cmenu,[data-cmenu]')))m.remove();},false);
document.addEventListener('keydown',e=>{if(e.key==='Escape')cmenuClose();});
/* My hearts: "Got it!" moves a want to own (window capture: the hearts sheet handles its own clicks on document) */
window.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-gotit]');if(!b)return;{e.preventDefault();e.stopImmediatePropagation();const x=b.dataset.gotit;if(!OWN.has(x)){OWN.tog(x);afterOwn(x,true);}if(STAR.has(x))STAR.tog(x);try{starSync('',false);}catch(er){}try{if(ACCT.user)acctSave();}catch(er){}trk('own',{x:'gotit:'+x[0]});ownSync('',false);
  utoast('Moved to My collection','Undo',()=>{if(OWN.has(x))OWN.tog(x);if(!STAR.has(x))STAR.tog(x);try{starSync('',false);if(ACCT.user)acctSave();}catch(er){}ownSync('',false);if(document.querySelector('#starsov .sbox:not(.cbox)'))openStars();rerenderAll();});
  if(document.querySelector('#starsov .sbox:not(.cbox)'))openStars();if(S.cmode!=='off')rerenderAll();}},true);

{const _o=openStars;openStars=function(){_o.apply(this,arguments);try{document.querySelectorAll('#starsov .sbox:not(.cbox) [data-starst],#starsov .sbox:not(.cbox) [data-starsm],#starsov .sbox:not(.cbox) .sgrid a.sit').forEach(el=>{let x=null;
  if(el.dataset.starst!=null){const s_=D.sets[+el.dataset.starst];if(s_)x='t:'+s_.slug;}else if(el.dataset.starsm)x='m:'+el.dataset.starsm;else{const ow=el.querySelector('[data-own]');if(ow)x=ow.dataset.own;}
  if(x&&!OWN.has(x)&&!el.querySelector('.gotit'))el.insertAdjacentHTML('beforeend',`<span class="gotit" role="button" tabindex="0" data-gotit="${esc(x)}" title="I bought it: move it to My collection">Got it!</span>`);});}catch(e){}};}
/* a piece you own: no code line; in Only mine no prices and no brand-code note */
window.OWNO=function(o){try{if(!o)return false;if(o.mine)return true;const s_=set();if(s_&&T[s_.tile]===o)return OWNS('t',s_.slug);if(S.fav&&M[S.fav]===o)return OWNS('m',S.fav);const r=(S.rpick||[]).find(k=>R[k]===o);return r?OWNS('r',r):false;}catch(e){return false;}};
if(typeof window.PRC==='function'){const _p=window.PRC;window.PRC=function(){return S.own?'':_p.apply(this,arguments);};}
if(typeof bnote==='function'){const _n=bnote;bnote=function(){return S.own?'':_n.apply(this,arguments);};}
/* QA HOLD Dec 20: pin owned first after every other wrapper (Table view her-picks sort, tile grid sorts) */
if(typeof matDeck==='function'){const _m=matDeck;matDeck=function(){const d=_m.apply(this,arguments);try{if(S.cmode==='on'&&!S.own&&ownCount()){const f=d.length&&((S.tvforce!=null&&d[0]===S.tvforce)||(S.mfront!=null&&d[0]===S.mfront&&S.mfset===S.set))?d[0]:null;const r=pin(f!=null?d.slice(1):d,x=>OWNS('m',x));return f!=null?[f,...r]:r;}}catch(e){}return d;};}
{const _g2=tileGrid;tileGrid=function(){const h=_g2.apply(this,arguments);try{if(S.cmode!=='on'||S.own||!ownCount())return h;const P=h.split(/(?=<button type="button" data-tile=")|(?=<h4 )/);const out=[];let run=[];const flush=()=>{if(run.length){out.push(...pin(run,c=>{const m=/^<button type="button" data-tile="(\d+)"/.exec(c);return !!(m&&D.sets[+m[1]]&&OWNS('t',D.sets[+m[1]].slug));}));run=[];}};P.forEach(c=>{if(/^<button type="button" data-tile="/.test(c))run.push(c);else{flush();out.push(c);}});flush();return out.join('');}catch(e){return h;}};}
{/* Dec 20 QA HOLD 2: no body-wide MutationObserver (writing the heading re-fired it forever and froze "Make it official"); write only on change, after renders */const sh=()=>{try{const h=document.querySelector('#s-card .shop>h3, .shop>h3');if(h){if(!h.dataset.o)h.dataset.o=h.textContent;const w=S.own?'Your pieces':h.dataset.o;if(h.textContent!==w)h.textContent=w;const p=h.parentNode.querySelector('.shp');const dv=S.own?'none':'';if(p&&p.style.display!==dv)p.style.display=dv;}document.querySelectorAll('.r2make').forEach(b=>{if(b.dataset.al==null)b.dataset.al=b.getAttribute('aria-label')||'';const want=S.own?'Make my match card':b.dataset.al;if(want){if(b.getAttribute('aria-label')!==want)b.setAttribute('aria-label',want);}else if(b.hasAttribute('aria-label'))b.removeAttribute('aria-label');});}catch(e){}};window.COLLSH=sh;
 if(typeof renderCard==='function'){const _rc=renderCard;renderCard=function(){const r=_rc.apply(this,arguments);sh();return r;};}
 if(typeof renderAll==='function'){const _ra=renderAll;renderAll=function(){const r=_ra.apply(this,arguments);sh();return r;};}}
try{if(window.__imgsReady)renderAll();}catch(e){}
})();
