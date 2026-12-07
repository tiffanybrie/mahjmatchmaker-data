# Beaumont OMM Find Your Mat-ch Table-view pictures, Sadie Jane format (Tiffany Dec 6 7:19pm: "With Sadie Jane we setup how OMM social assets
# should go. ... add the 3rd rack for Beaumont which is the OMM clear and do the top 8 OMM mats in my order"). Soulmate = Lily on the table;
# field = her top 8 OMM mats after Lily, in HER album order (config/album-records/beaumont.json her_picks_ok), racks = the three OMM racks
# she named for Beaumont (Tortoise Shell, White Acrylic, Clear Acrylic), two styles per table like the Sadie Jane slides.
import asyncio,base64,io,json
from PIL import Image
from playwright.async_api import async_playwright
R='/home/claude/mahjmatchmaker-data/'; OUT=R+'assets/social/beaumont-launch/fym-table/'
TORT='Oh My Mahjong Tortoise Shell'; WHITE='Oh My Mahjong White Acrylic'; CLEAR='Clear Acrylic Rack & Pushers Set'
PAIRS=[(TORT,WHITE),(TORT,CLEAR),(WHITE,CLEAR)]
ORDER=json.load(open(R+'config/album-records/beaumont.json'))['her_picks_ok']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    pg=await (await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)).new_page()
    await pg.goto('file:///home/claude/fymws/r2f/index.html');await pg.wait_for_timeout(6000)
    omm=await pg.evaluate("(names)=>names.map(n=>{const h=Object.entries(D.mats).filter(([k,v])=>v.bn==='Oh My Mahjong'&&!v.hid&&v.n.toLowerCase()===n.toLowerCase()&&D.tv.cls[k]!=='C');return h.length?[n,h[0][0]]:null}).filter(Boolean)",ORDER)
    assert omm[0][0]=='Lily', omm[:2]
    T=[('lily',omm[0][1],(TORT,WHITE))]+[(n.lower().replace(' ','-'),k,PAIRS[i%3]) for i,(n,k) in enumerate(omm[1:9])]
    print('her order, OMM:',[t[0] for t in T])
    json.dump([[t[0],t[1]] for t in T],open(OUT+'omm-order.json','w'))
    for n,k,rs in T:
      r=[ (await pg.evaluate("(n)=>Object.entries(D.racks).filter(([k,v])=>v.n===n).map(x=>x[0])",rn)) for rn in rs]; assert all(len(x)==1 for x in r),(rs,r); r=[x[0] for x in r]
      await pg.evaluate("""([k,r])=>{try{TOUR.on=false}catch(e){};S.set=D.sets.findIndex(x=>x.slug==='beaumont');S.tilesOpen=false;S.mode='table';S.fav=k;S.rstage=true;S.rpick=r;S.mfront=k;S.mfset=S.set;S.peek=null;delete S.seen[k];renderAll();}""",[k,r])
      await pg.wait_for_timeout(7000)
      x=await pg.evaluate("()=>{const c=document.querySelector('#s-mats .scard[id^=top-]');const x=window.R2CTX(c);const i=c.querySelector('img.tvimg');return [c.dataset.id,x.rack,x.rack2,i.naturalWidth]}")
      assert x[0]==k and x[1]==r[0] and x[2]==r[1], (n,x,r)
      u=await pg.evaluate("""async()=>{const i=document.querySelector('#s-mats .scard[id^=top-] img.tvimg');if(i.src.startsWith('data:'))return i.src;const bl=await (await fetch(i.src)).blob();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(bl)})}""")
      im=Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[1]))).convert('RGB'); im.save(OUT+f'beaumont-omm-{n}.jpg',quality=92); print(n,im.size,rs)
    await b.close()
asyncio.run(main())
