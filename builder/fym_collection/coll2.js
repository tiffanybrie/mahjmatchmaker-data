/*COLL2 My collection slice 2 (Tiffany Dec 19 5:26pm, docs/FOR-REBUILD.md): "Not in our catalog? Add your own." Photo (camera or
  library), crop, name, category, optional brand; colors read from the photo with the catalog's color families (port of
  builder/fym_fix_nov07/tilerank_v118.py family() + score); the item then joins the app's own tables (M / R / D.sets + T, IMG, MC,
  Table view) so every view and the matching treat it like a catalog item. Private: photos live in this browser (IndexedDB),
  nothing is uploaded, no moderation queue.*/
(function(){
if(!window.OWN)return;
const KS={t:'Tiles',m:'Mat',r:'Racks'};
/* ---------- storage: IndexedDB (photos), memory fallback ---------- */
const DBN='fym_mine',ST='items';let dbp=null,MEMDB={};
function db(){if(dbp)return dbp;dbp=new Promise((res,rej)=>{try{const q=indexedDB.open(DBN,1);q.onupgradeneeded=()=>{q.result.createObjectStore(ST,{keyPath:'id'});};q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error);}catch(e){rej(e);}});return dbp;}
const tx=(mode,f)=>db().then(d=>new Promise((res,rej)=>{const t=d.transaction(ST,mode),s=t.objectStore(ST);const r=f(s);t.oncomplete=()=>res(r&&r.result);t.onerror=()=>rej(t.error);}));
const idbAll=()=>tx('readonly',s=>s.getAll()).catch(()=>Object.values(MEMDB));
const idbPut=o=>tx('readwrite',s=>s.put(o)).catch(()=>{MEMDB[o.id]=o;window.MINE_MEM=1;});
const idbDel=id=>tx('readwrite',s=>s.delete(id)).catch(()=>{delete MEMDB[id];});
/* ---------- color: the catalog's families + swatches ---------- */
function lab3(r,g,b){[r,g,b]=[r,g,b].map(v=>{v/=255;return v>.04045?Math.pow((v+.055)/1.055,2.4):v/12.92;});let x=(r*.4124+g*.3576+b*.1805)/.95047,y=r*.2126+g*.7152+b*.0722,z=(r*.0193+g*.1192+b*.9505)/1.08883;const f=t=>t>.008856?Math.cbrt(t):7.787*t+16/116;x=f(x);y=f(y);z=f(z);return [116*y-16,500*(x-y),200*(y-z)];}
const hexL=h=>lab3(parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16));
const ceff=L=>Math.hypot(L[1],L[2])*(1+Math.min(1,Math.max(0,(45-L[0])/45))*.6);
const cw=L=>Math.min(1,Math.max(0,(ceff(L)-6)/14));
const hueL=L=>((Math.atan2(L[2],L[1])*180/Math.PI)%360+360)%360;
function family(hx){const L=hexL(hx),c=ceff(L),h=hueL(L),l=L[0];   /* tilerank_v118.family */
 if(c<9)return l>=38?['neutral']:['dark'];
 if(l>=75&&c<30&&(h>=330||h<62))return h>=30&&h<62?['pink','orange']:h>=330?['pink','purple']:['pink'];
 if(h>=345||h<40)return ((l>=58&&h<40&&(h>=345||h<30))||(h>=345&&l>=50))?['pink']:(l>=50?['red','pink']:['red']);
 if(h<70)return !(l<50&&c<40)?['orange']:['dark','orange'];
 if(h<105)return l>=60?['yellow']:['yellow','dark'];
 if(h<170)return ['green'];if(h<240)return ['green','blue'];
 if(h<295)return (l<75||c>25)?['blue']:['blue','purple'];return l<72?['purple']:['purple','pink'];}
const hex=(r,g,b)=>'#'+[r,g,b].map(v=>Math.round(Math.max(0,Math.min(255,v))).toString(16).padStart(2,'0')).join('');
function palette(cv){/* k-means (k=7) on a 72 px copy: [[hex,weight]] like the catalog's ms */
 const W=72,H=Math.max(1,Math.round(cv.height*W/cv.width)),c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.drawImage(cv,0,0,W,H);
 const d=x.getImageData(0,0,W,H).data,P=[];for(let i=0;i<d.length;i+=4){if(d[i+3]<128)continue;P.push([d[i],d[i+1],d[i+2],lab3(d[i],d[i+1],d[i+2])]);}
 if(!P.length)return [['#cccccc',1]];const K=Math.min(7,P.length);let C=[];for(let k=0;k<K;k++)C.push(P[Math.floor((k+.5)*P.length/K)][3].slice());
 let A=new Array(P.length).fill(0);for(let it=0;it<10;it++){const sum=C.map(()=>[0,0,0,0]);P.forEach((p,i)=>{let b=0,bd=1e9;for(let k=0;k<K;k++){const L=C[k],dd=(p[3][0]-L[0])**2+(p[3][1]-L[1])**2+(p[3][2]-L[2])**2;if(dd<bd){bd=dd;b=k;}}A[i]=b;const s=sum[b];s[0]+=p[3][0];s[1]+=p[3][1];s[2]+=p[3][2];s[3]++;});C=C.map((L,k)=>sum[k][3]?[sum[k][0]/sum[k][3],sum[k][1]/sum[k][3],sum[k][2]/sum[k][3]]:L);}
 const rgb=C.map(()=>[0,0,0,0]);P.forEach((p,i)=>{const s=rgb[A[i]];s[0]+=p[0];s[1]+=p[1];s[2]+=p[2];s[3]++;});
 const out=rgb.filter(s=>s[3]).map(s=>[hex(s[0]/s[3],s[1]/s[3],s[2]/s[3]),s[3]/P.length]).sort((a,b)=>b[1]-a[1]);
 const m=[];out.forEach(([h,w])=>{const L=hexL(h),o=m.find(z=>Math.hypot(...hexL(z[0]).map((v,j)=>v-L[j]))<10);if(o)o[1]+=w;else m.push([h,w]);});
 return m.filter(z=>z[1]>=.03).map(z=>[z[0],Math.round(z[1]*1000)/1000]);}
