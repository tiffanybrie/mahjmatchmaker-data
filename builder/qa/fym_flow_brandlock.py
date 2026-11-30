import base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8799/fym-v124-8/index.html#notour');pg.wait_for_function('window.__imgsReady===true',timeout=120000)
    # generic pick sanity (no lock)
    r=pg.evaluate("""()=>{S.blk='';const ms=Object.keys(M).filter(k=>!M[k].hid&&M[k].ms).slice(0,400).filter((k,i)=>i%40==0);const c={};const ex=[];for(const m of ms){for(const s of D.sets.filter(VIS).slice(0,60).filter((x,i)=>i%15==0)){const k=TVPICK(s.slug,m);c[R[k]?R[k].n:k]=(c[R[k]?R[k].n:k]||0)+1;if(ex.length<12)ex.push([M[m].n,s.name,R[k]&&R[k].n])}}return [c,ex]}""")
    print(sorted(r[0].items(),key=lambda x:-x[1])[:15]);[print(x) for x in r[1]]
    pg.evaluate("()=>{S.door='mat';S.blk='';renderAll()}")
    pg.select_option('#mbr','Oh My Mahjong');pg.wait_for_timeout(800)
    print(pg.evaluate("()=>[...document.querySelectorAll('#mdgrid [data-dmat] span')].slice(0,8).map(x=>x.textContent)"))
    print('lockbar under menu',pg.locator('#s-tiles .blkb').count())
    pg.locator('#s-tiles .blkw').first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/mcr/u1.png')
    pg.click('[data-dmat="www.ohmymahjong.com/starling-mat-in-tube"]');pg.wait_for_timeout(1200)
    pg.locator('#s-tiles .blkb').first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/mcr/u2.png')
    pg.click('#s-tiles .blkb');pg.wait_for_timeout(1500)
    print('after lock',pg.evaluate("()=>[S.blk,S.f.t.brand,S.f.r.brand,tAll().slice(0,6).map(r=>r.s.name+'/'+r.s.maker)]"))
    pg.locator('#s-tiles .blkb').first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/mcr/u3.png')
    # multicolour table render
    u=pg.evaluate("async()=>{const r=await TVRENDER('www.ohmymahjong.com/starling-mat-in-tube',D.sets.find(s=>s.name==='Taylor'&&s.maker==='Oh My Mahjong').slug,'www.ohmymahjong.com/acrylic-rack-and-pusher-set',600);return Array.isArray(r)?r[1]:r}")
    open('/tmp/mcr/u4.png','wb').write(base64.b64decode(u.split(',')[1]))
    print('errors',errs[:5]);b.close()
