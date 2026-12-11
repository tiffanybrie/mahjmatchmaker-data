import asyncio, json
from playwright.async_api import async_playwright
JS="""(()=>{const out={};const sets=D.sets.map((s,i)=>i).filter(i=>D.sets[i].m.length).slice(0,40);
for(const i of sets){S.set=i;const s=D.sets[i];const mats=s.m.slice(0,2).map(x=>x[0]).filter(k=>M[k]);
 for(const m of mats){S.fav=m;S.rpick=[];S.rstage=false;let d=[];try{d=rackDeck().slice(0,12)}catch(e){d=['ERR']}
  out[s.slug+'|'+m]={d,p:window.TVPICK(s.slug,m),short:(T[s.tile]||{}).tw>.95}}}
return out})()"""
async def run(u):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844}); await pg.goto(u,timeout=120000); await pg.wait_for_timeout(12000)
    r=await pg.evaluate(JS); await b.close(); return r
async def main():
  a=await run('http://localhost:8791/live19.html'); c=await run('http://localhost:8791/b20.html')
  diff=[k for k in a if a[k]!=c.get(k)]
  print(len(a),'pairs;',len(diff),'differ;',sum(1 for k in a if a[k]['short']),'with large tiles')
  for k in diff[:10]: print(k,a[k]['short'],'\n 19',a[k]['d'][:5],a[k]['p'],'\n 20',c[k]['d'][:5],c[k]['p'])
asyncio.run(main())
