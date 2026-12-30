import re,sys
s=open('live.html',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n, (a[:60], s.count(a))
    s=s.replace(a,b)
# 1. nav
i=s.index('<nav role="tablist" aria-label="Sections">'); j=s.index('</nav>',i)+6
ct=lambda i_: '<span class="ct" id="%s" hidden>0</span>'%i_
nav='''<nav role="tablist" aria-label="Sections">
    <button role="tab" id="t-home" aria-selected="true" data-p="home">Home</button>
    <button role="tab" id="t-money" aria-selected="false" data-p="money">Money</button>
    <button role="tab" id="t-now" aria-selected="false" data-p="now">Now'''+ct('needct')+'''</button>
    <button role="tab" id="t-social" aria-selected="false" data-p="social">Social'''+ct('socct')+'''</button>
    <button role="tab" id="t-albums" aria-selected="false" data-p="albums">Albums'''+ct('albct')+'''</button>
    <button type="button" id="moreBtn" aria-expanded="false">More ▾</button>
    <button role="tab" class="xtra" id="t-promises" aria-selected="false" data-p="promises">Promises</button>
    <button role="tab" class="xtra" id="t-google" aria-selected="false" data-p="google">Google</button>
    <button role="tab" class="xtra" id="t-watch" aria-selected="false" data-p="watch">Brand Watch'''+ct('watchct')+'''</button>
    <button role="tab" class="xtra" id="t-aff" aria-selected="false" data-p="aff">Affiliates'''+ct('affct')+'''</button>
    <button role="tab" class="xtra" id="t-builder" aria-selected="false" data-p="builder">Find Your Mat-ch</button>
    <button role="tab" class="xtra" id="t-shopmy" aria-selected="false" data-p="shopmy">ShopMy'''+ct('smct')+'''</button>
    <button role="tab" class="xtra" id="t-seo" aria-selected="false" data-p="seo">SEO</button>
    <button role="tab" class="xtra" id="t-brand" aria-selected="false" data-p="brand">Brand</button>
    <button role="tab" class="xtra" id="t-launch" aria-selected="false" data-p="launch">Launch</button>
    <button role="tab" class="xtra" id="t-pfb" aria-selected="false" data-p="pfb">Partner brand feedback'''+ct('pfbct')+'''</button>
    <button role="tab" class="xtra" id="t-notes" aria-selected="false" data-p="notes">My notes</button>
    <button role="tab" class="xtra" id="t-done" aria-selected="false" data-p="done">Done · 24h</button>
    <button role="tab" class="xtra" id="t-later" aria-selected="false" data-p="later">Parking lot</button>
  </nav>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bitter:wght@700;800&display=swap">
<style>
/* Dec 30 2026 (Tiffany 4:46pm: "I love the dashboard. Make it happen. Approved."): Home view + six-slot bar along the bottom on every screen size. */
nav[role=tablist]{position:fixed;left:0;right:0;bottom:0;z-index:40;margin:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0;overflow:visible;background:var(--panel);border-top:1px solid var(--line);padding:4px 4px calc(8px + env(safe-area-inset-bottom,0px));box-shadow:0 -4px 14px rgba(0,0,0,.08);max-height:60vh;overflow-y:auto}
nav[role=tablist] button{border:0;border-radius:12px;background:transparent;font:700 13.5px var(--body);color:var(--ink);padding:0 2px;min-height:52px;white-space:nowrap;touch-action:manipulation;-webkit-tap-highlight-color:transparent;position:relative}
nav[role=tablist] button[aria-selected="true"]{background:transparent;color:#c22560;border:0}
:root[data-theme="dark"] nav[role=tablist] button[aria-selected="true"]{color:var(--rose)}
nav[role=tablist] .ct{position:absolute;top:4px;right:6%;margin:0;min-width:17px;padding:0 5px;font-size:11px;line-height:17px}
nav[role=tablist] .xtra{display:none}
nav[role=tablist].open .xtra{display:block;grid-column:span 2;min-height:46px;margin:3px;border:1px solid var(--line);font-weight:600;white-space:normal}
nav[role=tablist].open .xtra[aria-selected="true"]{border-color:#c22560}
nav[role=tablist].open .xtra .ct{position:static;display:inline-block;margin-left:6px}
nav[role=tablist].open #moreBtn,nav[role=tablist] #moreBtn.on{color:#c22560}
.wrap{padding-bottom:calc(120px + env(safe-area-inset-bottom,0px))}
#dictBtn{bottom:calc(var(--navh,72px) + 12px)}#dictCap{bottom:calc(var(--navh,72px) + 66px)}
@media (max-width:640px){.wrap{padding-top:96px}}
body.onhome header h1{display:none}body.onhome header{margin-bottom:8px}
.hm{display:grid;gap:12px;color:#0b2547}
.hm h2,.hm h3,.hm .big{font-family:Bitter,var(--display);font-weight:800}
.hm-money{background:#054689;color:#fff;border-radius:22px;padding:18px 20px 20px;display:grid;gap:14px;border:0;text-align:left;width:100%;font:inherit;cursor:pointer}
.hm-money .top{display:flex;justify-content:space-between;align-items:flex-end;gap:10px}
.hm-money .lbl{margin:0;font-size:15px;font-weight:600}
.hm-money .big{margin:0;font-size:clamp(38px,12vw,52px);line-height:1.1}
.hm-money .side{margin:0 0 8px;font-size:15px;font-weight:600;text-align:right}
.hm-bars{display:grid;gap:7px;font-size:14px;font-weight:700}
.hm-bars .r{display:flex;align-items:center;gap:10px}.hm-bars .m{width:34px;flex:none}
.hm-bars .b{height:26px;border-radius:7px;color:#0b2547;display:flex;align-items:center;justify-content:flex-end;padding:0 8px;box-sizing:border-box;min-width:86px;white-space:nowrap}
.hm-pill{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:58px;box-sizing:border-box;background:#fde3ec;color:#0b2547;border-radius:16px;padding:8px 18px;border:0;width:100%;font:inherit;cursor:pointer;text-align:left}
.hm-pill b{font-family:Bitter,var(--display);font-weight:800;font-size:20px}.hm-pill span{font-size:15px;font-weight:700;text-align:right}
.hm h2{margin:4px 0 0;font-size:22px;line-height:1.2;color:var(--ink)}
.hm-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.hm-tile{border:0;padding:0;border-radius:18px;overflow:hidden;display:flex;flex-direction:column;text-align:left;font:inherit;color:#0b2547;cursor:pointer}
.hm-tile img{width:100%;height:92px;object-fit:cover;display:block}
.hm-tile .t{padding:9px 12px 12px;display:flex;flex-direction:column;gap:2px}
.hm-tile b{font-family:Bitter,var(--display);font-weight:800;font-size:19px;letter-spacing:-.2px}
.hm-tile .l{font-size:14px;font-weight:500;line-height:1.3}
.hm-stamp{font-size:12.5px;color:var(--muted);margin:0}
#p-now>#oneCard{order:-3}#p-now>#gAlert{order:-2}#p-now>#vipCard{order:-4}
.one{background:#fde3ec;color:#0b2547;border-radius:24px;padding:22px 20px 18px;display:grid;gap:14px;margin-bottom:14px}
.one .otag{margin:0;font-size:15px;font-weight:700;color:#a81d50}
.one h2{margin:0;font-family:Bitter,var(--display);font-weight:800;font-size:25px;line-height:1.2;color:#0b2547}
.one .why{margin:0;font-size:16px;line-height:1.45;font-weight:500;overflow-wrap:anywhere}
.one .bt{display:grid;gap:10px}
.one button{min-height:56px;border-radius:16px;font:700 18px var(--body);cursor:pointer}
.one .y{border:0;background:#054689;color:#fff}.one .c{border:2px solid #054689;background:#fff;color:#054689}.one .n{min-height:46px;border:0;background:transparent;color:#0b2547;font-weight:600;font-size:16px}
.pr{display:grid;gap:10px}
.pr h2{margin:0 0 4px;font-family:Bitter,var(--display);font-weight:800;font-size:28px;line-height:1.15}
.pr .row{display:flex;align-items:center;gap:14px;border-radius:18px;padding:10px;color:#0b2547;min-height:108px;box-sizing:border-box}
.pr .row.hard{background:#054689!important;color:#fff}
.pr .row img,.pr .row .dt{width:88px;height:88px;border-radius:12px;object-fit:cover;flex:none}
.pr .row .dt{background:#fff;color:#054689;display:grid;place-content:center;text-align:center;font-family:Bitter,var(--display);font-weight:800;font-size:34px;line-height:1}
.pr .row .dt span{font-size:16px}
.pr .row .x{display:flex;flex-direction:column;gap:2px}.pr .row .w{font-size:15px;font-weight:700}
.pr .row .n{font-family:Bitter,var(--display);font-weight:800;font-size:20px;line-height:1.2}.pr .row .s{font-size:14.5px;line-height:1.3}
.pr .row.past{opacity:.55}
</style>

  <section role="tabpanel" id="p-home"><div class="hm" id="hmBody"><p class="muted">Loading…</p></div></section>
  <section role="tabpanel" id="p-promises" hidden><div class="pr" id="prBody"><p class="muted">Loading…</p></div></section>
'''
s=s[:i]+nav+s[j:]
# 2. Now panel hidden by default + one-at-a-time card
rep('<section role="tabpanel" id="p-now"><div id="gAlert"','<section role="tabpanel" id="p-now" hidden><div id="oneCard"></div><div id="gAlert"')
# 3. JS
js=r'''
  /* ===== Dec 30 2026: Home, one-at-a-time, Promises (approved mockup). Every number is read live from the same data the tabs use; hand-written lines come from hq/home and carry a date. ===== */
  const hmGo=p=>{ const b=document.getElementById('t-'+p); if(b) b.click(); try{ window.scrollTo(0,0); }catch(e){} };
  const hmOpen=()=>{ let sk=[]; try{ sk=JSON.parse(sessionStorage.getItem('hqSkip')||'[]'); }catch(e){} const ord={red:0,yellow:1,green:2}; const L=(state.needs||[]).filter(x=>x.status!=='done'&&x.status!=='parked'&&x.status!=='archived'&&x.id!=='inbox'&&!(x.answer&&(x.answer.text||x.answer.images))); L.sort((a,b)=>((b.yes?1:0)-(a.yes?1:0))||((b.quick?1:0)-(a.quick?1:0))||(ord[a.light]??3)-(ord[b.light]??3)||(a.order||99)-(b.order||99)); return {all:L, left:L.filter(x=>!sk.includes(x.id))}; };
  const hmMonth=ym=>{ let t=0,n=0; (state.money||[]).forEach(d=>{ if(d&&d.date&&d.date.slice(0,7)===ym){ const v=Number(d.total); if(isFinite(v)){ t+=v; n++; } } }); return {t,n}; };
  const hmUSD=v=>'$'+Math.round(v).toLocaleString('en-US');
  function hmFresh(at,days){ if(!at) return false; const d=new Date(at); return !isNaN(d)&&(Date.now()-d)<(days||7)*864e5; }
  function renderHome(){ const box=document.getElementById('hmBody'); if(!box) return; box.textContent='';
    const t=etDate(); let today=null; try{ today=split().today; }catch(e){}
    const m=el('button','hm-money'); m.type='button'; m.addEventListener('click',()=>hmGo('money'));
    const top=el('div','top'); const lf=el('div'); lf.append(el('p','lbl','Today so far'), el('p','big',today?(money(today.total)+((()=>{ try{ return mUnknown(today)?' + ?':''; }catch(e){ return ''; } })())):'—')); 
    let side=''; if(today){ const tm=today.lastCheck?new Date(today.lastCheck).toLocaleTimeString('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'}).toLowerCase().replace(' ',''):''; side=(today.sales!=null?today.sales+(Number(today.sales)===1?' order':' orders'):'')+(tm?'\nat '+tm:''); } else side='Not checked\nyet today';
    const sd=el('p','side',side); sd.style.whiteSpace='pre-line'; top.append(lf,sd); m.append(top);
    const cm=t.slice(0,7); const [yy,mo]=cm.split('-').map(Number); const pd=new Date(yy,mo-2,1); const pm=pd.getFullYear()+'-'+String(pd.getMonth()+1).padStart(2,'0');
    const A=hmMonth(pm), B=hmMonth(cm); const mx=Math.max(A.t,B.t,1); const mn=ym=>new Date(ym+'-15T12:00:00').toLocaleString('en-US',{month:'short'});
    const bars=el('div','hm-bars'); [[pm,A,'#8fbbe8'],[cm,B,'#f7b6c8']].forEach(([ym,o,c])=>{ const r=el('div','r'); r.append(el('span','m',mn(ym))); const b=el('span','b',o.n?hmUSD(o.t):'no days on record'); b.style.background=c; b.style.width=Math.max(8,Math.round(100*o.t/mx))+'%'; r.append(b); bars.append(r); }); m.append(bars); box.append(m);
    const N=hmOpen(); const q=N.all.filter(x=>x.yes||x.quick).length; const p=el('button','hm-pill'); p.type='button'; p.addEventListener('click',()=>hmGo('now'));
    p.append(el('b',null,N.all.length?(q?(q+(q===1?' quick answer':' quick answers')):(N.all.length+' waiting on you')):'Nothing waiting on you'), el('span',null,N.all.length?(q&&N.all.length>q?(N.all.length+' in all'):'One at a time'):'All clear')); box.append(p);
    box.append(el('h2',null,'What do you feel like doing?'));
    const H=state.home||{}; const T=H.tiles||{}; const g=el('div','hm-grid');
    const P=((H.promises||[]).filter(x=>x.date&&x.date>=t).sort((a,b)=>a.date.localeCompare(b.date)))[0];
    const R=(state.posts||[]).filter(x=>(x.status||'review')==='review').length;
    const RW=(state.albums&&state.albums.rows)||[]; const ay=RW.filter(r=>r.you);
    const fq=N.all.filter(x=>/fym|mat-?ch/i.test((x.id||'')+' '+(x.title||''))).length;
    const fd=d=>new Date(d+'T12:00:00').toLocaleDateString('en-US',{month:'short',day:'numeric'});
    [['promises','Promises','#ffe9a8',P?((P.short||P.name)+' is '+fd(P.date)):'Nothing dated ahead'],
     ['social','Social','#fbd3e0',state.posts==null?'Open to see what is ready':(R?(R+(R===1?' post waiting':' posts waiting')+' for your yes'):'Nothing waiting for your yes')],
     ['albums','Albums','#cfe2f7',state.albums==null?'Open to see the albums':(ay.length?(ay.length===1?(ay[0].name+' needs you'):(ay.length+' need you')):'Nothing needs you')],
     ['builder','Find Your Mat-ch','#cdebd5',fq?(fq+(fq===1?' question':' questions')+' for you'):'Nothing needs you']
    ].forEach(([tab,name,bg,line])=>{ const b=el('button','hm-tile'); b.type='button'; b.style.background=bg; b.addEventListener('click',()=>hmGo(tab==='builder'&&fq?'now':tab)); const im=(T[tab]||{}).img; if(im){ const i=document.createElement('img'); i.src=im; i.alt=''; i.loading='lazy'; b.append(i); } const x=el('span','t'); x.append(el('b',null,name), el('span','l',line)); b.append(x); g.append(b); });
    box.append(g);
    const lc=today&&today.lastCheck; box.append(el('p','hm-stamp','Money, posts, albums and questions are read live'+(lc?'; sales last checked '+ago(lc):'')+'.'));
  }
  function renderOne(){ const box=document.getElementById('oneCard'); if(!box) return; const ae=document.activeElement; if(ae&&box.contains(ae)&&ae.dataset&&ae.dataset.busy) return; box.textContent=''; const N=hmOpen(); if(!N.all.length) return; const c=el('div','one');
    if(!N.left.length){ c.append(el('h2',null,'That is all of them for now'), el('p','why',N.all.length+' set aside with “Not now”. They are still in the list below.')); const b=el('button','c','Go through them again'); b.type='button'; b.addEventListener('click',()=>{ try{ sessionStorage.removeItem('hqSkip'); }catch(e){} renderOne(); }); const bt=el('div','bt'); bt.append(b); c.append(bt); box.append(c); return; }
    const x=N.left[0]; c.append(el('p','otag',N.left.length+' left, one at a time'), el('h2',null,x.title||'')); if(x.why) c.append(linkify(el('p','why'),String(x.why).length>420?String(x.why).slice(0,420)+'…':x.why));
    const bt=el('div','bt'); const msg=el('p','hm-stamp'); const skip=()=>{ let sk=[]; try{ sk=JSON.parse(sessionStorage.getItem('hqSkip')||'[]'); }catch(e){} sk.push(x.id); try{ sessionStorage.setItem('hqSkip',JSON.stringify(sk)); }catch(e){} renderOne(); };
    if(x.yes){ const y=el('button','y',x.yes); y.type='button'; y.addEventListener('click',async()=>{ y.disabled=true; y.dataset.busy='1'; y.textContent='Saving…'; try{ const db=await claude.use('db'); if(!db) throw 0; const ans={text:x.yes,at:new Date().toISOString()}; await db.collection('needs').doc(x.id).update({answer:ans,answerSeen:false}); try{ await db.collection('answers').doc(x.id+'__'+Date.now()).set(Object.assign({need:x.id,title:x.title||''},ans)); }catch(e){} }catch(e){ y.disabled=false; delete y.dataset.busy; y.textContent=x.yes; msg.textContent='Couldn’t save. Try again.'; } }); bt.append(y); }
    const ch=el('button',x.yes?'c':'y',x.yes?'I have changes':'Answer it'); ch.type='button'; ch.addEventListener('click',()=>{ goNeed(x.id); setTimeout(()=>{ const ta=document.querySelector('[data-nid="'+x.id+'"] textarea'); if(ta) ta.focus(); },700); }); bt.append(ch);
    if(!x.yes){ const d=el('button','c','I did it ✓'); d.type='button'; d.addEventListener('click',()=>{ if(!d.dataset.sure){ d.dataset.sure='1'; d.textContent='Tap again to confirm'; return; } d.disabled=true; markDone(x.id); }); bt.append(d); }
    const nn=el('button','n','Not now'); nn.type='button'; nn.addEventListener('click',skip); bt.append(nn); c.append(bt,msg); box.append(c); }
  function renderPromises(){ const box=document.getElementById('prBody'); if(!box) return; box.textContent=''; const H=state.home; const t=etDate(); const L=((H&&H.promises)||[]).slice().sort((a,b)=>String(a.date||'9').localeCompare(String(b.date||'9')));
    const mon=L.length&&L[0].date?new Date(L.find(x=>x.date>=t)?.date+'T12:00:00'||Date.now()).toLocaleString('en-US',{month:'long'}):''; box.append(el('h2',null,(mon&&mon!=='Invalid Date'?mon+', ':'')+'promises first'));
    if(!L.length){ box.append(el('p','muted','No promises on record.')); return; }
    L.forEach(x=>{ const r=el('div','row'+(x.hard?' hard':'')+(x.date&&x.date<t&&!x.open?' past':'')); r.style.background=x.color||'#cfe2f7'; if(x.img&&!x.hard){ const i=document.createElement('img'); i.src=x.img; i.alt=''; i.loading='lazy'; r.append(i); } else if(x.hard&&x.date){ const d=new Date(x.date+'T12:00:00'); const dt=el('div','dt',String(d.getDate())); dt.append(el('span',null,d.toLocaleString('en-US',{month:'short'}))); r.append(dt); } else r.style.paddingLeft='18px';
      const b=el('div','x'); b.append(el('span','w',x.when||''), el('span','n',x.name||''), el('span','s',x.line||'')); r.append(b); box.append(r); });
    if(H&&H.promisesAt) box.append(el('p','hm-stamp','List updated '+ago(H.promisesAt)+'.')); }
  let __hmT=0; function homeSoon(){ clearTimeout(__hmT); __hmT=setTimeout(()=>{ try{renderHome();}catch(e){ try{ __fail('home','drawing: '+(e&&e.message||e)); }catch(_){} } try{renderOne();}catch(e){} try{renderPromises();}catch(e){} },120); }
  async function loadHome(){ try{ const db=await claude.use('db'); if(!db) return; const d=await db.doc('hq/home').get(); state.home=(d&&d.exists)?d.data():null; homeSoon(); }catch(e){} }
  setTimeout(homeSoon,50); setTimeout(loadHome,400);
  document.addEventListener('click',e=>{ const b=e.target&&e.target.closest&&e.target.closest('#t-home,#t-promises'); if(b) loadHome(); });
'''
rep("  const split=()=>{", js+"\n  const split=()=>{")
# redraw hooks on the listeners that feed Home
for a in ["state.needs=docs(s); renderNeeds();","state.posts=docs(s); try{renderPosts();","state.money=docs(s); renderMoney();","state.albums=d.exists?d.data():null; renderAlbums();"]:
    rep(a, a.split(';')[0]+'; try{homeSoon();}catch(e){}'+a[len(a.split(';')[0])+1:])

rep("let start='now'; const h=(location.hash||'').slice(1); if(['now',","let start='home'; const h=(location.hash||'').slice(1); if(['home','promises','now',")
# More closes after a pick; More is lit when the open view lives inside it
old=s_show=None
a=s.index("  function show(p){ {"); b=s.index("tabs.forEach(t=>t.setAttribute('aria-selected'",a)
s=s[:a]+"  function show(p){ { const bt=document.getElementById('t-'+p), nv=document.querySelector('nav'), mb=document.getElementById('moreBtn'); if(nv&&mb){ nv.classList.remove('open'); mb.setAttribute('aria-expanded','false'); mb.textContent='More ▾'; mb.classList.toggle('on',!!(bt&&bt.classList.contains('xtra'))); document.body.classList.toggle('onhome',p==='home'); try{ document.documentElement.style.setProperty('--navh',nv.getBoundingClientRect().height+'px'); }catch(e){} } } "+s[b:]
# tab names for the no-silent-failure banner
rep("const __TABNAME={now:'Now',","const __TABNAME={home:'Home',promises:'Promises',now:'Now',")
rep("return v?v.id.slice(2):'now'; };","return v?v.id.slice(2):'home'; };")
open('index.html','w',encoding='utf8').write(s); print(len(s))
