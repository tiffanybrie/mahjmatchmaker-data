import asyncio, json, sys, os
from playwright.async_api import async_playwright
URL=sys.argv[1]; W=int(sys.argv[2]); OUT=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
GOAT='year-of-the-goat'; PQ='www.ohmymahjong.com/pink-quartz-rack-and-pusher-set'
MATS={'anastasia':'www.ohmymahjong.com/anastasia-mat-in-tube','goatmat':'www.ohmymahjong.com/year-of-the-goat-mat'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    res={}
    for tag,m in MATS.items():
      ctx=await b.new_context(viewport={'width':W,'height':844 if W<500 else 900},device_scale_factor=2 if W<500 else 1)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)))
      pg.on('console',lambda c:errs.append('console:'+c.text) if c.type=='error' else None)
      await pg.goto(URL+f'?set={GOAT}',wait_until='load',timeout=120000)
      await pg.wait_for_timeout(12000)
      r={}
      await pg.evaluate(f"""()=>{{if(!S.liked.includes('{m}'))S.liked.push('{m}');S.fav='{m}';S.peek=null;S.rstage=true;S.rch=true;S.mode='table';S.f.r.brand='Oh My Mahjong';renderMats();steps()}}""")
      await pg.wait_for_timeout(1500)
      btn=pg.locator(f'[data-rp="{PQ}"]')
      r['pq_button']=await btn.count()
      if r['pq_button']:
        await btn.first.scroll_into_view_if_needed(); await btn.first.click(); await pg.wait_for_timeout(5000)
      r['rpick']=await pg.evaluate("S.rpick")
      r['tag']=await pg.evaluate(f"""(()=>{{const b=document.querySelector('[data-rx="{PQ}"],[data-rp="{PQ}"]');return b?b.innerText:null}})()""")
      for mode in ['table','close','aerial']:
        await pg.evaluate(f"()=>{{S.mode='{mode}';renderMats();}}"); await pg.wait_for_timeout(5000)
        st=await pg.evaluate("""(()=>{const l=document.querySelector('#s-mats .rkln');const c=document.querySelector('#top-m');const na=c&&c.querySelector('.tvna');
          const ph=c&&c.querySelector('.ph');const n=document.querySelector('#s-mats .rkln .rfitn');let overlap=null;if(ph&&n){const a=ph.getBoundingClientRect(),q=n.getBoundingClientRect();overlap=!(q.top>=a.bottom||q.bottom<=a.top)}
          const tvimg=c&&c.querySelector('img.tvimg');
          return {line:l?l.innerText:null,tvoff:c?c.classList.contains('tvoff'):null,tvna:na?na.innerText:null,noteOverlapsPhoto:overlap,tvimg:!!(tvimg&&tvimg.src.startsWith('blob')||tvimg&&tvimg.naturalWidth>0),sw:document.documentElement.scrollWidth,iw:innerWidth,tvpick:window.TVPICK('year-of-the-goat',S.fav)}})()""")
        r[mode]=st
        el=pg.locator('#s-mats'); await el.screenshot(path=f'{OUT}/{tag}-{mode}-{W}.png')
      # Table view swap sheet: search 'pink quartz', row visible + not grey + tag
      await pg.evaluate("()=>{S.mode='table';S.rpick=[];renderMats();}"); await pg.wait_for_timeout(3000)
      r['sheet']=await pg.evaluate(f"""(()=>{{try{{window.R2OPEN('racks','s-mats')}}catch(e){{return 'ERR '+e}}return 'open'}})()""")
      await pg.wait_for_timeout(1500)
      r['sheet_rows']=await pg.evaluate(f"""(()=>{{const its=[...document.querySelectorAll('#tvgrid .tvit')];const hint=(document.querySelector('#tvhint,.tvhint2,.tvsub')||{{}}).innerText;
        const omm=its.filter(x=>/Oh My Mahjong|Pink Quartz|Hot Pink|Agate/.test(x.innerText));return {{n:its.length,omm:omm.length,offOmm:omm.filter(x=>x.classList.contains('off')).length,sample:omm.slice(0,2).map(x=>x.innerText.replace(/\\n/g,' | '))}}}})()""")
      await pg.screenshot(path=f'{OUT}/{tag}-sheet-{W}.png')
      # pick Pink Quartz in the sheet
      r['sheet_pick']=await pg.evaluate(f"""(()=>{{const its=[...document.querySelectorAll('#tvgrid .tvit')];const i=its.findIndex(x=>/Pink Quartz/.test(x.innerText));if(i<0)return 'not listed';its[i].click();return 'clicked'}})()""")
      await pg.wait_for_timeout(4000)
      r['after_sheet']=await pg.evaluate(f"""(()=>{{const t=document.querySelector('#tvtoast');return {{toast:t?t.innerText:null,pick:window.TVPICK('{GOAT}','{m}'),rpick:S.rpick}}}})()""")
      await pg.screenshot(path=f'{OUT}/{tag}-sheetpick-{W}.png')
      try: await pg.evaluate("()=>{try{window.R2CLOSE&&R2CLOSE()}catch(e){};document.querySelectorAll('[data-tvclose]').forEach(b=>b.click())}")
      except Exception as e: pass
      await pg.wait_for_timeout(1500)
      # card screen
      await pg.evaluate(f"()=>{{S.rpick=['{PQ}'];S.rstage=true;S.rch=false;renderMats();}}"); await pg.wait_for_timeout(2000)
      mk=pg.locator('#s-mats [data-make]')
      if await mk.count():
        await mk.first.scroll_into_view_if_needed(); await mk.first.click(); await pg.wait_for_timeout(6000)
      r['card']=await pg.evaluate(f"""(()=>{{const si=document.querySelector('.si[data-sid="{PQ}"]');return {{made:S.made,si:si?si.innerText:null,itsMatch:/It.s a mat-?ch/i.test(document.body.innerText)}}}})()""")
      si=pg.locator(f'.si[data-sid="{PQ}"]')
      if await si.count():
        await si.first.scroll_into_view_if_needed(); await pg.wait_for_timeout(500)
        await pg.locator('#s-card').screenshot(path=f'{OUT}/{tag}-card-{W}.png')
      r['errs']=errs
      res[tag]=r; await ctx.close()
    print(json.dumps(res,indent=1))
    await b.close()
asyncio.run(main())
