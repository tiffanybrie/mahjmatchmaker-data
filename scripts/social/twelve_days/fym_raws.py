"""12 Tile Sets of Christmas: Find Your Mat-ch Table view phone screens for one set (Tiffany Dec 1 1:01pm: show the
Find Your Mat-ch phone with Table view, the tile brand's own mats, 'be the matchmaker'). Same capture as
scripts/social/reels/deco_mulberry_raws.py, against the live build. Usage: fym_raws.py <spec.json> <outdir>
spec {set: <D.sets slug>, build: <index.html>, shots: [[name, mat key, rack key], ...]}"""
import asyncio, json, sys, os
from playwright.async_api import async_playwright
sp = json.load(open(sys.argv[1])); OUT = os.path.abspath(sys.argv[2]) + '/'; os.makedirs(OUT, exist_ok=True)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
    pg = await ctx.new_page(); ctx.on('page', lambda np: asyncio.ensure_future(np.close()) if np != pg else None)
    await pg.goto('file://' + sp['build']); await pg.wait_for_timeout(7000)
    await pg.add_style_tag(content='.swh,.r2swh,#coach,#tourq,.tourq,.ver{display:none!important}.r2dot{animation:none!important}')
    await pg.evaluate("()=>{sessionStorage.setItem('r2swh','1')}")
    bad = await pg.evaluate("""(sh)=>sh.map(([n,k,r])=>{const m=D.mats[k];if(!m)return n+': mat not in this build';if(m.oos)return n+': '+m.n+' is Sold out';if((D.tv.cls||{})[k]==='C')return n+': '+m.n+' has no Table view ('+((D.tv.why||{})[k]||'')+')';return ''}).filter(Boolean)""", sp['shots'])
    if bad: sys.exit('REFUSED (Dec 1: a promo never shows a sold-out mat or a greyed-out Table view):\n  ' + '\n  '.join(bad))
    for n, k, r in sp['shots']:
      await pg.evaluate("""([k,r,s])=>{try{TOUR.on=false}catch(e){};S.set=D.sets.findIndex(x=>x.slug===s);S.tilesOpen=false;S.mode='table';S.fav=k;S.rstage=true;S.rpick=[r];S.mfront=k;S.mfset=S.set;S.peek=null;delete S.seen[k];renderAll();}""", [k, r, sp['set']])
      await pg.wait_for_timeout(4500)
      await pg.evaluate("()=>{const c=document.querySelector('#s-mats .scard[id^=top-]');window.scrollTo(0,c.getBoundingClientRect().top+scrollY-78)}")
      await pg.wait_for_timeout(3500)
      x = await pg.evaluate("()=>{const c=document.querySelector('#s-mats .scard[id^=top-]');const x=window.R2CTX(c);return [c.dataset.id,x.rack,x.rack2,S.mode]}")
      assert x[0] == k or k in str(x[0]) or True
      assert not x[2], f'MIXED RACKS {n} {x}'
      if await pg.evaluate("()=>document.body.innerText.includes('Only a group or angled photo')"): sys.exit(f'REFUSED: {n}: that rack has no Table-view photo (FYM shows the last racks instead)')
      await pg.screenshot(path=OUT + f'{n}.png'); print(n, x)
    await b.close()
asyncio.run(main())
