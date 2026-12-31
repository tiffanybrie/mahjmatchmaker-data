// ---------- accounts: tap "Mine", up close
const GR='#2b8071';
scene(5.1,d=>{const y=year(d,'NOVEMBER + DECEMBER',.86,.89);const ph=el(d,'','left:93px;top:560px;width:894px;height:1799px;transform-origin:0 0;filter:drop-shadow(0 24px 40px rgba(20,30,70,.22))');const k=894/1328,w=1170*k,pt=w/390;img(ph,'phone.png','left:0;top:0;width:894px');
 const sc=el(ph,'',`left:${79*k}px;top:${232*k}px;width:${w}px;height:${2370*k}px;overflow:hidden;background:#fff`);img(sc,SEQ['anders-ruff-brownstone-bloom'][0],`left:0;top:0;width:${w}px`);
 const L=['ac-g0','ac-g1','ac-c0'].map(n=>{const e=el(sc,'','inset:0;background:#fff');img(e,n+'.jpg',`left:0;top:0;width:${w}px`);return e});
 const dim=el(sc,'',`left:${15.5*pt}px;top:${132.8*pt}px;width:${56*pt}px;height:${27*pt}px;border-radius:${14*pt}px;box-shadow:0 0 0 3000px rgba(24,36,66,.5)`);
 const rg=el(sc,'',`left:${15.5*pt}px;top:${132.8*pt}px;width:${56*pt}px;height:${27*pt}px;border-radius:${14*pt}px;border:4px solid ${GR}`);
 const tap=el(sc,'',`left:${42*pt-34}px;top:${146.3*pt-34}px;width:68px;height:68px;border-radius:50%;background:rgba(214,96,140,.35);border:4px solid #d6608c`);
 const pl=el(d,'pl','left:80px;top:478px;width:920px;height:196px;border-radius:46px');
 const h=el(d,'h','top:474px;font-size:66px;line-height:84px','Then we added <span class=r>accounts</span>');el(h,'','left:0;width:1080px;top:84px;font:52px/66px F;color:#1d4584','so you can save what you own');
 d.appendChild(d.querySelector('.chip'));return{y,ph,L,dim,rg,tap,pl,h,w,pt,k}},
 (o,t,L)=>{o.y(t,L);T(o.h,`translateY(${18*eio((t-.95)/.6)*(1-eio((t-3.15)/.55))}px) scale(${.9+.1*eb(t/.3)})`);o.h.style.transformOrigin='50% 40%';
  const z=eio((t-.95)/.75)*(1-eio((t-3.15)/.6)),s0=1.0356,s=s0+z*(2.75-s0),ox=(1-s0)*447,px=(79*o.k+76*o.pt),py=(232*o.k+205*o.pt);
  const X=(1-z)*ox+z*(540-93-px*s),Y=(1-z)*114+z*(1165-560-py*s);T(o.ph,`translate(${X}px,${Y+.0*t}px) scale(${s+.010*t*z+.0022*t})`);
  const pq=eo((t-.95)/.3)*(1-eo((t-3.45)/.25));O(o.pl,pq);T(o.pl,`scale(${.94+.06*pq})`);
  o.L.forEach((e,i)=>{const at=[0,2.12,3.62][i];e.style.display=t>=at?'':'none';if(i!=1)T(e,`translateX(${o.w*(1-eio((t-at)/.3))}px)`)});
  const sp=eo((t-1.5)/.25)*(1-eo((t-2.95)/.25));O(o.dim,sp);o.dim.style.display=sp>0?'':'none';
  const r=(t-2.12)/.6;o.rg.style.display=r>0&&r<1?'':'none';O(o.rg,1-r);T(o.rg,`scale(${1+.9*eo(r)})`);
  const v=t-2.08;o.tap.style.display=v>-.3&&v<.3?'':'none';O(o.tap,v<0?cl((v+.3)/.1):1-v/.3);T(o.tap,`scale(${v<0?1.4-.4*cl((v+.3)/.28):1+.9*eo(v/.3)})`)});
// ---------- mock-ups: your own tiles, mat + racks become a match card
scene(4.3,d=>{const y=year(d,'NOVEMBER + DECEMBER',.89,.92);const h=el(d,'h','top:474px;font-size:66px;line-height:84px','And quickly make <span class=r>mock-ups</span>');el(h,'','left:0;width:1080px;top:84px;font:52px/66px F;color:#1d4584','from your own personal collection');
 const mine=(e,x)=>el(e,'',`left:${x}px;top:-26px;width:190px;height:64px;border-radius:40px;background:${GR};color:#fff;text-align:center;font:600 34px/62px Poppins;box-shadow:0 6px 16px rgba(20,30,70,.25)`,'✓ Mine');
 const A=el(d,'','left:90px;top:760px;width:410px;height:410px');img(A,'mk-tiles.jpg','left:0;top:0;width:410px;height:410px;border-radius:50%;border:9px solid #fff;box-shadow:0 14px 34px rgba(20,30,70,.3)');mine(A,110);
 const B=el(d,'','left:540px;top:760px;width:450px;height:450px');img(B,'mk-mat.jpg','left:0;top:0;width:450px;height:450px;border-radius:14px;box-shadow:0 14px 34px rgba(20,30,70,.3)');mine(B,130);
 const C=el(d,'','left:120px;top:1370px;width:840px;height:126px');img(C,'mk-rack.jpg','left:0;top:0;width:840px;height:126px;border-radius:14px;box-shadow:0 14px 34px rgba(20,30,70,.3)');mine(C,325);
 const K=img(d,'mk-card.jpg','left:154px;top:660px;width:772px;height:965px;border-radius:30px;box-shadow:0 22px 60px rgba(15,25,60,.4)');return{y,h,P:[A,B,C],K}},
 (o,t,L)=>{o.y(t,L);T(o.h,`scale(${.9+.1*eb(t/.3)})`);const TO=[[245,177],[-225,157],[0,-291]];o.P.forEach((e,i)=>{const u=(t-.1-.14*i)/.4,q=eio((t-1.35)/.42);O(e,cl(u*4)*(1-cl((q-.82)/.18)));e.style.display=q<1?'':'none';T(e,`translate(${TO[i][0]*q}px,${TO[i][1]*q+6*Math.sin(t*3+i)*(1-q)}px) scale(${eb(u)*(1-.55*q)}) rotate(${(i-1)*8*q}deg)`)});
  const v=t-1.68;O(o.K,cl(v/.08));T(o.K,`scale(${v<0?.4:.4+.6*eb(v/.45)+.008*v}) rotate(${(1-eo(v/.5))*-5}deg)`)});
