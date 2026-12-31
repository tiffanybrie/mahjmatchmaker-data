import asyncio,sys
sys.path.insert(0,'/home/claude/hqsplit')
from aud_lib import frame,HELP
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox']); ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
    pg=await ctx.new_page(); await pg.goto('https://www.mahjmatchmaker.com/find-your-match?set=oasis',wait_until='domcontentloaded'); fr=await frame(pg); await pg.wait_for_timeout(6000); await fr.evaluate(HELP); await fr.evaluate("__clk('No thanks')"); await pg.wait_for_timeout(2500)
    await pg.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
    fe=await fr.frame_element(); await fe.screenshot(path='/home/claude/oasis1/fym/s00.png')
    async def tapq(js):
        pos=await fr.evaluate(js)
        if not pos: print('NF',js[:60]); return
        bb=await fe.bounding_box(); await pg.touchscreen.tap(bb['x']+pos[0],bb['y']+pos[1]); await pg.wait_for_timeout(2500)
    await tapq("(()=>{const e=[...document.querySelectorAll('button')].filter(__vis).find(b=>__lab(b)==='Mat');if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    inp=fr.locator('input[placeholder*="Search mats"]').last; await inp.fill('Starling'); await pg.wait_for_timeout(2500)
    await fr.evaluate("(()=>{const e=[...document.querySelectorAll('img')].filter(__vis).filter(i=>/starling/i.test((i.alt||'')+(i.src||''))).pop()||[...document.querySelectorAll('*')].filter(x=>__vis(x)&&x.children.length<6&&/^Starling/.test((x.innerText||'').trim())).pop();if(e)e.scrollIntoView({block:'center'});})()"); await pg.wait_for_timeout(1200)
    await tapq("(()=>{const e=[...document.querySelectorAll('img')].filter(__vis).filter(i=>/starling/i.test((i.alt||'')+(i.src||''))).pop()||[...document.querySelectorAll('*')].filter(x=>__vis(x)&&x.children.length<6&&/^Starling/.test((x.innerText||'').trim())).pop();if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await pg.wait_for_timeout(1500); await fe.screenshot(path='/home/claude/oasis1/fym/s01a.png'); await tapq("(()=>{const e=[...document.querySelectorAll('button')].filter(__vis).filter(b=>/^(×|✕|Close)$/.test(__lab(b))||/close/i.test(b.getAttribute('aria-label')||'')).pop();if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()"); await pg.wait_for_timeout(800)
    await fe.screenshot(path='/home/claude/oasis1/fym/s01.png')

    # racks: Pink Quartz
    await tapq("(()=>{const e=[...document.querySelectorAll('button')].filter(__vis).find(b=>__lab(b)==='Racks');if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    try:
        inp=fr.locator('input[placeholder*="Search racks"]').last; await inp.fill('Pink Quartz',timeout=5000); await pg.wait_for_timeout(2500)
        J="(()=>{const e=[...document.querySelectorAll('*')].filter(x=>__vis(x)&&x.children.length<8&&/Pink Quartz/.test(x.innerText||'')&&!/Showing results|Tiles|Any price/.test(x.innerText||'')).pop();if(!e)return null;%s})()"
        await fr.evaluate(J%"e.scrollIntoView({block:'center'});return 1"); await pg.wait_for_timeout(1200)
        await tapq(J%"const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]")
    except Exception as ex: print('rack step failed',str(ex)[:120])
    await fe.screenshot(path='/home/claude/oasis1/fym/s02a.png')
    await tapq("(()=>{const e=[...document.querySelectorAll('button')].filter(__vis).filter(b=>/^(×|✕|Close)$/.test(__lab(b))||/close/i.test(b.getAttribute('aria-label')||'')).pop();if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await fr.evaluate("(()=>{const b=[...document.querySelectorAll('button')].filter(__vis).find(b=>__lab(b)==='−'||__lab(b)==='-');if(!b)return;let c=b;for(let i=0;i<8&&c.parentElement;i++){c=c.parentElement;if(c.getBoundingClientRect().height>380)break}c.style.scrollMarginTop='58px';c.scrollIntoView({block:'start'});})()"); await pg.wait_for_timeout(1500)
    await fe.screenshot(path='/home/claude/oasis1/fym/s03.png')

asyncio.run(main())
