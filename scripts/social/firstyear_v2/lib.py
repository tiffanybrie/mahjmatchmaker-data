from playwright.sync_api import sync_playwright
import contextlib
@contextlib.contextmanager
def app():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--force-device-scale-factor=3'])
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True)
        pg=c.new_page(); pg.route('https://script.google.com/**', lambda r: r.abort()); pg.goto('https://www.mahjmatchmaker.com/find-your-match',timeout=90000,wait_until='domcontentloaded'); 
        f=None
        for _ in range(80):
            pg.wait_for_timeout(1000)
            g=[x for x in pg.frames if x.name=='fx-f']
            if g:
                try:
                    if g[0].evaluate("()=>typeof D!=='undefined'&&D.sets.length>100"): f=g[0]; break
                except Exception: pass
        assert f, [x.url for x in pg.frames]
        pg.wait_for_timeout(4000)
        f.evaluate("()=>{const a=[...document.querySelectorAll('a,button')].find(x=>x.offsetParent&&/^No thanks$/.test(x.innerText.trim()));if(a)a.click()}")
        f.add_style_tag(content='.swh,.r2swh,#coach,#tourq,.tourq{display:none!important}.r2dot{animation:none!important}')
        yield pg,f
        b.close()
