# Clean Find Your Mat-ch Table-view pictures of Beaumont (no app buttons) for the 'other eligible mat-ches' profile slide. Dec 6 2026.
# Saves the app's own table image (img.tvimg) at full size. One rack style x4 (asserted). Racks from her Dec 1 rack notes.
import asyncio,base64,io
from PIL import Image
from playwright.async_api import async_playwright
OUT='/home/claude/mahjmatchmaker-data/assets/social/beaumont-launch/fym-table/'
OAK='Peace Love Mahjong Oak'; BURL='Peace Love Mahjong Acrylic Burlwood'; PINK='Peace Love Mahjong Pink'
T=[('hawthorne','www.ohmymahjong.com/hawthorne-mat-in-tube',OAK),('palomino','www.ohmymahjong.com/palomino-mat-in-tube',BURL),
('heron-landing','www.mahjong-moxie.com/heron-landing-mat',OAK),('peacock-garden','brittmillsdesign.com/peacock-garden-neoprene-mahjong-mat-arriving-late-october','Mahjong Register Admiral Navy')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    pg=await (await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)).new_page()
    await pg.goto('file:///home/claude/fymws/r2f/index.html');await pg.wait_for_timeout(6000)
    for n,k,rn in T:
      r=await pg.evaluate("(n)=>Object.entries(D.racks).filter(([k,v])=>v.n===n).map(x=>x[0])",rn); assert len(r)==1,(rn,r)
      await pg.evaluate("""([k,r])=>{try{TOUR.on=false}catch(e){};S.set=D.sets.findIndex(x=>x.slug==='beaumont');S.tilesOpen=false;S.mode='table';S.fav=k;S.rstage=true;S.rpick=[r];S.mfront=k;S.mfset=S.set;S.peek=null;delete S.seen[k];renderAll();}""",[k,r[0]])
      await pg.wait_for_timeout(7000)
      x=await pg.evaluate("()=>{const c=document.querySelector('#s-mats .scard[id^=top-]');const x=window.R2CTX(c);const i=c.querySelector('img.tvimg');return [c.dataset.id,x.rack,x.rack2,i.src.slice(0,30),i.naturalWidth,i.naturalHeight]}")
      assert x[0]==k and x[1]==r[0] and not x[2], x
      u=await pg.evaluate("""async()=>{const i=document.querySelector('#s-mats .scard[id^=top-] img.tvimg');if(i.src.startsWith('data:'))return i.src;const bl=await (await fetch(i.src)).blob();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(bl)})}""")
      im=Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[1]))).convert('RGB'); im.save(OUT+f'beaumont-table-{n}.jpg',quality=92); print(n,im.size,x[3])
    await b.close()
asyncio.run(main())