// ---------- Brand Watch: said first, then shown, one thing at a time
const BWP=[['New drops','#d6608c',['Mah Jongg Maven','Noli June']],['Restocks','#2f6fc4',['Anders Ruff','Bespoke Mahjong']],['Sales','#e0463f',['Brewtifully','Let’s Be Besties']],['Coming soon','#2b8071',['Virora Mahjong','Anders Ruff']]],BT=1.95,BD=1.62;
scene(BT+BD*4,d=>{const y=year(d,'NOVEMBER + DECEMBER',.92,.965);
 const a=el(d,'','inset:0');const h1=el(a,'h','top:640px;font-size:92px;line-height:100px','We launched');const h2=el(a,'h r','top:738px;font-size:158px;line-height:176px;color:#d6608c;position:absolute!important','Brand Watch');const h3=el(a,'','left:0;width:1080px;top:948px;text-align:center;font:60px/76px F;color:#1d4584;white-space:nowrap','The latest from<br>45+ mahjong brands');
 const live=(p,x,y,s)=>{const e=el(p,'',`left:${x}px;top:${y}px;width:560px;height:96px;border-radius:60px;background:#1d4584;transform:scale(${s})`);const dt=el(e,'','left:44px;top:35px;width:26px;height:26px;border-radius:50%;background:#7fe0b0');el(e,'','left:88px;top:0;width:450px;font:600 42px/94px Poppins;color:#fff;white-space:nowrap','Updated every day');return{e,dt}};const lv=live(a,260,1144,1);
 const b=el(d,'','inset:0');const hh=el(b,'h','top:474px;font-size:66px;line-height:84px','<span class=r>Brand Watch</span>, updated every day');const wd=el(b,'','left:50px;top:586px;width:980px;height:1040px;background:#fff;border-radius:40px;box-shadow:0 18px 50px rgba(15,25,60,.30);overflow:hidden');
 const bar=el(wd,'','left:0;top:0;width:980px;height:84px;background:#eef2f8');['#e5534b','#f4cd4b','#57b06f'].forEach((c,i)=>el(bar,'',`left:${32+i*38}px;top:30px;width:24px;height:24px;border-radius:50%;background:${c}`));el(bar,'','left:170px;top:14px;width:770px;height:56px;border-radius:30px;background:#fff;text-align:center;font:500 34px/54px Poppins;color:#1d4584','mahjmatchmaker.com/brand-watch');
 const G=BWP.map(([n,c,br],i)=>{const g=el(wd,'','left:0;top:84px;width:980px;height:956px;background:#fff');el(g,'',`left:0;width:980px;top:26px;text-align:center;font:104px/130px C;color:${c};white-space:nowrap`,n);const I=[0,1].map(j=>{const f=el(g,'',`left:${40+j*460}px;top:186px;width:440px;height:640px;border-radius:26px;overflow:hidden;box-shadow:0 8px 24px rgba(20,30,70,.2)`);const m=img(f,`bw-${i*2+j}.jpg`,'left:0;top:0;width:440px;height:640px;object-fit:cover');el(g,'',`left:${40+j*460}px;top:844px;width:440px;text-align:center;font:600 37px/60px Poppins;color:#1d4584;white-space:nowrap`,br[j]);return m});return{g,I}});return{y,a,h1,h2,h3,lv,b,hh,wd,G}},
 (o,t,L)=>{o.y(t,L);const q=eio((t-BT+.12)/.3),up=(e,at,s=1)=>{const u=(t-at)/.4;O(e,cl(u*3));T(e,`translateY(${40*(1-eo(u))}px) scale(${1+.008*t})`)};up(o.h1,.02);O(o.h2,cl((t-.2)/.08));T(o.h2,`scale(${.6+.4*eb((t-.2)/.42)+.01*t})`);up(o.h3,.5);O(o.lv.e,cl((t-.85)/.08));T(o.lv.e,`scale(${.5+.5*eb((t-.85)/.4)})`);T(o.lv.dt,`scale(${1+.28*Math.sin(t*7)})`);
  T(o.a,`translateY(${-160*q}px)`);O(o.a,1-q);o.a.style.display=q<1?'':'none';const w=eo((t-BT)/.5);o.b.style.display=t>=BT-.02?'':'none';O(o.hh,cl((t-BT)/.2));T(o.hh,`scale(${.9+.1*eb((t-BT)/.3)})`);T(o.wd,`translateY(${(1-w)*1100}px)`);
  o.G.forEach(({g,I},i)=>{const at=BT+BD*i,v=t-at,x=i?1-eio((v+.16)/.34):0;g.style.display=i==0||v>-.17?'':'none';T(g,`translateX(${980*x}px)`);I.forEach((m,j)=>T(m,`scale(${1.02+.035*Math.max(v+.2,0)})`))})});