function fams(ms){const f=new Set();ms.forEach(([h,w])=>{if(w<.1)return;family(h).forEach(x=>f.add(x));});if(!f.size)family(ms[0][0]).forEach(x=>f.add(x));return [...f].filter(x=>x!=='dark'||f.size===1);}
/* ---------- the catalog's tiles-x-mat score (tilerank_v118.score_set, CIE76) ---------- */
const KD=d=>Math.exp(-((d/16)**2));const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
function matModel(ms){if(!ms||!ms.length)return null;const L=ms.map(z=>hexL(z[0])),s0=ms.map(z=>z[1]),t=s0.reduce((a,b)=>a+b,0)||1,s=s0.map(v=>v/t),c=L.map(cw);
 let q=s.map((v,i)=>v*(.2+.8*c[i]));const qt=q.reduce((a,b)=>a+b,0)||1;q=q.map(v=>v/qt);const mc=s.reduce((a,v,i)=>a+v*c[i],0);let p=s.map((v,i)=>v*c[i]);const pt=p.reduce((a,b)=>a+b,0);p=pt>.05?p.map(v=>v/pt):q;return {L,q,p,mc};}
function setModel(back,acc){const Lb=hexL(back),A=[],Aw=[];(acc||[]).forEach(([h,w])=>{const L=hexL(h);if(cw(L)<.45||w<.03||dist(L,Lb)<14)return;const j=A.findIndex(a=>dist(a,L)<8);if(j>=0)Aw[j]+=w;else{A.push(L);Aw.push(w);}});const t=Aw.reduce((a,b)=>a+b,0)||1;return {Lb,A,Aw:Aw.map(v=>v/t)};}
function score(st,m){if(!st||!m)return -9;const kb=m.L.map(L=>KD(dist(st.Lb,L))),backCov=m.q.reduce((a,v,i)=>a+v*kb[i],0),cwb=cw(st.Lb),nb=.22+.55*(1-m.mc),backFit=Math.min(1,backCov/.3)*(nb+(1-nb)*cwb);
 let accFit=0,cover;if(st.A.length){const ka=st.A.map(a=>m.L.map(L=>KD(dist(a,L))));const pres=ka.map(r=>Math.min(1,r.reduce((s,v,i)=>s+v*m.q[i],0)/.12));accFit=pres.reduce((s,v,j)=>s+st.Aw[j]*v,0);
  cover=m.p.reduce((s,v,i)=>s+v*Math.max(kb[i]*(.35+.65*cwb),Math.max(...ka.map(r=>r[i]))*.75),0);}else cover=m.p.reduce((s,v,i)=>s+v*kb[i]*(.35+.65*cwb),0);
 return .38*backFit+.17*accFit+.30*cover;}
const SM={},MMC={};const setM=s=>{if(SM[s.slug])return SM[s.slug];const b=((typeof TVD==='object'&&TVD.backs&&TVD.backs[s.slug])||{}).b||s.tc||'#f3f1ea';return SM[s.slug]=setModel(b,s.mine?s.ms.slice(1):null);};
const matM=id=>{if(id in MMC)return MMC[id];let ms=null;try{ms=M[id]&&M[id].ms;}catch(e){}return MMC[id]=matModel(ms);};
window.MINESCORE=(s,id)=>score(setM(s),matM(id));
/* ---------- the user's items in the app's tables ---------- */
const MINE=window.MINE={items:{},ready:false};
const AFTER=(n,f)=>{try{(window.FYMLAZY&&FYMLAZY.after&&FYMLAZY.cfg&&FYMLAZY.cfg.ds?FYMLAZY.after:function(a,b){b();})(n,f);}catch(e){try{f();}catch(x){}}};
const GROUP={pink:'Pink',red:'Red',blue:'Blue',green:'Green',purple:'Purple',yellow:'Yellow & Orange',orange:'Yellow & Orange',neutral:'Ivory',dark:'Brown'};
/* own key: tiles are owned by set slug ('t:u-id', as catalog tiles 't:<slug>'); mats and racks by table key ('m:u:id') */
const okey=o=>o.k==='t'?'t:u-'+o.id:o.k+':u:'+o.id;
function inject(o){const id='u:'+o.id;MINE.items[o.id]=o;
 if(o.k==='m'){M[id]={n:o.n,bn:o.b||'My own',b:'',u:'',dc:'',pa:false,nc:true,rt:false,c:false,ml:false,f:id,th:id+'#t',w:o.w||1200,h:o.h||1200,mf:o.mf,ms:o.ms,hol:false,mine:1,u0:''};MC[id]=o.full;IMG[id+'#t']=o.th;delete MMC[id];AFTER('tv',()=>{TVD.cls[id]='A';});}
 else if(o.k==='t'){T[id]={full:o.full,n:o.n,bn:o.b||'My own',u:'',dc:'',pa:false,nc:true,rt:false,pile:id+'#p',src:'',u0:'',tw:.9,mine:1};IMG[id+'#p']=o.th;
  const slug='u-'+o.id;let s=D.sets.find(x=>x.slug===slug);if(!s){s={slug,name:o.n,maker:o.b||'My own',tile:id,tc:o.ms[0][0],tag:'',m:[],cat:true,mine:1,ms:o.ms};
   let rk=null;Object.defineProperty(s,'rank',{configurable:true,enumerable:true,get(){return rk||(rk=rankFor(s));},set(v){rk=v;}});Object.defineProperty(s,'cr',{configurable:true,enumerable:true,get(){return [];},set(v){}});D.sets.push(s);}
  else{s.hid=false;s.name=o.n;s.maker=o.b||'My own';}
  (o.mf||[]).forEach(f=>{const g=GROUP[f];if(g&&BACKG[g]&&!BACKG[g].includes(o.n))BACKG[g].push(o.n);});
  AFTER('tv',()=>{TVD.backs[slug]={b:o.ms[0][0]};});}
 else if(o.k==='r'){AFTER('racks',()=>{R[id]={n:o.n,bn:o.b||'My own',b:'',u:'',dc:'',pa:false,nc:true,rt:false,c:true,ml:false,sk:false,hx:o.ms[0][0],rf:o.rf,rs:Object.fromEntries(o.rf.map(f=>[f,1.4])),im:id+'#r',pq:5,mine:1,u0:''};});IMG[id+'#r']=o.th;AFTER('tv',()=>{TVD.rk[id]=1;TVD.ro[id]=o.full;});}
 const x=okey(o);if(!OWN.has(x)){const a=OWN.get();a.unshift(x);LS.set(OWN.k,JSON.stringify(a));}}
