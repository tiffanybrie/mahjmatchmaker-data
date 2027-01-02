/* TOUR, LOCKED (Tiffany Jan 1 2027 10:26pm: "it lets you click other things while the navy box is still up ... start to fight each other";
   it jumps around and does a poor job showing Table view, Up close and Aerial). One thing at a time: the page dims, the one thing to tap stays
   lit, and nothing else works until it is done. Info steps only point; the tour changes the view itself. Same path from tiles or from a mat. */
(()=>{if(typeof TOUR==='undefined'||typeof TSTEPS==='undefined')return;
const $q=s=>document.querySelector(s),vis=e=>{if(!e||!e.getClientRects().length)return false;const r=e.getBoundingClientRect();return r.height>4&&r.width>4&&getComputedStyle(e).visibility!=='hidden';},first=s=>[...document.querySelectorAll(s)].find(vis)||null;
const sec=()=>{const b=first('#s-mats .scard[id^="top-"]')||first('.sec .scard[id^="top-"]')||first('.r2bar');return b&&b.closest('.sec');},inSec=s=>{const c=sec();return c?[...c.querySelectorAll(s)].find(vis)||null:null;};
const top=()=>inSec('.scard[id^="top-"]'),photo=()=>{const t=top();return t?(t.querySelector('.ph')||t):null;},auto=f=>{TOUR.auto=1;try{f();}finally{TOUR.auto=0;}};
const mode=m=>()=>{if(S.mode===m)return;const b=first('[data-mode="'+m+'"]');if(b)auto(()=>b.click());};
const panel=()=>{const p=$q('#tvpanel');return p&&vis(p)?p:null;},closeP=()=>{const x=first('#tvpanel [data-tvclose],[data-tvclose]');if(x)auto(()=>x.click());};
const rackKey=()=>{const i=inSec('.r2b[data-r2open=racks] img');return (i?i.src.slice(-60):'')+'|'+JSON.stringify(S.rpick||[])+'|'+JSON.stringify(S.rlock||'');};
TSTEPS.length=0;TSTEPS.push(
 {k:'door',t:'Where do you want to start?',p:'Tap Start with tiles if you have tiles, or Start with a mat if you have a mat.',b:()=>$q('#s-tiles .door'),a:'#s-tiles .door [data-door]',done:()=>!!TOUR.f.door},
 {k:'brand',t:'Pick a brand',p:'Tap any brand. Next time you can also shop by color or search by name.',b:()=>$q('#tgrid'),a:'#tgrid .blg,#tgrid [data-blogo]',skip:()=>S.door==='mat'||!first('#tgrid .blg,#tgrid [data-blogo]'),done:()=>S.set!=null||!!TOUR.f.brand},
 {k:'grid',t:'Pick your tiles',p:'Tap any tile set.',b:()=>$q('#tgrid'),a:'#tgrid [data-tile],#tgrid .blg,#tgrid [data-blogo]',no:t=>!!t.closest('[data-own],[data-star]'),skip:()=>S.door==='mat',done:()=>S.set!=null},
 {k:'mgrid',t:'Pick your mat',p:'Tap any mat. Next time you can also shop by color or search by name.',b:()=>$q('#mdgrid'),a:'#mdgrid button',skip:()=>S.door!=='mat',done:()=>!!S.dmat},
 {k:'swipe',t:'Now swipe',p:()=>'Swipe right \u2665 if you love '+(S.door==='mat'?'the tiles':'the mat')+', left \u2715 if it\u2019s not the one. Heart one to go on.',b:top,a:()=>{const s=sec();return s?[...s.querySelectorAll('.scard[id^="top-"],.acts button,.sbx,.sbx *')]:[];},no:t=>{const c=t.closest('button,a,[role=button],[data-lbx]');return !!c&&!c.matches('.r2yn,[data-no],[data-yes],[data-tno],[data-tyes]');},hand2:1,done:()=>(S.door==='mat'?S.tliked.length>0:S.liked.length>0)},
 {k:'vtable',t:'Table view',p:'Your tiles, mat and racks on a table, seen from above.',on:mode('table'),b:photo,next:'Next'},
 {k:'vclose',t:'Up close',p:'Your tiles and the mat, big, one above the other, so you can compare the colors.',on:mode('close'),b:()=>{const t=top();return t&&(t.closest('.cmp')||t.closest('.deck')||t);},next:'Next'},
 {k:'vaerial',t:'Aerial',p:'Just the mat from above, with your tiles in the circle.',on:mode('aerial'),b:photo,next:'Next'},
 {k:'racks',t:'Change the racks',p:'Tap Racks.',on:mode('table'),b:()=>inSec('.r2b[data-r2open=racks]'),a:'.r2b[data-r2open=racks]',done:()=>!!panel()},
 {k:'rack',t:'Pick a rack',p:'Tap any rack to put it on the table.',on:()=>{TOUR.rk=rackKey();},b:()=>first('#tvpanel .tvlist,#tvgrid')||panel(),a:'#tvpanel button.tvit',skip:()=>!panel(),done:()=>!!TOUR.f.rack},
 {k:'make',t:'Make your match card',p:'Tap Make my match card.',on:()=>{if(panel())closeP();},b:()=>inSec('[data-r2make]'),a:'[data-r2make]',done:()=>!!S.made},
 {k:'share',t:'Your match card',p:'Made it! Save it or share it with this button.',low:1,u:()=>$('prev'),wait:()=>{const p=$('prev'),i=p&&p.querySelector('img');return !p||!!(i&&i.complete&&i.naturalHeight&&p.offsetHeight>40)||/Couldn/.test(p.textContent);},b:()=>first('[data-share]'),next:'Next'},
 {k:'list',low:1,u:()=>{const a=[...document.querySelectorAll('a,button')].find(x=>/^Shop \u203a/.test(x.innerText.trim())&&vis(x));return a&&a.parentElement;},t:'Shop your match',p:'Each Shop button opens that store. This one texts or emails you the whole list.',b:()=>first('[data-shoplist]'),next:'Next'},
 {k:'mine',t:'Your hearts',p:'Everything you heart and every card you make is saved up here.',b:()=>first('.tbx [data-mystars]'),next:'Done \u2665'});
tourTarget=s=>{const b=typeof s.b==='function'?s.b():first(s.b);return b||undefined;};
const allowed=s=>{if(!s||s.next||!s.a)return[];return typeof s.a==='function'?s.a():[...document.querySelectorAll(s.a)];};
const ok=t=>{if(!TOUR.on||TOUR.auto||!t||!t.closest)return true;if(t.closest('#coach'))return true;const s=TSTEPS[TOUR.step];if(s&&s.no&&s.no(t))return false;return allowed(s).some(x=>x===t||x.contains(t));};
const nudge=()=>{const c=$('coach');if(!c)return;c.classList.remove('tnud');void c.offsetWidth;c.classList.add('tnud');};
window.__tourGate=(ev,e)=>{if(!TOUR.on)return;
 if(ev==='keydown'){if(e.key==='Escape'){tourEnd(true);return;}if(!/^(Enter| |Spacebar|ArrowLeft|ArrowRight)$/.test(e.key))return;if(ok(document.activeElement)&&document.activeElement!==document.body)return;}
 else if(ok(e.target)&&!(ev==='click'&&(TSTEPS[TOUR.step]||{}).hand2&&!TOUR.auto&&!e.target.closest('#coach,.r2yn,[data-no],[data-yes],[data-tno],[data-tyes]')))return; /* on the swipe step a tap on the photo does nothing: it opened the racks panel */
 e.stopImmediatePropagation();if(!/^(touch|pointer)/.test(ev)&&e.cancelable)e.preventDefault();if(ev==='click')nudge();};
addEventListener('click',e=>{if(!TOUR.on||TOUR.auto||!e.target.closest)return;if(e.target.closest('#tgrid .blg,#tgrid [data-blogo]'))TOUR.f.brand=1;if(e.target.closest('#tvpanel button.tvit'))TOUR.f.rack=1;},true);
coachPlace=()=>{};tourHold=()=>{};
let tick=0,key='',still=0,born=0,moved=0;
const spot=()=>{let d=$('tspot');if(!d){d=document.createElement('div');d.id='tspot';d.setAttribute('aria-hidden','true');document.body.appendChild(d);}return d;};
function bring(b,c){if(!b||b.closest('.tbx'))return;
 const pn=b.closest('#tvpanel');if(pn){let q=b.parentElement;while(q&&q!==document.body&&!(q.scrollHeight>q.clientHeight+4&&/(auto|scroll)/.test(getComputedStyle(q).overflowY)))q=q.parentElement;if(q&&q!==document.body){const d=b.getBoundingClientRect().top-Math.max(q.getBoundingClientRect().top,0)-54;if(Math.abs(d)>6)q.scrollTop+=d;}return;}
 const r=b.getBoundingClientRect(),h=c.offsetHeight,vh=innerHeight,T=62,G=14;let want;
 if(r.height+h+G*2+T<=vh)want=Math.max(T+h+G,Math.min(r.top,vh-r.height-G));else want=T+h+G;if(TSTEPS[TOUR.step].low)want=vh-r.height-h-G*2-8;if(Math.abs(r.top-want)>6)scrollBy({top:r.top-want,left:0,behavior:'instant'});}
function place(){if(!TOUR.on)return;const s=TSTEPS[TOUR.step],c=$('coach');if(!s||!c)return;if(s.done&&s.done()){tourSync();return;}if(s.wait&&!s.wait()){c.style.opacity='0';return;}
 const b=tourTarget(s),d=spot(),vw=document.documentElement.clientWidth,vh=innerHeight,w=Math.min(420,vw-24);c.style.cssText='left:0;right:auto;margin:0;bottom:auto;width:'+w+'px;opacity:'+(c.style.opacity||'0')+';top:'+(c.style.top||'64px')+';left:'+(c.style.left||'12px');
 if(!b){if(Date.now()-born>1600){tourNext();return;}d.style.opacity='0';return;}
 const age=Date.now()-born;if(age<1300&&!moved)bring(b,c);
 const r0=b.getBoundingClientRect(),ue=s.u&&s.u(),ur=ue&&vis(ue)?ue.getBoundingClientRect():r0,r={left:Math.min(r0.left,ur.left),top:Math.min(r0.top,ur.top),right:Math.max(r0.right,ur.right),bottom:Math.max(r0.bottom,ur.bottom)};r.width=r.right-r.left;r.height=r.bottom-r.top;const k=[r.left,r.top,r.width,r.height].map(Math.round).join();still=k===key?still+1:0;key=k;
 const pn=b.closest('#tvpanel'),pt=pn?pn.getBoundingClientRect().top:0,P=6,x=Math.max(4,r.left-P),y=Math.max(4,pt+4,r.top-P),x2=Math.min(vw-4,r.right+P),y2=Math.min(vh-4,r.bottom+P),h=c.offsetHeight;
 d.style.cssText='left:'+x+'px;top:'+y+'px;width:'+Math.max(0,x2-x)+'px;height:'+Math.max(0,y2-y)+'px;opacity:1';
 const app=$('app'),ar=app?app.getBoundingClientRect().right:vw;let L=Math.round(Math.max(12,Math.min(vw-w-12,(x+x2)/2-w/2))),tp;
 if(vw-ar>=w+28){L=Math.round(ar+16);tp=Math.max(12,Math.min(y,vh-h-12));}
 else if(y2+12+h<=vh-8)tp=y2+12;else if(y-12-h>=8)tp=y-12-h;else tp=b.closest('#tvpanel')?8:vh-h-10;
 c.style.left=L+'px';c.style.top=Math.round(tp)+'px';if(still>=2)c.style.opacity='1';}
addEventListener('wheel',()=>{moved=1;},{passive:true});addEventListener('touchmove',()=>{if(TOUR.on)moved=1;},{passive:true});
tourPaint=()=>{let c=$('coach');if(!TOUR.on){if(c)c.remove();return;}const s=TSTEPS[TOUR.step],fresh=TOUR.shown!==TOUR.step;if(!fresh&&c&&c.dataset.step===s.k)return;
 TOUR.shown=TOUR.step;TOUR.log.push(s.k);born=Date.now();moved=0;key='';still=0;document.querySelectorAll('.swh').forEach(e=>e.remove());if(s.on)s.on();
 if(!c){c=document.createElement('div');c.id='coach';c.className='coach';c.setAttribute('role','dialog');c.setAttribute('aria-live','polite');document.body.appendChild(c);}
 const all=TSTEPS.filter(x=>!(S.door==='mat'?/^(brand|grid)$/:/^mgrid$/).test(x.k)),n=all.indexOf(s)+1;c.style.opacity='0';c.dataset.step=s.k;
 c.innerHTML='<b>'+s.t+'</b>'+(typeof s.p==='function'?s.p():s.p)+'<div class="cr"><span>'+(s.k==='door'?'Step 1':n+' of '+all.length)+'</span><span><button type="button" class="sk" data-tour-skip>Skip tour</button> '+(s.next?'<button type="button" data-tour-next>'+s.next+'</button>':'')+'</span></div>';
 if(s.hand2)setTimeout(()=>{const t=top();if(!TOUR.on||TSTEPS[TOUR.step]!==s||!t||!t.parentElement)return;const w=document.createElement('div');w.className='swh';w.setAttribute('aria-hidden','true');w.innerHTML='<span class="swx">\u2715</span><i></i><span class="swy">\u2665</span>';t.parentElement.appendChild(w);},500);
 document.documentElement.classList.add('tourlock');clearInterval(tick);tick=setInterval(place,50);};
const _end=tourEnd;tourEnd=function(sk){clearInterval(tick);document.documentElement.classList.remove('tourlock');const d=$('tspot');if(d)d.remove();TOUR.auto=1;try{if(panel())closeP();if(S.mode!=='table'&&!S.made){const b=first('[data-mode="table"]');if(b)b.click();}}catch(e){}TOUR.auto=0;_end.call(this,sk);};
if(window.R2OPEN){const _ro=window.R2OPEN;window.R2OPEN=function(){if(TOUR.on&&!TOUR.auto&&!/^rack/.test((TSTEPS[TOUR.step]||{}).k))return;return _ro.apply(this,arguments);};} /* a tap on the photo opens the tile, mat or rack list on pointerup */
const _st=tourStart;tourStart=function(){TOUR.shown=-1;_st.apply(this,arguments);};
const st=document.createElement('style');st.textContent='#tspot{position:fixed;z-index:9998;pointer-events:none;border-radius:18px;box-shadow:0 0 0 3px #fff,0 0 0 300vmax rgba(18,24,52,.58);transition:opacity .15s}#coach{z-index:9999}#coach:not([data-step=offer]){transition:opacity .18s}#coach.tnud{animation:tnud .34s}@keyframes tnud{25%{transform:translateX(-7px)}60%{transform:translateX(6px)}}html.tourlock .swh.cue{display:none!important}#coach .sk{background:transparent;color:#fff;text-decoration:underline}';document.head.appendChild(st);
})();
