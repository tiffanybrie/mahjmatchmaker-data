/*UX1 Dec 20 (Main 10:45pm UX list item 1, docs/fym/AUDIT-AND-LAUNCH-PITCH-2026-12-19.md): name the racks drawn on the table, brand + name, with Change*/
(function(){
const RF=r=>{try{const o=R[r];if(!o)return '';const b=BDN(o.bn||'');let l='';try{l=rackLabel(r);}catch(e){l=shortR(r);}return l.toLowerCase().indexOf(b.toLowerCase())===0?l:(b?b+' ':'')+l;}catch(e){return (R[r]&&R[r].n)||'';}};
window.RACKFULL=RF;
let last='';
function put(){try{
 if(S.mode!=='table'||!document.body.classList.contains('tvmode')){document.querySelectorAll('.rksh').forEach(x=>x.remove());last='';return;}
 document.querySelectorAll('[id^="s-"] .scard[id="top-m"]').forEach(c=>{const tx=c.querySelector('.meta .tx');if(!tx)return;let rk=null;try{const x=window.R2CTX&&R2CTX(c);rk=x&&x.rack;}catch(e){}
  /*QA 1.25.34 HOLD: name only the rack this card draws (the table draws one rack; picks show only on the chosen mat)*/const L=rk&&R[rk]?[rk]:[];
  const want=L.length?`Racks shown: <span class="rkn">${L.map(r=>esc(RF(r))).join(' + ')}</span> <button type="button" class="rkchg" data-r2open="racks">Change</button>`:'';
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