function rankFor(s){/* mats for the user's tiles: every catalog mat scored like the catalog's tile ranking, best first */
 const st=setM(s),O=D.order,out=[];for(let i=0;i<O.length;i++){const m=matM(O[i]);if(!m)continue;out.push([score(st,m),i]);}out.sort((a,b)=>b[0]-a[0]);return out.map(x=>x[1]);}
const mineMats=()=>Object.values(MINE.items).filter(o=>o.k==='m'&&M['u:'+o.id]).map(o=>'u:'+o.id);
window.MINEM=mineMats;
/* catalog mat decks: the user's own mats join where they fit (front when the color score is good, else after 30) */
function withMine(L,s){const mm=mineMats();if(!mm.length||!s)return L;const sc=mm.map(id=>[id,score(setM(s),matM(id))]);const top=sc.filter(x=>x[1]>=.4).sort((a,b)=>b[1]-a[1]).map(x=>x[0]),rest=sc.filter(x=>x[1]<.4).map(x=>x[0]);const b=L.filter(id=>!mm.includes(id));return [...top,...b.slice(0,30),...rest,...b.slice(30)];}
{const _p=matPool;matPool=function(){return withMine(_p(),set());};}
{const _c=colorPool;colorPool=function(){return withMine(_c(),set());};}
{const _d=doorMats0;doorMats0=function(){const L=_d();const mm=mineMats().filter(id=>(!S.mbr||M[id].bn===S.mbr)&&(!(S.dfams||[]).filter(x=>x!=='holiday').length||HASC(id,(S.dfams||[]).filter(x=>x!=='holiday'))));return [...mm,...L.filter(id=>!mm.includes(id))];};}
{const _s=setsForMat0;setsForMat0=function(id){
  if(String(id).startsWith('u:')){const m=matM(id);const rows=D.sets.map((s,i)=>[s,i]).filter(x=>VIS(x[0])).map(([s,i])=>({s,i,her:false,sc:score(setM(s),m)})).filter(r=>r.sc>-5).sort((a,b)=>b.sc-a.sc).map((r,j)=>Object.assign(r,{p:j}));return {her:[],alb:rows.filter(r=>!r.s.cat),cat:rows.filter(r=>r.s.cat)};}
  const g=_s(id),fix=a=>(a||[]).map(r=>{if(r.s.mine){r.p=score(setM(r.s),matM(id))>=.4?-1:1e8;}return r;}).sort((a,b)=>a.p-b.p);return Object.assign({},g,{alb:fix(g.alb),cat:fix(g.cat)});};}
