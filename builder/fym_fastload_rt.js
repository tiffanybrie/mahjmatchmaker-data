/* FYM fast-load runtime (Dec 7 2026, LOAD-TIME-PLAN-dec07.md step 1). Inlined by builder/fym_fastload.py as the FIRST script of the page.
   Photos are no longer shipped inside the page. window.IMG is a lookup: a key whose photo has not arrived yet answers with a soft,
   correctly sized placeholder (an SVG data URI that carries the key), starts that photo's chunk download, and swaps the real photo in
   when the chunk lands. Chunks are small JSON files {key: data URI}. Everything that reads a photo keeps working unchanged:
   <img src>, new Image().src (the card / Table view canvases wait for the real photo), D / MC / TVD strings (they hold the same placeholders).
   The mat rankings (D.sets[i].rank / .cr, ~1.6 MB) live in rk.json: fetched right after first paint, read synchronously only if a shopper
   gets there first (never silently wrong: the one-off wait is a synchronous request). */
(function(){
 var W=window,CFG=__FYMCFG__;
 var PFX='data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20data-fym=%27';
 var idx=CFG.idx,cn=CFG.cn,store=Object.create(null),tc=Object.create(null),loaded=[],inflight={},dem=0,fails=0,log=[],listeners=[],swapT=0,t0=Date.now();
 function keyOf(s){if(typeof s!=='string'||s.length>420||s.lastIndexOf(PFX,0)!==0)return null;var j=s.indexOf('%27',PFX.length);return j<0?null:s.slice(PFX.length,j);}
 function tok(k){var e=idx[k];if(!e)return undefined;var c=tc[k];if(c)return c;var w=e[1]||4,h=e[2]||3;
  c=PFX+k+'%27%20width=%27'+w+'%27%20height=%27'+h+'%27%20viewBox=%270%200%20'+w+'%20'+h+'%27%3E'+(e[3]?'':'%3Crect%20width=%27'+w+'%27%20height=%27'+h+'%27%20fill=%27%23f3e6dc%27/%3E')+'%3C/svg%3E';return tc[k]=c;}
 function getJSON(rel,b,n){b=b||0;n=n||0;var u=CFG.bases[b]+rel;if(!W.fetch)return Promise.reject(new Error('no fetch'));
  return fetch(u,{cache:'force-cache'}).then(function(r){if(!r.ok)throw r.status;return r.json();}).catch(function(e){
   if(b+1<CFG.bases.length)return getJSON(rel,b+1,0);
   if(n<2)return new Promise(function(ok){setTimeout(ok,700*(n+1));}).then(function(){return getJSON(rel,0,n+1);});
   fails++;throw e;});}
 /* chunk queue: at most 6 requests at once; explicit waits (card canvases) first (3), then what the visible screen shows (2, re-checked on every scan so a
    screen the shopper already left is dropped), then idle prefetch (0) */
 var MAXC=6,act=0,pend={},seqn=0,scanId=0;
 function get(ci,pri){pri=pri||0;if(loaded[ci])return Promise.resolve();var r=pend[ci];
  if(r){if(pri>r.pri)r.pri=pri;if(pri===2)r.stamp=scanId;return inflight[ci];}
  r={ci:ci,pri:pri,seq:++seqn,started:false,stamp:scanId};r.p=new Promise(function(res,rej){r.res=res;r.rej=rej;});
  pend[ci]=r;inflight[ci]=r.p;dem++;pump();return r.p;}
 function done(r){delete pend[r.ci];delete inflight[r.ci];dem--;act--;}
 function pump(){for(var c0 in pend){var r0=pend[c0];if(!r0.started&&r0.pri===2&&r0.stamp!==scanId){delete pend[c0];delete inflight[c0];dem--;r0.rej(0);}}
  while(act<MAXC){var best=null;for(var c in pend){var r=pend[c];if(r.started)continue;if(r.pri===2&&r.stamp!==scanId)continue;
   if(!best||r.pri>best.pri||(r.pri===best.pri&&r.seq<best.seq))best=r;}
  if(!best)return;var q=best;q.started=true;act++;
  getJSON(cn[q.ci]).then(function(o){var ks=[];for(var k in o){store[k]=o[k];ks.push(k);}loaded[q.ci]=1;done(q);q.res();changed(ks);pump();},
   function(e){done(q);q.rej(e);pump();});}}
 function schedSwap(ms){if(swapT)return;swapT=setTimeout(function(){swapT=0;swap();},ms);}
 function changed(ks){schedSwap(30);for(var i=0;i<listeners.length;i++){try{listeners[i](ks);}catch(e){}}}
 function vis(el){try{var r=el.getBoundingClientRect(),H=W.innerHeight||800,Wd=W.innerWidth||800;return r.width>0&&r.height>0&&r.bottom>-H*.5&&r.top<H*1.5&&r.right>-Wd*.5&&r.left<Wd*1.5;}catch(e){return true;}}
 function swap(){try{var d=W.document;if(!d||!d.querySelectorAll)return;scanId++;var left=0;
  var im=d.querySelectorAll('img[src^="data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20data-fym="]');
  for(var i=0;i<im.length;i++){var k=keyOf(im[i].getAttribute('src'));if(!k)continue;note(k);if(k in store)im[i].setAttribute('src',store[k]);else{left++;if(vis(im[i]))want(k,2);}}
  var st=d.querySelectorAll('[style*="data-fym="]');
  for(var j=0;j<st.length;j++){var s=st[j].getAttribute('style');var n=s.replace(/data:image\/svg\+xml,%3Csvg%20xmlns=%27http:\/\/www\.w3\.org\/2000\/svg%27%20data-fym=%27([^%]+)%27[^)"']*/g,function(m,kk){note(kk);if(kk in store)return store[kk];left++;if(vis(st[j]))want(kk,2);return m;});if(n!==s)st[j].setAttribute('style',n);}
  pump();if(left)schedSwap(800);
 }catch(e){}}
 function real(s){var k=keyOf(s)||s;if(k in store)return Promise.resolve(store[k]);var e=idx[k];if(!e)return Promise.resolve(s);
  return get(e[0],3).then(function(){return store[k]!==undefined?store[k]:s;},function(){return s;});}
 var seen={};function note(k){if(idx[k]&&!seen[k]){seen[k]=1;if(log.length<4000)log.push(k);}}function want(k,pri){var e=idx[k];if(!e)return;note(k);if(loaded[e[0]])return;get(e[0],pri||2).catch(function(){});}
 var IMG=new Proxy(Object.create(null),{
  get:function(t,k){if(typeof k!=='string')return undefined;
   if(k in store){var v=store[k];if(typeof v==='string'){var kk=keyOf(v);if(kk&&kk in store)return store[kk];}return v;}
   if(idx[k]){want(k);return tok(k);}return undefined;},
  set:function(t,k,v){store[k]=v;return true;},
  has:function(t,k){return k in store||k in idx;},
  deleteProperty:function(t,k){delete store[k];return true;},
  ownKeys:function(){var o=Object.keys(idx);for(var k in store)if(!(k in idx))o.push(k);return o;},
  getOwnPropertyDescriptor:function(t,k){if(!(k in store||k in idx))return undefined;return{value:IMG[k],writable:true,enumerable:true,configurable:true};}});
 W.IMG=IMG;
 try{if(W.MutationObserver&&W.document){var mo=new W.MutationObserver(function(){schedSwap(60);});var go=function(){if(W.document.documentElement){mo.observe(W.document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['src','style','class','hidden']});W.addEventListener('scroll',function(){schedSwap(120);},{capture:true,passive:true});}};if(W.document.documentElement)go();else W.document.addEventListener('DOMContentLoaded',go);}}catch(e){}
 /* new Image().src = placeholder: wait for the real photo (the card + Table view canvases must never draw a placeholder). A photo already in the page keeps the placeholder until the swap. */
 try{if(typeof HTMLImageElement!=='undefined'){var d0=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');
  if(d0&&d0.set&&!HTMLImageElement.prototype.__fym){Object.defineProperty(HTMLImageElement.prototype,'src',{configurable:true,enumerable:d0.enumerable,get:d0.get,
   set:function(v){var k=keyOf(v);if(k){if(k in store){return d0.set.call(this,store[k]);}
    if(!this.isConnected){var el=this;real(v).then(function(r){d0.set.call(el,r);});return;}}
    return d0.set.call(this,v);}});HTMLImageElement.prototype.__fym=1;}}}catch(e){}
 /* rankings */
 var RK=null,rkP=null;
 function rkLoad(){if(rkP)return rkP;return rkP=getJSON(CFG.rk).then(function(o){RK=o;return o;},function(e){rkP=null;throw e;});}
 function rkSync(){if(RK)return RK;if(W.__FYMRK){RK=W.__FYMRK;return RK;}
  if(typeof XMLHttpRequest==='undefined')throw new Error('FYM rankings not loaded');
  for(var b=0;b<CFG.bases.length;b++){try{var x=new XMLHttpRequest();x.open('GET',CFG.bases[b]+CFG.rk,false);x.send();if(x.status===200){RK=JSON.parse(x.responseText);sync++;return RK;}}catch(e){}}
  throw new Error('FYM rankings could not be loaded');}
 var sync=0;
 function sets(D){D.sets.forEach(function(s,i){['rank','cr'].forEach(function(f){Object.defineProperty(s,f,{configurable:true,enumerable:true,get:function(){return rkSync()[f][i];},
   set:function(v){Object.defineProperty(s,f,{value:v,writable:true,configurable:true,enumerable:true});}});});});}
 /* idle prefetch: rankings first, then the remaining chunks in priority order, one at a time; never on save-data / slow connections or a hidden tab */
 var ip=0,idleOn=false;
 function slow(){var c=W.navigator&&navigator.connection;return !!(c&&(c.saveData||/(^|-)(2g|3g)$/.test(c.effectiveType||'')));}
 function sched(f){if(W.requestIdleCallback)W.requestIdleCallback(f,{timeout:1500});else setTimeout(f,250);}
 function step(){if(W.document&&document.hidden){setTimeout(step,2500);return;}if(dem>0){setTimeout(step,300);return;}
  if(!RK&&!rkP){rkLoad().then(function(){sched(step);},function(){sched(step);});return;}
  while(ip<CFG.order.length&&(loaded[CFG.order[ip]]||inflight[CFG.order[ip]]))ip++;if(ip>=CFG.order.length)return;
  get(CFG.order[ip],0).then(function(){sched(step);},function(){setTimeout(step,3000);});}
 function startIdle(){if(idleOn)return;idleOn=true;if(CFG.noidle||W.__FYMNOIDLE||!W.fetch)return;
  /* the rankings are small enough to fetch even on a slow line; photo prefetch is not */
  if(slow()){rkLoad().catch(function(){});return;}
  setTimeout(function(){sched(step);},CFG.idleAfter||1200);}
 W.FYMLAZY={tok:tok,keyOf:keyOf,real:real,get:get,store:store,idx:idx,sets:sets,rkLoad:rkLoad,startIdle:startIdle,onLoad:function(f){listeners.push(f);},swap:swap,
  stats:function(){var n=0;for(var i=0;i<cn.length;i++)if(loaded[i])n++;return{chunks:cn.length,loaded:n,inflight:Object.keys(inflight).length,rank:!!RK,syncRank:sync,fails:fails,asked:log.length,ms:Date.now()-t0};},
  log:log,cfg:CFG,order:CFG.order};
 /* first-screen photos start downloading now, in parallel with the page's own code */
 if(W.fetch){Promise.all((CFG.first||[]).map(function(ci){return get(ci,3).catch(function(){});})).then(function(){rkLoad().catch(function(){});});}
 if(W.document&&document.readyState!=='loading')startIdle();else if(W.addEventListener)W.addEventListener('load',startIdle);
 W.__imgsReady=true;
})();
