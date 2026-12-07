# Beaumont FYM reel raws (Deco Indigo v2 format, Dec 6 2026). One rack style x4 per table (asserted).
# App copy: git fetch --depth 1 --filter=blob:none origin fym-site-preview; git show FETCH_HEAD:site-app/<live folder>/index.html > /home/claude/fymws/r2f/index.html
# Racks are named as in config/mat-rack-memory.json (her Dec 1 rack notes) and resolved to app keys by name.
import asyncio,base64,sys,json
from playwright.async_api import async_playwright
SET='beaumont'; O='www.ohmymahjong.com/'
OUT='/home/claude/mahjmatchmaker-data/assets/social/beaumont-launch/fym-phones/raw/'
LILY=O+'lily-mat-in-tube'; HAW=O+'hawthorne-mat-in-tube'; PAL=O+'palomino-mat-in-tube'
RN={'DB':'Bird & Bamboo Dark Blue','OAK':'Peace Love Mahjong Oak','BURL':'Peace Love Mahjong Acrylic Burlwood','PINK':'Peace Love Mahjong Pink',
    'AVO':'Bird & Bamboo Avocado','NAVY':'Mahjong Register Admiral Navy','BASIL':'Bird & Bamboo Basil','MFI':'My Fair Mahjong Indigo Blue',
    'TORT':'Oh My Mahjong Tortoise Shell','HOTP':'Oh My Mahjong Hot Pink','LIME':'Bird & Bamboo Lime Green','MACP':'My Fair Mahjong Macaron Pink','LPINK':'Peace Love Mahjong Light Pink','KELLY':'Bird & Bamboo Kelly Green','MACB':'My Fair Mahjong Macaron Blue','CHART':'Peace Love Mahjong Chartreuse','WHITE':'Oh My Mahjong White Acrylic','BBC':'Bird & Bamboo Cornflower Blue','CORN':'Miss Mahjong Cornflower Blue Scalloped'}