if(window.FYMLAZY&&FYMLAZY.pos){const _q=FYMLAZY.pos;FYMLAZY.pos=function(i,ix){const s=D.sets[i];if(s&&s.mine)return s.rank.indexOf(ix);return _q(i,ix);};}
/* "+ Mine" on the user's own item is a fixed "My own" badge (remove it from the shelf) */
{const _o=window.OWB;window.OWB=function(t,id){if(String(id).startsWith('u:')||String(id).startsWith('u-'))return '<span class="owb ownu" aria-pressed="true" title="Your own item">✓ My own</span>';return _o(t,id);};}
/* ---------- the add sheet ---------- */
const AD={k:'m',img:null,rect:null,ms:null,busy:false};
window.COLLADD=()=>`<button type="button" class="cown" data-mineadd>Not in our catalog? <b>Add your own</b></button>`;
function sheet(){return `<div class="sbox mbox" role="dialog" aria-label="Add your own"><button type="button" class="sclose" data-minex aria-label="Close">✕</button><h2>Add your own</h2>
<p class="shint">For a piece that isn’t in our catalog. Your photo stays on this device: only you can see it.</p>
<div class="stabs ctabs" role="group" aria-label="What is it">${['t','m','r'].map(k=>`<button type="button" data-minek="${k}" aria-pressed="${AD.k===k}">${KS[k]}</button>`).join('')}</div>
<div class="mph"><label class="mbtn">Take a photo<input type="file" accept="image/*" capture="environment" data-minefile hidden></label><label class="mbtn gh">Choose a photo<input type="file" accept="image/*" data-minefile hidden></label></div>
<div class="mcrop" id="mcrop" ${AD.img?'':'hidden'}><canvas id="mcv"></canvas><p class="shint">${AD.k==='m'?'Drag each dot to a corner of the mat: we straighten it.':AD.k==='t'?'Best: 4 to 8 tiles face up in a row. Drag the box around them.':'Drag the box to one rack, side on.'} ${AD.k==='m'?'':'Drag a corner to resize.'}</p></div>
<div class="mf"><label for="mname">Name</label><input id="mname" maxlength="60" placeholder="${AD.k==='m'?'e.g. Grandma’s green mat':AD.k==='t'?'e.g. My vintage Bakelite set':'e.g. Walnut racks'}" value="${esc(AD.n||'')}" autocomplete="off"><div class="msug" id="msug"></div>
<label for="mbrand">Brand <small>(optional)</small></label><input id="mbrand" maxlength="40" placeholder="Who made it?" value="${esc(AD.b||'')}"></div>
<div class="msw" id="msw">${swHTML()}</div>
<p class="aerr" id="merr" ${AD.err?'':'hidden'}>${esc(AD.err||'')}</p>
<button type="button" class="abtn" data-minesave ${AD.img&&!AD.busy?'':'disabled'}>${AD.busy?'Saving…':'Add to My collection'}</button></div>`;}
function openAdd(k){AD.k=k||AD.k;let ov=document.getElementById('mineov');if(!ov){ov=document.createElement('div');ov.id='mineov';document.body.appendChild(ov);}ov.innerHTML=sheet();if(AD.img)drawCrop();trk('own',{x:'addown:'+AD.k});}
function closeAdd(){const ov=document.getElementById('mineov');if(ov)ov.remove();}
function keepForm(){const n=document.getElementById('mname'),b=document.getElementById('mbrand');if(n)AD.n=n.value;if(b)AD.b=b.value;}
function defRect(w,h,k){if(k==='r')return {x:w*.04,y:h*.33,w:w*.92,h:h*.34};const s=Math.min(w,h)*.9;return k==='m'?{x:(w-s)/2,y:(h-s)/2,w:s,h:s}:{x:w*.05,y:h*.05,w:w*.9,h:h*.9};}
function quadOf(r){return [[r.x,r.y],[r.x+r.w,r.y],[r.x+r.w,r.y+r.h],[r.x,r.y+r.h]];}
function drawCrop(){if(AD.k==='m'&&AD.q)return drawQuad();const cv=document.getElementById('mcv');if(!cv||!AD.img)return;const im=AD.img,box=cv.parentElement,maxW=Math.min(box.clientWidth||320,560),sc=Math.min(maxW/im.width,420/im.height);cv.width=Math.round(im.width*sc);cv.height=Math.round(im.height*sc);AD.sc=sc;
 const x=cv.getContext('2d'),r=AD.rect;x.drawImage(im,0,0,cv.width,cv.height);x.fillStyle='rgba(20,30,40,.55)';const R_={x:r.x*sc,y:r.y*sc,w:r.w*sc,h:r.h*sc};
 x.fillRect(0,0,cv.width,R_.y);x.fillRect(0,R_.y+R_.h,cv.width,cv.height-R_.y-R_.h);x.fillRect(0,R_.y,R_.x,R_.h);x.fillRect(R_.x+R_.w,R_.y,cv.width-R_.x-R_.w,R_.h);
 x.strokeStyle='#fff';x.lineWidth=2;x.strokeRect(R_.x,R_.y,R_.w,R_.h);x.fillStyle='#2f7f7a';[[0,0],[1,0],[0,1],[1,1]].forEach(([a,b])=>{x.beginPath();x.arc(R_.x+a*R_.w,R_.y+b*R_.h,9,0,7);x.fill();x.stroke();});}
function drawQuad(){const cv=document.getElementById('mcv');if(!cv||!AD.img)return;const im=AD.img,box=cv.parentElement,maxW=Math.min(box.clientWidth||320,560),sc=Math.min(maxW/im.width,420/im.height);cv.width=Math.round(im.width*sc);cv.height=Math.round(im.height*sc);AD.sc=sc;
 const x=cv.getContext('2d'),P=AD.q.map(([a,b])=>[a*sc,b*sc]);x.drawImage(im,0,0,cv.width,cv.height);x.fillStyle='rgba(20,30,40,.55)';x.beginPath();x.rect(0,0,cv.width,cv.height);x.moveTo(P[0][0],P[0][1]);for(let i=3;i>=1;i--)x.lineTo(P[i][0],P[i][1]);x.closePath();x.fill('evenodd');
 x.strokeStyle='#fff';x.lineWidth=2;x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.stroke();x.fillStyle='#2f7f7a';P.forEach(p=>{x.beginPath();x.arc(p[0],p[1],10,0,7);x.fill();x.stroke();});}
