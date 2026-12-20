/*UX1 Dec 20 (Main 10:45pm UX list item 1, docs/fym/AUDIT-AND-LAUNCH-PITCH-2026-12-19.md): name the racks drawn on the table, brand + name, with Change*/
(function(){
const RF=r=>{try{const o=R[r];if(!o)return '';const b=BDN(o.bn||'');let l='';try{l=rackLabel(r);}catch(e){l=shortR(r);}return l.toLowerCase().indexOf(b.toLowerCase())===0?l:(b?b+' ':'')+l;}catch(e){return (R[r]&&R[r].n)||'';}};
window.RACKFULL=RF;
let last='';
function myRacks(){try{if(!window.OWN)return [];return OWN.get().filter(x=>x.indexOf('r:')===0).map(x=>x.slice(2)).filter(id=>R[id]&&!R[id].hid);}catch(e){return [];}}
window.UXMYRACKS=myRacks;
function sheet(){const L=myRacks();let el=document.getElementById('rkmine');if(el)el.remove();if(!L.length)return;el=document.createElement('div');el.id='rkmine';el.setAttribute('role','dialog');el.setAttribute('aria-label','Your racks');
 el.innerHTML=`<div class="rkmb"><div class="rkmh"><b>Your racks</b><span>Tap one to lock it on every mat</span><button type="button" data-rkclose="1" aria-label="Close">\u2715</button></div><div class="rkml">${L.map(id=>{let src='';try{src=rackSrc(id);}catch(e){}/*TVD is a page-level const, not window.TVD (QA HOLD 2)*/let ok=true;try{ok=typeof TVD==='undefined'||!TVD.rk||!!TVD.rk[id];}catch(e){}return ok?`<button type="button" class="rkmi" data-rkpick="${esc(id)}">${src?`<img src="${src}" alt="" draggable="false">`:''}<span>${esc(RF(id))}</span></button>`:`<div class="rkmi off" aria-disabled="true">${src?`<img src="${src}" alt="" draggable="false">`:''}<span>${esc(RF(id))}</span><em>No table photo yet</em></div>`;}).join('')}</div></div>`;
 document.body.appendChild(el);}
/*the swipe card's own drag/tap handlers eat the click (as for Change, data-r2open): act on pointerdown, swallow the click*/
const SEL='[data-rkunlock],[data-rkmine],[data-rkpick],[data-rkclose],#rkmine';
function act(t,e){
 if(t.id==='rkmine'){if(e.target!==t)return;t.remove();return;}
 if(t.dataset.rkclose){const m=t.closest('#rkmine');if(m)m.remove();return;}
 if(t.dataset.rkunlock){try{R2UNLOCK();}catch(x){}put();return;}
 if(t.dataset.rkmine){sheet();return;}
 if(t.dataset.rkpick){const ok=window.R2LOCK&&R2LOCK(t.dataset.rkpick);if(ok){const m=document.getElementById('rkmine');if(m)m.remove();}put();}
}
window.addEventListener('pointerdown',e=>{const t=e.target&&e.target.closest&&e.target.closest(SEL);if(!t)return;if(t.id==='rkmine'&&e.target!==t)return;e.preventDefault();e.stopPropagation();setTimeout(()=>act(t,e),30);},true);
window.addEventListener('click',e=>{const t=e.target&&e.target.closest&&e.target.closest(SEL);if(!t)return;if(t.id==='rkmine'&&e.target!==t)return;e.preventDefault();e.stopPropagation();if(e.detail===0)act(t,e);},true);
function put(){try{
 try{if(S.rlock&&S.set!=null&&D.sets[S.set]&&D.sets[S.set].slug!==S.rlock.t)S.rlock=null;}catch(e){}
 if(S.mode!=='table'||!document.body.classList.contains('tvmode')){document.querySelectorAll('.rksh').forEach(x=>x.remove());last='';return;}
 document.querySelectorAll('[id^="s-"] .scard[id="top-m"]').forEach(c=>{const tx=c.querySelector('.meta .tx');if(!tx)return;let rk=null;try{const x=window.R2CTX&&R2CTX(c);rk=x&&x.rack;}catch(e){}
  /*QA 1.25.34 HOLD: name only the rack this card draws (the table draws one rack; picks show only on the chosen mat)*/const L=rk&&R[rk]?[rk]:[];
  /*RLOCK Dec 20 (Tiffany 11:07am + 11:15am via Main): a rack picked with Change stays locked on every next mat until Unlock; Use my racks lists every rack in My collection*/
  let LI=null;try{LI=window.R2LOCKINFO&&R2LOCKINFO();}catch(e){}
  const mine=myRacks();
  const want=!L.length?'':(LI&&LI.k===rk)?`<span class="rklk">\u{1F512} Rack locked:</span> <span class="rkn">${esc(RF(rk))}</span> <button type="button" class="rkchg" data-rkunlock="1">Unlock</button> <button type="button" class="rkchg" data-r2open="racks">Change</button>${mine.length?' <button type="button" class="rkchg" data-rkmine="1">Use my racks</button>':''}${LI.short?'<span class="rkshort">Too short for this tile set</span>':''}`
   :`Racks shown: <span class="rkn">${L.map(r=>esc(RF(r))).join(' + ')}</span> <button type="button" class="rkchg" data-r2open="racks">Change</button>${mine.length?' <button type="button" class="rkchg" data-rkmine="1">Use my racks</button>':''}`;
  let el=tx.querySelector('.rksh');
  if(!want){if(el)el.remove();return;}
  if(!el){el=document.createElement('small');el.className='rksh';tx.appendChild(el);}
  if(el.dataset.v!==want){el.dataset.v=want;el.innerHTML=want;}
 });
}catch(e){}}
window.UX1PUT=put;
setInterval(put,600);
try{if(typeof renderAll==='function'){const _r=renderAll;renderAll=function(){const x=_r.apply(this,arguments);put();return x;};}}catch(e){}
})();