# Dec 6 7:15pm (Tiffany: 'you went rogue and just picked mats... I pick an order for a reason'): the hook = HER album order
# (config/album-records/beaumont.json her_picks_ok, first 9), each with the FIRST rack from her Dec 1 rack notes (config/mat-rack-memory.json).
SHOTS=[('lily',LILY,'DB','table'),('elysium',O+'elysium-mat-in-tube','HOTP','table'),('palomino',PAL,'BURL','table'),
('larkspur',O+'larkspur-mat-in-tube','LIME','table'),('jade',O+'jade-mat-in-tube','MACP','table'),('serendipity',O+'serendipity-mat-in-tube','LPINK','table'),
('birdie-green','alb:coquette:Birdie Green','KELLY','table'),('isla',O+'isla-mat-in-tube','MACB','table'),('hampton',O+'hampton-mat-in-tube','CHART','table'),
('view-close',LILY,'DB','close'),('view-aerial',LILY,'DB','aerial'),
('rack-tort',LILY,'TORT','table'),('rack-white',LILY,'WHITE','table'),('rack-corn',LILY,'CORN','table')]
CARDS=[('card-0',LILY,['DB'],'phone|sticker'),('card-1',LILY,['DB'],'tri'),('card-2',HAW,['OAK'],'tri'),('card-3',LILY,['DB'],'table@aerial')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
    pg=await ctx.new_page(); ctx.on('page',lambda np: asyncio.ensure_future(np.close()) if np!=pg else None)
    await pg.goto('file:///home/claude/fymws/r2f/index.html');await pg.wait_for_timeout(6000)
    await pg.add_style_tag(content='.swh,.r2swh,#coach,#tourq,.tourq,.ver{display:none!important}.r2dot{animation:none!important}')
    await pg.evaluate("()=>{sessionStorage.setItem('r2swh','1')}")
    RK=await pg.evaluate("(RN)=>{const o={};for(const [a,n] of Object.entries(RN)){const h=Object.entries(D.racks).filter(([k,v])=>v.n===n);o[a]=h.map(x=>x[0])}return o}",RN)
    bad={a:v for a,v in RK.items() if len(v)!=1}
    if bad:
      near=await pg.evaluate("(RN)=>Object.entries(D.racks).map(([k,v])=>v.n).filter(n=>/Dark Blue|Burl|Avocado|Admiral|Basil|Indigo Blue|Cornflower|Love Mahjong Pink/.test(n))",RN)
      print('RACK NAMES NOT 1:1',bad,near); sys.exit(1)
    RK={a:v[0] for a,v in RK.items()}
    miss=await pg.evaluate("(ks)=>ks.filter(k=>!D.mats[k]||D.mats[k].hid)",list({s[1] for s in SHOTS}))
    assert not miss, miss
    for n,k,r,mode in SHOTS:
      await pg.evaluate("""([k,r,m,s])=>{try{TOUR.on=false}catch(e){};S.set=D.sets.findIndex(x=>x.slug===s);S.tilesOpen=false;S.mode=m;S.fav=k;S.rstage=true;S.rpick=[r];S.mfront=k;S.mfset=S.set;S.peek=null;delete S.seen[k];renderAll();}""",[k,RK[r],mode,SET])
      await pg.wait_for_timeout(4500)
      await pg.evaluate("(m)=>{const c=document.querySelector('#s-mats .scard[id^=top-]');let y=c.getBoundingClientRect().top+scrollY-78;if(m==='close'){const t=[...document.querySelectorAll('#s-mats *')].filter(e=>/Beaumont tiles/.test(e.textContent)&&e.children.length<4&&e.getBoundingClientRect().height>0).pop();if(t){let el=t;while(el&&el.getBoundingClientRect().height<120)el=el.parentElement;y=el.getBoundingClientRect().top+scrollY-92;}else{y=c.getBoundingClientRect().top+scrollY-78-150;}}window.scrollTo(0,y)}",mode)
      await pg.wait_for_timeout(3500)
      x=await pg.evaluate("()=>{const c=document.querySelector('#s-mats .scard[id^=top-]');const x=window.R2CTX(c);return [c.dataset.id,x.rack,x.rack2,S.mode]}")
      assert not x[2], f'MIXED RACKS {n} {x}'
      assert x[1]==RK[r], f'WRONG RACK {n} {x}'
      await pg.screenshot(path=OUT+f'{n}.png'); print(n,x[0][:50],x[1][-24:],x[3])
    for n,k,r,md in CARDS:
      await pg.evaluate("""([k,r,md,s])=>{S.set=D.sets.findIndex(x=>x.slug===s);S.fav=k;S.rpick=r;S.fmt=md.includes('|')?md.split('|')[1]:'story';S.mode=md.includes('@')?md.split('@')[1]:'table';S.view=md.split('|')[0].split('@')[0];S.made=true;renderCard();}""",[k,[RK[a] for a in r],md,SET])
      await pg.wait_for_timeout(8000)
      u=await pg.evaluate("()=>cardURL")
      open(OUT+f'{n}.png','wb').write(base64.b64decode(u.split(',',1)[1])); print(n,len(u))
    await pg.evaluate("""([k,r,s])=>{try{localStorage.clear()}catch(e){};S.set=D.sets.findIndex(x=>x.slug===s);S.fav=k;S.rpick=[r];S.fmt='story';S.mode='table';S.view='tri';S.made=true;renderAll();}""",[LILY,RK['DB'],SET])
    await pg.wait_for_timeout(7000)
    await pg.evaluate("()=>{document.querySelectorAll('.shop .si.done').forEach(e=>e.classList.remove('done'));const h=document.querySelector('.shop h3');window.scrollTo(0,h.getBoundingClientRect().top+scrollY-90)}")
    await pg.wait_for_timeout(2500)
    SC="()=>{const h=document.querySelector('.shop h3');window.scrollTo(0,h.getBoundingClientRect().top+scrollY-90)}"   # re-scroll: the page shifts as pictures load
    await pg.evaluate(SC); await pg.wait_for_timeout(800); await pg.screenshot(path=OUT+'shop-0.png')
    nn=await pg.evaluate("()=>document.querySelectorAll('.shop .si a.go').length")
    for i in range(nn):
      await pg.evaluate("(i)=>document.querySelectorAll('.shop .si a.go')[i].click()",i); await pg.wait_for_timeout(1200)
      await pg.evaluate(SC); await pg.wait_for_timeout(400); await pg.screenshot(path=OUT+f'shop-{i+1}.png')
    print('shop rows',nn)
    await b.close()
if sys.argv[1:]==['shop']: SHOTS=[]; CARDS=[]
elif len(sys.argv)>1: SHOTS=[x for x in SHOTS if x[0] in sys.argv[1:]]; CARDS=[]
asyncio.run(main())
