import asyncio, json, sys
from playwright.async_api import async_playwright
PAGE=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 390
GOAT='year-of-the-goat'; PQ='www.ohmymahjong.com/pink-quartz-rack-and-pusher-set'
MATS=['www.ohmymahjong.com/anastasia-mat-in-tube','www.ohmymahjong.com/year-of-the-goat-mat']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':W,'height':844 if W<500 else 900})
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(f'http://localhost:8791/{PAGE}?set={GOAT}',wait_until='load',timeout=120000)
    await pg.wait_for_timeout(12000)
    out={}
    out['ver']=await pg.evaluate("document.body.innerText.match(/Find Your Mat-ch 1\\.25\\.\\d+/)?.[0]")
    out['set']=await pg.evaluate("set()&&set().slug")
    out['TVROK_PQ']=await pg.evaluate(f"window.TVROK('{PQ}','{GOAT}')")
    out['TVRWHY_PQ']=await pg.evaluate(f"window.TVRWHY('{PQ}','{GOAT}')")
    for m in MATS:
      r=await pg.evaluate(f"""(()=>{{S.liked=[...new Set([...(S.liked||[]),'{m}'])];S.fav='{m}';S.peek='{m}';S.rstage=true;
        let deck=[];try{{deck=rackDeck()}}catch(e){{deck=['ERR '+e]}}
        const inDeck=deck.includes('{PQ}'),pos=deck.indexOf('{PQ}');
        S.rpick=['{PQ}'];S.made=false;
        const pick=window.TVPICK('{GOAT}','{m}');
        let note='';try{{note=RNOTE('{PQ}')}}catch(e){{note='ERR '+e}}
        return {{deckLen:deck.length,inDeck,pos,first:deck.slice(0,3),tvpick:pick,note}}}})()""")
      out[m]=r
    # auto-pick without a user pick prefers a fitting rack
    out['autopick']=await pg.evaluate(f"""(()=>{{S.rpick=[];S.rstage=false;const k=window.TVPICK('{GOAT}','{MATS[0]}');return [k,R[k]&&R[k].n,R[k]&&R[k].len]}})()""")
    out['errs']=errs
    print(json.dumps(out,indent=1))
    await b.close()
asyncio.run(main())
