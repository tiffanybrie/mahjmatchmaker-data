#!/usr/bin/env python3
"""Make-a-match-card smoke test (Dec 20: 1.25.32 froze on "Make it official" and neither the gate nor qa_slowstart makes a card).
usage: qa_makecard.py <release dir> [fsp]   -> exit 0 = a card was made in every mode tried; 1 = freeze / no card / page error.
Serves the release dir like the QA harness (V*PIN/RAW and site-app URLs served locally), picks a tile set, the top mat and the
top rack with the app's own buttons, then really taps "Make it official"; repeats in "Only mine" when the page has the collection."""
import os, re, sys, json, asyncio, functools, threading, http.server, socketserver
from playwright.async_api import async_playwright
D = sys.argv[1]; FSP = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('FYM_FSP', '/tmp/fymfsp'); OUTD = os.path.dirname(os.path.abspath(D))
def serve(d):
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d); H.log_message = lambda *a: None
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H); s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]
TAP = "a=>{const b=document.createElement('button');b.type='button';for(const k in a)b.setAttribute(k,a[k]);b.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;opacity:0';document.body.appendChild(b);b.click();b.remove();}"
async def one(p, port, mode):
    async def local(route):
        u = route.request.url.split('?')[0]
        if u.startswith('http://127.0.0.1'): return await route.continue_()
        fp = None; m = re.search(r'/(V\d+(?:PIN|RAW))/(.+)$', u)
        if m: fp = os.path.join(D, m.group(2))
        else:
            m = re.search(r'/site-app/([^/]+)/(.+)$', u)
            if m:
                fp = os.path.join(OUTD, m.group(1), m.group(2))
                if not os.path.exists(fp): fp = os.path.join(FSP, 'site-app', m.group(1), m.group(2))
        if fp and os.path.isfile(fp): return await route.fulfill(path=fp)
        return await route.abort() if 'supabase' in u else await route.fulfill(status=404, body='')
    b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}); await ctx.route('**/*', local)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    out = {'mode': mode}
    try:
        await pg.goto(f'http://127.0.0.1:{port}/index.html', wait_until='load', timeout=180000); await pg.wait_for_timeout(7000)
        i = await pg.evaluate("()=>{const i=D.sets.findIndex(s=>s.slug==='gatsby');return i<0?0:i}")
        await pg.evaluate(TAP, {'data-tile': str(i)}); await pg.wait_for_timeout(1500)
        mat = await pg.evaluate("()=>matDeck()[0]")
        await pg.evaluate(TAP, {'data-mock': mat}); await pg.wait_for_timeout(1500)
        rk = await pg.evaluate("()=>rackDeck()[0]")
        if rk: await pg.evaluate(TAP, {'data-rp': rk}); await pg.wait_for_timeout(800)
        if mode == 'only':
            await pg.evaluate("([t,m,r])=>{[t,m,r].filter(Boolean).forEach(x=>{if(!OWN.has(x))OWN.tog(x)});collMode('only','smoke',true);}",
                              ['t:' + await pg.evaluate("i=>D.sets[i].slug", i), 'm:' + mat, ('r:' + rk) if rk else None]); await pg.wait_for_timeout(1500)
        # Dec 20 (QA HOLD on 1.25.34): with racks picked, every "Racks shown" line names the rack its card draws, nothing else
        rk0 = await pg.evaluate("()=>{if(!window.UX1PUT)return null;try{if(S.mode!=='table')return {n:0,skip:'not table'};UX1PUT();}catch(e){return {err:String(e)}}const bad=[];let n=0;document.querySelectorAll('.scard[id=\"top-m\"]').forEach(c=>{const el=c.querySelector('.rksh .rkn');if(!el)return;n++;let rk=null;try{rk=R2CTX(c).rack}catch(e){}const want=rk?RACKFULL(rk):'';if(el.textContent!==want)bad.push(el.textContent+' != '+want)});return {n,bad}}")
        if mode == 'off' and rk:   # QA's repro: racks picked, then back to swiping mats: lines must follow the drawn rack
            await pg.evaluate(TAP, {'data-unpeek': ''}); await pg.wait_for_timeout(1200)
            sw = await pg.evaluate("()=>{if(!window.UX1PUT)return null;try{if(S.mode!=='table')return {n:0,skip:'not table'};UX1PUT();}catch(e){return {err:String(e)}}const bad=[];let n=0;document.querySelectorAll('.scard[id=\"top-m\"]').forEach(c=>{const el=c.querySelector('.rksh .rkn');if(!el)return;n++;let rk=null;try{rk=R2CTX(c).rack}catch(e){}const want=rk?RACKFULL(rk):'';if(el.textContent!==want)bad.push(el.textContent+' != '+want)});return {n,bad}}")
            await pg.evaluate("()=>{const d=matDeck();if(d[1]){S.peek=d[1];}try{renderAll()}catch(e){}}"); await pg.wait_for_timeout(1200)
            sw2 = await pg.evaluate("()=>{if(!window.UX1PUT)return null;try{if(S.mode!=='table')return {n:0,skip:'not table'};UX1PUT();}catch(e){return {err:String(e)}}const bad=[];let n=0;document.querySelectorAll('.scard[id=\"top-m\"]').forEach(c=>{const el=c.querySelector('.rksh .rkn');if(!el)return;n++;let rk=null;try{rk=R2CTX(c).rack}catch(e){}const want=rk?RACKFULL(rk):'';if(el.textContent!==want)bad.push(el.textContent+' != '+want)});return {n,bad}}")
            out['rksh_swipe'] = [sw, sw2]
            await pg.evaluate(TAP, {'data-mock': mat}); await pg.wait_for_timeout(1200)
        out['rksh'] = rk0
        btn = pg.locator('button.uxfin:visible').first; out['btn'] = await btn.inner_text(timeout=10000)
        await btn.click(timeout=10000); await asyncio.sleep(4)
        out['card'] = await asyncio.wait_for(pg.evaluate("()=>{const h=document.querySelector('.shop>h3');return h?h.textContent:null}"), 15)
    except asyncio.TimeoutError: out['card'] = None; out['frozen'] = True
    except Exception as e: out['exc'] = repr(e)[:300]
    out['errs'] = errs[:5]
    try: await asyncio.wait_for(b.close(), 20)
    except Exception: pass
    return out
async def main():
    port = serve(D); h = open(os.path.join(D, 'index.html'), encoding='utf-8').read()
    modes = ['off'] + (['only'] if 'window.collMode' in h else [])
    async with async_playwright() as p:
        res = [await one(p, port, m) for m in modes]
    ok = all(r.get('card') and not r.get('errs') and not r.get('exc') and not any((x or {}).get('bad') or (x or {}).get('err') for x in [r.get('rksh')] + list(r.get('rksh_swipe') or [])) for r in res)
    print(('MAKECARD PASS ' if ok else 'MAKECARD FAIL ') + json.dumps(res)); return 0 if ok else 1
sys.exit(asyncio.run(main()))