/* homography: unit square -> quad (Heckbert), used to straighten a mat photo taken at an angle */
function sq2q(q){const [[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=q,dx1=x1-x2,dx2=x3-x2,dy1=y1-y2,dy2=y3-y2,sx=x0-x1+x2-x3,sy=y0-y1+y2-y3;let g=0,h=0;
 if(Math.abs(sx)>1e-9||Math.abs(sy)>1e-9){const den=dx1*dy2-dx2*dy1;g=(sx*dy2-dx2*sy)/den;h=(dx1*sy-sx*dy1)/den;}
 return [x1-x0+g*x1,x3-x0+h*x3,x0,y1-y0+g*y1,y3-y0+h*y3,y0,g,h];}
function warp(max){const q=AD.q,src=AD.img,W=src.width,H=src.height;const sd=src.getContext('2d').getImageData(0,0,W,H).data;
 const side=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),N=Math.max(64,Math.min(max,Math.round(Math.max(side(q[0],q[1]),side(q[3],q[2]),side(q[0],q[3]),side(q[1],q[2])))));
 const c=document.createElement('canvas');c.width=c.height=N;const cx=c.getContext('2d'),out=cx.createImageData(N,N),od=out.data,[a,b,cc,d,e,f,g,h]=sq2q(q);
 for(let j=0;j<N;j++){const v=(j+.5)/N;for(let i=0;i<N;i++){const u=(i+.5)/N,w=g*u+h*v+1,X=(a*u+b*v+cc)/w,Y=(d*u+e*v+f)/w;
  const x0=Math.max(0,Math.min(W-2,Math.floor(X))),y0=Math.max(0,Math.min(H-2,Math.floor(Y))),fx=Math.max(0,Math.min(1,X-x0)),fy=Math.max(0,Math.min(1,Y-y0)),o=(j*N+i)*4,p=(y0*W+x0)*4,p2=p+W*4;
  for(let k=0;k<3;k++)od[o+k]=(sd[p+k]*(1-fx)+sd[p+4+k]*fx)*(1-fy)+(sd[p2+k]*(1-fx)+sd[p2+4+k]*fx)*fy;od[o+3]=255;}}
 cx.putImageData(out,0,0);return c;}
function cropCanvas(max){if(AD.k==='m'&&AD.q)return warp(max);const r=AD.rect,s=Math.min(1,max/Math.max(r.w,r.h)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(r.w*s));c.height=Math.max(1,Math.round(r.h*s));c.getContext('2d').drawImage(AD.img,r.x,r.y,r.w,r.h,0,0,c.width,c.height);return c;}
function swHTML(){return AD.ms?`<small>${AD.fix?'Your colors':'Look right? Tap a color to fix it.'}</small><span>${AD.ms.slice(0,6).map((z,i)=>`<label class="mswb" title="${z[0]}"><i style="background:${z[0]}"></i><input type="color" value="${z[0]}" data-msw="${i}" aria-label="Color ${i+1}"></label>`).join('')}</span>`:'';}
function readColors(){if(AD.fix&&AD.ms){const sw=document.getElementById('msw');if(sw)sw.innerHTML=swHTML();return;}try{AD.ms=palette(cropCanvas(240));}catch(e){AD.ms=null;}const sw=document.getElementById('msw');if(sw&&AD.ms)sw.innerHTML=swHTML();}
function loadFile(f){AD.err='';if(!f)return;if(!/^image\//.test(f.type||'image/')){AD.err='That file isn’t a photo.';openAdd();return;}if(f.size>30e6){AD.err='That photo is too big (over 30 MB). Try a smaller one.';openAdd();return;}
 const u=URL.createObjectURL(f),im=new Image();im.onload=()=>{const big=Math.max(im.width,im.height),s=Math.min(1,2000/big),c=document.createElement('canvas');c.width=Math.round(im.width*s);c.height=Math.round(im.height*s);c.getContext('2d').drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(u);
  AD.img=c;AD.rect=defRect(c.width,c.height,AD.k);AD.q=quadOf(AD.rect);AD.fix=0;keepForm();openAdd();readColors();};im.onerror=()=>{URL.revokeObjectURL(u);AD.err='We couldn’t open that photo. Try a JPG or PNG.';openAdd();};im.src=u;}
/* crop drag */
let drag=null;const ptr=e=>{const cv=document.getElementById('mcv'),b=cv.getBoundingClientRect(),t=e.touches?e.touches[0]:e;return [(t.clientX-b.left)*(cv.width/b.width)/AD.sc,(t.clientY-b.top)*(cv.height/b.height)/AD.sc];};
document.addEventListener('pointerdown',e=>{if(!(e.target&&e.target.id==='mcv'))return;e.preventDefault();const [x,y]=ptr(e),r=AD.rect,tol=22/AD.sc;
 if(AD.k==='m'&&AD.q){const i=AD.q.findIndex(p=>Math.hypot(p[0]-x,p[1]-y)<tol*1.3);drag={qi:i,x,y,q:AD.q.map(p=>p.slice())};if(i<0&&!inQuad(AD.q,x,y))drag=null;try{e.target.setPointerCapture(e.pointerId);}catch(z){}return;}const cs=[[r.x,r.y,'nw'],[r.x+r.w,r.y,'ne'],[r.x,r.y+r.h,'sw'],[r.x+r.w,r.y+r.h,'se']];const c=cs.find(z=>Math.abs(z[0]-x)<tol&&Math.abs(z[1]-y)<tol);
 drag={m:c?c[2]:(x>r.x&&x<r.x+r.w&&y>r.y&&y<r.y+r.h?'move':null),x,y,r:Object.assign({},r)};if(!drag.m)drag=null;try{e.target.setPointerCapture(e.pointerId);}catch(z){}},true);
document.addEventListener('pointermove',e=>{if(!drag)return;e.preventDefault();const [x,y]=ptr(e),dx=x-drag.x,dy=y-drag.y,o=drag.r,W=AD.img.width,H=AD.img.height,mn=40;
 if(drag.q){const cl=(v,m)=>Math.max(0,Math.min(m,v));AD.q=drag.qi>=0?drag.q.map((p,i)=>i===drag.qi?[cl(p[0]+dx,W),cl(p[1]+dy,H)]:p):drag.q.map(p=>[cl(p[0]+dx,W),cl(p[1]+dy,H)]);drawQuad();return;}
 let r=Object.assign({},o);
 if(drag.m==='move'){r.x=Math.max(0,Math.min(W-o.w,o.x+dx));r.y=Math.max(0,Math.min(H-o.h,o.y+dy));}
 else{if(drag.m.includes('w')){r.x=Math.max(0,Math.min(o.x+o.w-mn,o.x+dx));r.w=o.x+o.w-r.x;}if(drag.m.includes('e')){r.w=Math.max(mn,Math.min(W-o.x,o.w+dx));}if(drag.m.includes('n')){r.y=Math.max(0,Math.min(o.y+o.h-mn,o.y+dy));r.h=o.y+o.h-r.y;}if(drag.m.includes('s')){r.h=Math.max(mn,Math.min(H-o.y,o.h+dy));}}
 AD.rect=r;drawCrop();},true);
document.addEventListener('pointerup',()=>{if(drag){drag=null;AD.fix=0;readColors();}},true);
function inQuad(q,x,y){let c=false;for(let i=0,j=3;i<4;j=i++){const [xi,yi]=q[i],[xj,yj]=q[j];if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c;}return c;}
/* save */
const CAP=60;
function save(){keepForm();const n=String(AD.n||'').trim();if(Object.keys(MINE.items).length>=CAP){AD.err=`You can keep up to ${CAP} of your own photos. Remove one to add another.`;openAdd();return;}if(!n){AD.err='Give it a name.';openAdd();setTimeout(()=>{const e=document.getElementById('mname');if(e)e.focus();},50);return;}if(!AD.img)return;
 AD.busy=true;openAdd();try{if(!AD.ms)readColors();const k=AD.k,id=Date.now().toString(36)+Math.random().toString(36).slice(2,6);
  const full=cropCanvas(k==='m'?1200:k==='t'?1000:900),q=k==='t'?.86:.84;
  let thc;if(k==='r'){thc=cropCanvas(480);}else{const s=Math.min(full.width,full.height);thc=document.createElement('canvas');thc.width=thc.height=320;thc.getContext('2d').drawImage(full,(full.width-s)/2,(full.height-s)/2,s,s,0,0,320,320);}
  const fullU=k==='r'?full.toDataURL('image/png'):full.toDataURL('image/jpeg',q),thU=k==='r'?thc.toDataURL('image/png'):thc.toDataURL('image/jpeg',.82);
  const ms=AD.ms||[['#cccccc',1]],mf=fams(ms),rf=[...new Set(mf.map(f=>f==='dark'?'black':f))];
  const o={id,k,n,b:String(AD.b||'').trim(),full:fullU,th:thU,w:full.width,h:full.height,ms,mf,rf,at:Date.now(),v:1};
  idbPut(o).then(()=>{inject(o);/*Dec 20 (Main 11:44pm Q + QA): an own piece turns My collection On the first time, like + Mine*/if(S.cmode==='off'&&!LS.get('fym_coll_mode')&&window.collMode)window.collMode('on','first',1);AD.busy=false;AD.img=null;AD.ms=null;AD.n='';AD.b='';closeAdd();if(typeof toast==='function')toast(window.MINE_MEM?'Added. (This browser won’t keep photos after you close it.)':'Added to My collection');try{renderAll();}catch(e){}if(window.openColl)openColl(k);trk('own',{x:'saved:'+k});trk('upload',{x:k+':'+n.slice(0,60)+'|'+String(o.b||'').slice(0,40)});});/* demand signal: names and brands only, never photos (spec 4) */
 }catch(e){AD.busy=false;AD.err='Something went wrong saving that photo. Please try again.';openAdd();}}
function removeMine(rid){const o=MINE.items[rid];if(!o)return;const id='u:'+rid;try{if(S.rpick&&S.rpick.includes(id))S.rpick=S.rpick.filter(x=>x!==id);}catch(e){}idbDel(rid);delete MINE.items[rid];const a=OWN.get(),i=a.indexOf(okey(o));if(i>=0){a.splice(i,1);LS.set(OWN.k,JSON.stringify(a));}
 if(o.k==='m'){delete M[id];}else if(o.k==='r'){try{delete R[id];}catch(e){}}else{const s=D.sets.find(x=>x.slug==='u-'+rid);if(s)s.hid=true;}
 if(S.fav===id||(S.set!=null&&set()&&set().slug==='u-'+rid)){try{doStartOver();}catch(e){}}try{renderAll();}catch(e){}}
document.addEventListener('click',e=>{const q=s=>e.target.closest&&e.target.closest(s);let b;
 if(q('[data-mineadd]')){e.preventDefault();e.stopImmediatePropagation();AD.err='';const t=(document.querySelector('#starsov [data-ctab][aria-pressed="true"]')||{}).dataset;openAdd(t&&t.ctab||AD.k);return;}
 if(q('[data-minex]')||(e.target&&e.target.id==='mineov')){e.preventDefault();e.stopImmediatePropagation();closeAdd();return;}
 if(b=q('[data-minek]')){e.preventDefault();e.stopImmediatePropagation();keepForm();AD.err='';AD.k=b.dataset.minek;if(AD.img){AD.rect=defRect(AD.img.width,AD.img.height,AD.k);AD.q=quadOf(AD.rect);AD.fix=0;}openAdd();if(AD.img)readColors();return;}
 if(q('[data-minesave]')){e.preventDefault();e.stopImmediatePropagation();save();return;}
 if(b=q('[data-minerm]')){e.preventDefault();e.stopImmediatePropagation();const o=MINE.items[b.dataset.minerm];if(o){const keep=Object.assign({},o);removeMine(b.dataset.minerm);if(window.openColl)openColl();const un=()=>idbPut(keep).then(()=>{inject(keep);try{renderAll();}catch(x){}if(window.openColl)openColl(keep.k);});if(window.utoast)utoast('Removed “'+o.n+'”','Undo',un);}return;}
},true);
document.addEventListener('change',e=>{if(e.target&&e.target.matches&&e.target.matches('[data-minefile]')){keepForm();loadFile(e.target.files&&e.target.files[0]);}},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeAdd();});
/* shelf: own items get a Remove button */
{const _o=window.openColl;window.openColl=function(t){_o(t);mark();};}
function mark(){document.querySelectorAll('#starsov .cit').forEach(c=>{const b=c.querySelector('[data-ownt],[data-ownm],[data-ownr]');if(!b||c.querySelector('[data-minerm]'))return;const v=b.dataset.ownm||b.dataset.ownr||(b.dataset.ownt!=null&&D.sets[+b.dataset.ownt]?D.sets[+b.dataset.ownt].slug:'');const m=String(v).match(/^u[:-](.+)$/);if(m)c.insertAdjacentHTML('beforeend',`<button type="button" class="crm" data-minerm="${esc(m[1])}">Remove</button>`);});}
/* QA HOLD Dec 20: coll1 and the account sheet stop propagation on document, so this runs from a window capture listener (fires first; the work waits for their render) */
function collPost(){try{const ov=document.getElementById('starsov');if(ov)mark();const out=document.querySelector('[data-acct-out]');if(out&&!out.parentElement.querySelector('[data-delall]'))out.insertAdjacentHTML('afterend','<button type="button" class="agh" data-delall>'+(window.FYM_APP?'Delete my account and photos':'Delete my data')+'</button>');const bx=document.querySelector('#starsov .cbox');if(bx&&!bx.querySelector('[data-delall]'))bx.insertAdjacentHTML('beforeend','<p class="cdel"><button type="button" class="alnk" data-delall>Delete my collection, photos and saved data</button></p>');}catch(e){}}
window.COLLPOST=collPost;window.addEventListener('click',()=>{setTimeout(collPost,0);setTimeout(collPost,250);},true);
/* "Is it this one?": while they type a name, suggest catalog pieces so nobody uploads what we already have (spec 3.4) */
function sugg(){const box=document.getElementById('msug'),inp=document.getElementById('mname');if(!box||!inp)return;const v=NRM((inp.value+' '+((document.getElementById('mbrand')||{}).value||'')).trim());
 if(v.length<3){box.innerHTML='';return;}const toks=v.split(/\s+/).filter(t=>t.length>1);const hit=t=>{const h=NRM(t);return toks.filter(k=>h.includes(k)).length>=Math.min(2,toks.length);};let L=[];
 try{if(AD.k==='t')L=D.sets.filter(x=>VIS(x)&&!x.mine&&hit(x.name+' '+(x.maker||''))).slice(0,3).map(x=>['t:'+x.slug,pile(x),x.name,BDN(x.maker||'')]);
  else if(AD.k==='m'){const ids=(window.FYMLAZY&&FYMLAZY.mids?FYMLAZY.mids():Object.keys(M));for(const id of ids){const r=window.FYMLAZY&&FYMLAZY.mrow?FYMLAZY.mrow(id):M[id];if(r&&!r.hid&&!r.mine&&r.bn!=='Mahjong Studios'&&hit(r.n+' '+(r.bn||''))){L.push(['m:'+id,matTh(id),MN(id),BDN(r.bn||'')]);if(L.length>=3)break;}}}
  else L=Object.keys(R).filter(k=>!R[k].hid&&!R[k].mine&&hit(R[k].n+' '+(R[k].bn||''))).slice(0,3).map(k=>['r:'+k,rackSrc(k),shortR(k),BDN(R[k].bn||'')]);}catch(e){L=[];}
 box.innerHTML=L.length?`<small>Is it one of these? Then no photo is needed.</small>${L.map(([x,img,n,b])=>`<button type="button" class="cqi" data-minesug="${esc(x)}"><img src="${img}" alt=""${x[0]==='r'?' style="object-fit:contain"':''}><span><b>${esc(n)}</b><small>${esc(b)}</small></span><em>${OWN.has(x)?'✓ Mine':'Yes, add it'}</em></button>`).join('')}`:'';}
document.addEventListener('input',e=>{const id=e.target&&e.target.id;if(id==='mname'||id==='mbrand'){clearTimeout(sugg.t);sugg.t=setTimeout(sugg,180);}
 if(e.target&&e.target.dataset&&e.target.dataset.msw!=null&&AD.ms){const i=+e.target.dataset.msw;AD.ms[i]=[e.target.value,AD.ms[i][1]];AD.fix=1;const l=e.target.closest('.mswb');if(l)l.querySelector('i').style.background=e.target.value;}});
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-minesug]');if(!b)return;e.preventDefault();e.stopImmediatePropagation();const x=b.dataset.minesug;
 if(!OWN.has(x)){OWN.tog(x);if(window.ownSync)ownSync(x,true);}trk('own',{x:'sugg:'+x[0]});AD.img=null;AD.ms=null;AD.n='';AD.b='';closeAdd();if(typeof toast==='function')toast('Added to My collection');try{renderAll();}catch(er){}if(window.openColl)openColl(x[0]);},true);
