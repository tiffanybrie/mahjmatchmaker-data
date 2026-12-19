/*COLL1 My collection (Tiffany Dec 19 5:26pm + 5:32pm, docs/FOR-REBUILD.md): "I own this" on every catalog tile set, mat and rack
  (separate from hearts), a My collection shelf synced like hearts, search-first add, My collection in every picker, and a
  "My collection only" switch that shows nothing but what you own. See your own table. Then see what's new on it.*/
(function(){
const OWN=window.OWN={k:'fym_own_v1',mem:null,get(){if(this.mem)return this.mem;let v=null;try{v=JSON.parse(LS.get(this.k)||'null');}catch(e){}this.mem=Array.isArray(v)?v.filter(x=>typeof x==='string'):[];return this.mem;},
 has(x){return this.get().includes(x);},
 tog(x){const a=this.get(),i=a.indexOf(x);if(i>=0)a.splice(i,1);else{a.unshift(x);if(a.length>600)a.length=600;}LS.set(this.k,JSON.stringify(a));try{if(ACCT.user)acctSave();}catch(e){}return i<0;}};
S.own=LS.get('fym_own_only')==='1';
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
 const n=ownCount();document.querySelectorAll('[data-mycoll]').forEach(el=>{el.innerHTML=el.classList.contains('tbb')?CIC+(n?`<b>${n}</b>`:''):`${CIC} My collection${n?` <b>${n}</b>`:''}`;});}
window.ownSync=ownSync;
const CIC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 12h18M8 8h2M8 16h2"/></svg>';
window.collLink=function(){const n=ownCount();return `<button type="button" class="mystars mycoll" data-mycoll>${CIC} My collection${n?` <b>${n}</b>`:''}</button>`;};
/* the shelf */
const SH={tab:'t',q:''};
function rerenderAll(){try{S.peek=null;renderAll();}catch(e){}}
function shelfHTML(){const o=ownItems(),n=o.t.length+o.m.length+o.r.length,tab=SH.tab;
 const who=(typeof ACCT!=='undefined'&&ACCT.user)?`<p class="shint">Saved to your account (${esc(ACCT.user.email||'')}).</p>`:`<p class="shint">Saved on this device. <button type="button" class="alnk" data-acct style="padding:0;color:#2f7f7a;font-weight:700">Sign in</button> to keep it on every device.</p>`;
 const tabs=`<div class="stabs ctabs" role="tablist">${[['t','Tiles',o.t.length],['m','Mats',o.m.length],['r','Racks',o.r.length]].map(([k,l,c])=>`<button type="button" data-ctab="${k}" aria-pressed="${tab===k}">${l}${c?` (${c})`:''}</button>`).join('')}</div>`;
 const sw=`<button type="button" class="chip ownb" data-ownonly aria-pressed="${!!S.own}">${S.own?'✓ ':''}My collection only</button><small class="ownh">${S.own?'Every list shows only what you own.':'On: every list shows only what you own. Off: the shop comes back around your pieces.'}</small>`;
 const add=`<div class="cadd"><label for="cq">Add something you own</label><input id="cq" type="search" enterkeyhint="search" autocomplete="off" placeholder="Search any tile set, mat or rack by name or brand" value="${esc(SH.q)}"><div id="cqr" class="cqr" role="listbox"></div>${typeof COLLADD==='function'?COLLADD():''}</div>`;
 const it=(img,nm,br,x,act,lab,contain)=>`<div class="cit"><button type="button" class="sit" ${act}><img src="${img}" alt="" loading="lazy"${contain?' style="object-fit:contain"':''}><span>${esc(nm)}</span><small>${esc(br)}</small></button>${OWB(x.split(':')[0],x.slice(x.indexOf(':')+1))}<button type="button" class="cgo" ${act}>${lab}</button></div>`;
 let body='';
 if(tab==='t')body=o.t.length?`<div class="sgrid">${o.t.map(r=>it(pile(r.s),r.s.name,BDN(r.s.maker),'t:'+r.s.slug,`data-ownt="${r.i}"`,'Find mats for these tiles')).join('')}</div>`:'<p class="sempty">No tile sets yet. Search above, or tap + Mine on any tile set in the app.</p>';
 if(tab==='m')body=o.m.length?`<div class="sgrid">${o.m.map(id=>it(matTh(id),MN(id),BDN(M[id].bn||''),'m:'+id,`data-ownm="${esc(id)}"`,'Try on my tiles')).join('')}</div>`:'<p class="sempty">No mats yet. Search above, or tap + Mine on any mat in the app.</p>';
 if(tab==='r')body=o.r.length?`<div class="sgrid">${o.r.map(id=>it(rackSrc(id),shortR(id),BDN(R[id].bn||''),'r:'+id,`data-ownr="${esc(id)}"`,'Use these racks',1)).join('')}</div>`:'<p class="sempty">No racks yet. Search above, or tap + Mine on any rack in the app.</p>';
 return `<div class="sbox cbox" role="dialog" aria-label="My collection"><button type="button" class="sclose" data-starsclose aria-label="Close">✕</button><h2>${CIC} My collection</h2><p class="ctag">See your own table. Then see what’s new on it.</p>${who}${add}<div class="ownw sh">${sw}</div>${tabs}${body}</div>`;}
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
{const _f=INSF;INSF=function(k,ids){const a=_f(k,ids);if(!S.own)return a;return a.filter(x=>OWNS(k==='d'?'m':k,x));};}
{const _g=INSG;INSG=function(g){const a=_g(g);if(!S.own)return a;const f=v=>(v||[]).filter(ownT);return Object.assign({},a,{her:f(a.her),alb:f(a.alb),cat:f(a.cat)});};}
if(typeof window.TGF==='function'){const _t=window.TGF;window.TGF=function(all){const a=_t(all);return S.own?a.filter(x=>OWNS('t',x[0].slug)):a;};}
if(typeof window.TGON==='function'){const _o=window.TGON;window.TGON=()=>_o()||!!S.own;}
window.OWNTV=function(rows,tab){try{const t=tab==='tiles'?'t':tab==='mat'?'m':'r',key=it=>t==='t'?(D.sets[it.k]||{}).slug:it.k;rows.forEach(it=>{if(OWNS(t,key(it))){it.own=1;}});if(S.own)return rows.filter(it=>it.own);return [...rows.filter(it=>it.own),...rows.filter(it=>!it.own)];}catch(e){return rows;}};
/* the chip row in every picker: the switch + "From my collection" quick picks */
function strip(k){const n=ownCount();if(!n)return `<div class="ownw"><button type="button" class="chip ownadd0" data-mycoll>+ Add what you own</button><small class="ownh">See your own table. Then see what’s new on it.</small></div>`;
 const kk=k==='d'?'m':k==='td'?'t':k,L=ownList(kk);
 const th=x=>kk==='t'?`<button type="button" class="owq" data-ownpick="${k}|${x.i}" title="${esc(x.s.name)}"><img src="${pile(x.s)}" alt="${esc(x.s.name)}"></button>`:kk==='m'?`<button type="button" class="owq" data-ownpick="${k}|${esc(x)}" title="${esc(MN(x))}"><img src="${matTh(x)}" alt="${esc(MN(x))}"></button>`:`<button type="button" class="owq" data-ownpick="${k}|${esc(x)}" title="${esc(shortR(x))}"><img src="${rackSrc(x)}" alt="${esc(shortR(x))}" style="object-fit:contain"></button>`;
 const emp=S.own&&!L.length?`<small class="inse">You haven’t added any ${kk==='t'?'tile sets':kk==='m'?'mats':'racks'} yet. <button type="button" class="alnk" data-mycoll>Add what you own</button> or switch My collection only off.</small>`:'';
 return `<div class="ownw"><button type="button" class="chip ownb" data-ownonly aria-pressed="${!!S.own}">${S.own?'✓ ':''}My collection only</button><button type="button" class="chip mini" data-mycoll>My collection${n?` (${n})`:''}</button>${emp}${L.length&&!S.own?`<div class="owr"><small>From my collection</small><div class="ows">${L.slice(0,12).map(th).join('')}</div></div>`:''}</div>`;}
window.OWNSTRIP=strip;
{const _b=INSB;INSB=function(k){return _b(k)+strip(k);};}
if(typeof window.TINS==='function'){const _t=window.TINS;window.TINS=function(){return _t()+strip('t');};}
/* empty decks in My collection only */
{const _d=deck;deck=function(k){const h=_d(k);if(!S.own||k==='t')return h;try{const L=k==='m'?matDeck():rackDeck();if(!L.length)return `<div class="deck ${k}"><div class="empty">None of your ${k==='m'?'mats':'racks'} here yet. <button type="button" class="big gh" style="width:auto;padding:10px 16px" data-ownonly>Show the shop too</button> <button type="button" class="big gh" style="width:auto;padding:10px 16px" data-mycoll>Add what you own</button></div></div>`;}catch(e){}return h;};}
{const _g=tileGrid;tileGrid=function(){const h=_g();if(S.own&&!/data-tile=/.test(h))return `<div class="tvempty owne" style="grid-column:1/-1">No tile sets in your collection${S.tcol&&S.tcol!=='az'?' in this color':''}${S.tbrand?' from this brand':''} yet. <button type="button" class="alnk" data-mycoll>Add what you own</button> or <button type="button" class="alnk" data-ownonly>show the shop too</button>.</div>`;return h;};}
/* search results: mark + filter */
document.addEventListener('input',e=>{const id=e.target&&e.target.id;if(id==='cq'){SH.q=e.target.value;cqSearch();return;}
 setTimeout(()=>{['msr','tdr','rsr','tsr','dsr','mdr','tgrid','mdgrid'].forEach(bid=>{const box=document.getElementById(bid);if(!box)return;let cut=0;box.querySelectorAll('button').forEach(b=>{let x=null;if(b.dataset.rown)x='r:'+b.dataset.rown;else if(b.dataset.mfront)x='m:'+b.dataset.mfront;else if(b.dataset.tfront!=null&&D.sets[+b.dataset.tfront])x='t:'+D.sets[+b.dataset.tfront].slug;else if(b.dataset.dmat)x='m:'+b.dataset.dmat;else if(b.dataset.tile!=null&&D.sets[+b.dataset.tile])x='t:'+D.sets[+b.dataset.tile].slug;else if(b.dataset.rfront)x='r:'+b.dataset.rfront;if(!x)return;if(S.own&&!OWN.has(x)){b.remove();cut++;return;}if(!b.querySelector('.owb')){const t=x.slice(0,1),i=x.slice(2);b.insertAdjacentHTML('beforeend',OWB(t,i));}});if(cut&&S.own&&!box.querySelector('button[data-tile],button[data-dmat],button[data-mfront],button[data-tfront],button[data-rfront],button[data-rown]')&&!box.querySelector('.owne')){[...box.querySelectorAll('.none,.dempty')].forEach(n=>n.remove());box.insertAdjacentHTML('beforeend',`<div class="tvempty owne" style="grid-column:1/-1">Nothing in your collection matches that. <button type="button" class="alnk" data-ownonly>Search the whole catalog</button> or <button type="button" class="alnk" data-mycoll>add what you own</button>.</div>`);}});},0);},false);
/* clicks (capture, before the card and grid handlers, like the hearts) */
['pointerdown','mousedown','touchstart'].forEach(ev=>document.addEventListener(ev,e=>{if(e.target.closest&&e.target.closest('[data-own]'))e.stopPropagation();},{capture:true,passive:true}));
document.addEventListener('click',e=>{const q=s=>e.target.closest&&e.target.closest(s);let b;
 if(b=q('[data-own]')){e.preventDefault();e.stopImmediatePropagation();const x=b.dataset.own,on=OWN.tog(x);ownSync(x,on);trk('own',{x:x.slice(0,1)+(on?':on':':off'),set:x[0]==='t'?x.slice(2):'',mat:x[0]==='m'?x.slice(2):'',rack:x[0]==='r'?x.slice(2):''});
  if(typeof toast==='function')toast(on?'Added to My collection':'Taken out of My collection');collRefresh();if(S.own)rerenderAll();return;}
 if(b=q('[data-ownadd]')){e.preventDefault();e.stopImmediatePropagation();const x=b.dataset.ownadd,on=OWN.tog(x);ownSync(x,on);trk('own',{x:x.slice(0,1)+(on?':add':':off')});if(on){SH.tab=x[0];}collRefresh();if(S.own)rerenderAll();return;}
 if(q('[data-mycoll]')){e.preventDefault();e.stopImmediatePropagation();openColl();return;}
 if(b=q('[data-ctab]')){e.preventDefault();e.stopImmediatePropagation();SH.tab=b.dataset.ctab;collRefresh();return;}
 if(q('[data-ownonly]')){e.preventDefault();e.stopImmediatePropagation();S.own=!S.own;LS.set('fym_own_only',S.own?'1':'0');trk('own',{x:S.own?'only:on':'only:off'});
  if(S.own&&!ownCount()){S.own=false;LS.set('fym_own_only','0');openColl();if(typeof toast==='function')toast('Add what you own first');return;}
  collRefresh();rerenderAll();try{if(typeof grid==='function'&&document.body.classList.contains('tvmode'))grid();}catch(x){}return;}
 if(b=q('[data-ownt]')){e.preventDefault();e.stopImmediatePropagation();const i=b.dataset.ownt;closeStars();if(S.door!=='tiles'){S.door='tiles';S.ddeck=false;S.dkeep=null;}starFake('data-tile',i);return;}
 if(b=q('[data-ownm]')){e.preventDefault();e.stopImmediatePropagation();const id=b.dataset.ownm;closeStars();
  if(S.set!=null&&S.door!=='mat'){starFake('data-mfront',id);return;}S.door='mat';S.ddeck=false;S.dkeep=null;S.tilesOpen=true;starFake('data-dmat',id);window.scrollTo({top:0,behavior:'smooth'});return;}
 if(b=q('[data-ownr]')){e.preventDefault();e.stopImmediatePropagation();const id=b.dataset.ownr;
  if(S.set==null||!S.fav){if(typeof toast==='function')toast('Pick your tiles and a mat first. Your racks will be waiting.');return;}closeStars();S.tvrf=id;delete S.rseen[id];renderRacks();steps();try{jump('s-racks');}catch(x){}return;}
 if(b=q('[data-ownpick]')){e.preventDefault();e.stopImmediatePropagation();const v=b.dataset.ownpick,j=v.indexOf('|'),k=v.slice(0,j),id=v.slice(j+1);trk('own',{x:'pick:'+k});
  if(k==='t'){starFake('data-tile',id);return;}if(k==='td'){starFake('data-tfront',id);return;}if(k==='d'){starFake('data-dmat',id);return;}if(k==='m'){starFake('data-mfront',id);return;}
  if(k==='r'){S.tvrf=id;delete S.rseen[id];renderRacks();return;}return;}
},true);
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.closest&&e.target.closest('[data-own]')){e.preventDefault();e.target.click();}});
/* My hearts sheet: a My collection tab beside it */
{const _o=openStars;openStars=function(){_o.apply(this,arguments);const t=document.querySelector('#starsov .stabs');if(t&&!t.querySelector('[data-mycoll]'))t.insertAdjacentHTML('beforeend',`<button type="button" data-mycoll aria-pressed="false">${CIC} My collection${ownCount()?` (${ownCount()})`:''}</button>`);};}
/* the account carries the collection too */
{const _m=acctMerge;acctMerge=function(){try{const c=acctMeta(),co=Array.isArray(c.own)?c.own:[],loc=OWN.get();let ch=false;co.forEach(x=>{if(typeof x==='string'&&!loc.includes(x)){loc.push(x);ch=true;}});if(ch){LS.set(OWN.k,JSON.stringify(loc));ownSync('',false);}}catch(e){}return _m.apply(this,arguments);};}
/* top bar: My collection beside My hearts */
try{{const tb=document.querySelector('.tbx [data-mystars]');if(tb&&!document.querySelector('.tbx [data-mycoll]'))tb.insertAdjacentHTML('afterend',`<button type="button" class="tbb tbc" data-mycoll aria-label="My collection">${CIC}${ownCount()?`<b>${ownCount()}</b>`:''}</button>`);}}catch(e){}
{const _s=starsLink;starsLink=function(){return _s()+collLink();};}
/* the match card: a piece you own says so instead of Shop; the shopping list leaves it out */
{const _t=shopText;shopText=function(){const t=_t();try{const own=pieces().filter(id=>OWNP(id));if(!own.length)return t;const nm=id=>T[id]?set().name:R[id]?shortR(id):MN(id);return t+'\n\nAlready in my collection: '+own.map(nm).join(', ');}catch(e){return t;}};}
try{if(window.__imgsReady)renderAll();}catch(e){}
})();