/* My match cards: name a table; "From my collection"; "Complete the table" when 2 of 3 are yours (spec 5) */
function mcOwned(m){const t=OWN.has('t:'+m.t),mt=OWN.has('m:'+m.m)||String(m.m).startsWith('u:'),r=(m.r||[]).length>0&&(m.r||[]).every(k=>OWN.has('r:'+k));return {t,m:mt,r};}
function shopBit(kind,m){try{let o,n;if(kind==='t'){const s_=D.sets.find(x=>x.slug===m.t);o=s_&&T[s_.tile];n=s_&&s_.name;}else if(kind==='m'){o=M[m.m];n=MN(m.m);}else{const k=(m.r||[]).find(x=>!OWN.has('r:'+x));o=R[k];n=k&&shortR(k);}
 if(!o||o.mine)return '';const code=o.pa&&!o.nc?' · code MAHJMATCH':'';return `<span class="mcomp">Complete the table: <b>${esc(n||'')}</b>${o.u&&!o.rt?` <a href="${esc(o.u)}" target="_blank" rel="noopener" data-mcshop="${kind}">Shop ›</a>${code}`:''}</span>`;}catch(e){return '';}}
{const _s=openStars;openStars=function(){_s.apply(this,arguments);try{const L=MCH.get();document.querySelectorAll('#starsov .mcw').forEach(w=>{const b=w.querySelector('[data-mopen]');if(!b||w.querySelector('.mcx'))return;const m=L.find(x=>mkey(x)===b.dataset.mopen);if(!m)return;
  const o=mcOwned(m),n=(o.t?1:0)+(o.m?1:0)+(o.r?1:0),miss=!o.t?'t':!o.m?'m':'r';
  w.insertAdjacentHTML('beforeend',`<div class="mcx">${m.nm?`<b class="mnm">${esc(m.nm)}</b>`:''}${n===3?'<span class="mfrom">From my collection</span>':n===2?shopBit(miss,m):''}<button type="button" class="mname" data-mcname="${esc(mkey(m))}">${m.nm?'Rename':'Name this table'}</button></div>`);});}catch(e){}};}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-mcname]');if(!b)return;e.preventDefault();e.stopImmediatePropagation();const k=b.dataset.mcname,a=MCH.get(),m=a.find(x=>mkey(x)===k);if(!m)return;
 const box=b.parentElement;box.innerHTML=`<input class="mnmi" maxlength="40" placeholder="e.g. Christmas, Tuesday group" value="${esc(m.nm||'')}"><button type="button" class="mname" data-mcsave="${esc(k)}">Save</button>`;const i=box.querySelector('input');i.focus();
 i.addEventListener('keydown',ev=>{if(ev.key==='Enter'){ev.preventDefault();box.querySelector('[data-mcsave]').click();}});},true);
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-mcsave]');if(!b)return;e.preventDefault();e.stopImmediatePropagation();const k=b.dataset.mcsave,a=MCH.get(),m=a.find(x=>mkey(x)===k);if(!m)return;
 const v=(b.parentElement.querySelector('input')||{}).value||'';m.nm=v.trim().slice(0,40)||undefined;MCH.put(a);try{if(ACCT.user)acctSave(true);}catch(x){}trk('own',{x:'tablename'});ACCT.tab='matches';openStars();},true);
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('[data-mcshop]');if(a)trk('own',{x:'complete:'+a.dataset.mcshop});},true);/* events: shop tap from Complete the table (spec 6) */
/* delete my data (spec 7: ready for the store build): collection, photos, hearts and match cards, on this device and in the account */
function delAll(){if(!confirm('Delete everything Find Your Mat-ch keeps for you: your collection and its photos, your hearts and your match cards, on this device and in your account? This can’t be undone.'))return;
 try{indexedDB.deleteDatabase('fym_mine');}catch(e){}Object.keys(MINE.items).forEach(rid=>{try{removeMine(rid);}catch(e){}});
 try{['fym_own_v1','fym_coll_mode','fym_own_only','fym_own_saveask','fym_stars_v1','fym_matches_v1'].forEach(k=>localStorage.removeItem(k));}catch(e){}
 try{OWN.mem=[];STAR.mem=[];MCH.mem=[];}catch(e){}
 let gone=false;const done=()=>{trk('own',{x:'deleteall'+(gone?':acct':'')});alert(gone?'Done. Your account, collection, photos, hearts and match cards are deleted.':'Done. Your collection, photos, hearts and match cards are deleted.');location.reload();};
 /* slice 3 (Apple 5.1.1(v)): the sign-in itself goes too, through app/store/supabase/delete_my_account.sql (deletes only the caller). Until that function exists the call fails quietly and the message does not claim it. */
 try{if(ACCT.user&&ACCT.sb){ACCT.sb.auth.updateUser({data:{fym:{stars:[],matches:[],own:[],cmode:'',deleted:Date.now()}}}).then(()=>ACCT.sb.rpc?ACCT.sb.rpc('delete_my_account').then(r=>{gone=!!(r&&!r.error);}).catch(()=>{}):null).then(()=>ACCT.sb.auth.signOut()).catch(()=>{}).finally(done);return;}}catch(e){}done();}
window.FYMDELALL=delAll;
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-delall]');if(!b)return;e.preventDefault();e.stopImmediatePropagation();delAll();},true);
{const _o=window.openColl;window.openColl=function(t){_o(t);try{const bx=document.querySelector('#starsov .cbox');if(bx&&!bx.querySelector('[data-delall]'))bx.insertAdjacentHTML('beforeend','<p class="cdel"><button type="button" class="alnk" data-delall>Delete my collection, photos and saved data</button></p>');}catch(e){}};}
/* (delete links: collPost above) */
/* the shopping list: the user's own pieces are noted, not linked */
{const _t=shopText;shopText=function(){let t=_t();try{const mine=[];pieces().forEach(id=>{const o=M[id]||R[id]||T[id];if(o&&o.mine){mine.push(o.n);t=t.replace('Link coming soon','In my collection');}});t=t.split(' by My own\n').join(' (my own)\n');t=t.replace(/\n\nAlready in my collection: (.*)$/,(a,l)=>'\n\nAlready in my collection: '+l.split(', ').map(n=>mine.some(m=>m&&n&&m.indexOf(n)===0)?n+' (my own)':n).join(', '));}catch(e){}return t;};}
/* boot: load the user's items, then redraw */
idbAll().then(L=>{(L||[]).sort((a,b)=>(a.at||0)-(b.at||0)).forEach(o=>{try{inject(o);}catch(e){}});MINE.ready=true;if((L||[]).length){try{if(window.__imgsReady)renderAll();}catch(e){}if(window.ownSync)ownSync('',false);}}).catch(()=>{MINE.ready=true;});
})();
/* slice 3: the store app (window.FYM_APP, set by app/store/www/index.html) opens on My collection when you own something (spec 7) */
if(window.FYM_APP){let n=0;const t=setInterval(()=>{n++;try{if(window.__imgsReady&&window.OWN&&window.openColl){clearInterval(t);if(OWN.get().length)openColl();}}catch(e){clearInterval(t);}if(n>60)clearInterval(t);},250);}
