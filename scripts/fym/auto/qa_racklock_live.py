#!/usr/bin/env python3
"""Rack lock test (Tiffany Dec 20 11:07am + 11:15am via Main): a picked rack stays on every next mat until Unlock; Unlock gives each mat
its own rack again; Use my racks lists every owned rack with a photo and locks the one tapped; too short stays and says so; a new tile
set clears the lock. usage: qa_racklock.py <release dir> [fsp] -> exit 0 = RACKLOCK PASS."""
import os, sys, json, asyncio, importlib.util
from playwright.async_api import async_playwright
D = '/tmp'; FSP = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('FYM_FSP', '/tmp/fymfsp')
import re, functools, threading, http.server, socketserver
OUTD = os.path.dirname(os.path.abspath(D))
def serve(d):
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d); H.log_message = lambda *a: None
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H); s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]
TAP = "a=>{const b=document.createElement('button');b.type='button';for(const k in a)b.setAttribute(k,a[k]);b.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;opacity:0';document.body.appendChild(b);b.click();b.remove();}"
TOP = "()=>{UX1PUT();const c=document.querySelector('#s-mats .scard[id=\"top-m\"]')||document.querySelector('.scard[id=\"top-m\"]');if(!c)return null;let rk=null;try{rk=R2CTX(c).rack}catch(e){}const l=c.querySelector('.rksh');return {mat:c.dataset.id,rk,line:l?l.textContent:'',info:R2LOCKINFO()}}"
NEXT = """()=>{const c=document.querySelector('#s-mats .scard[id="top-m"]');const m=c?c.dataset.id:matDeck()[0];S.seen[m]=1;try{renderAll()}catch(e){}}"""
async def run(port):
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
    F = []; out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}); 
        page = await ctx.new_page(); errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await page.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
        await page.goto('https://www.mahjmatchmaker.com/find-your-match', wait_until='load', timeout=180000); await page.wait_for_timeout(12000)
        pg = None
        for f in page.frames:
            try:
                if await f.evaluate("()=>typeof D!=='undefined'&&!!D.sets"): pg = f; break
            except Exception: pass
        if pg is None: raise RuntimeError('app frame not found: '+str([f.url[:80] for f in page.frames]))
        out['frame'] = pg.url[:100]
        out['ver'] = await page.evaluate("()=>{const t=document.body.innerText.match(/1\\.25\\.\\d+/);return t?t[0]:null}")
        i = await pg.evaluate("()=>{const i=D.sets.findIndex(s=>s.slug==='gatsby');return i<0?0:i}")
        await pg.evaluate(TAP, {'data-tile': str(i)}); await pg.wait_for_timeout(1500)
        t0 = await pg.evaluate(TOP); out['start'] = t0
        if not t0 or not t0['rk'] or 'Racks shown' not in t0['line']: F.append('no Racks shown line before a pick: %r' % t0)
        # a rack the auto-pick did not choose for the next 3 mats
        k = await pg.evaluate("r0=>{const s=D.sets[S.set];const used=new Set(matDeck().slice(0,4).map(m=>R2AUTORACK(s.slug,m)));return Object.keys(R).find(k=>!used.has(k)&&!R[k].hid&&TVD.rk[k]&&R[k].len>18.5)}", t0 and t0['rk'])
        out['lock'] = k
        ok = await pg.evaluate("k=>R2LOCK(k)", k); await pg.wait_for_timeout(1200)
        if not ok: F.append('R2LOCK refused ' + str(k))
        # QA HOLD 1.25.37: on the chosen mat, a rack picked in the Racks step wins over the lock (the card must match the Racks step)
        rs = await pg.evaluate("k=>{const s=D.sets[S.set];const m=matDeck()[0];const o=Object.keys(R).find(x=>x!==k&&!R[x].hid&&TVD.rk[x]);const sv=[S.rstage,S.fav,S.rpick];S.rstage=true;S.fav=m;S.rpick=[o];const got=R2AUTORACK(s.slug,m);[S.rstage,S.fav,S.rpick]=sv;return [got,o]}", k)
        if rs[0] != rs[1]: F.append(f'Racks-step pick {rs[1]} lost to the lock on the chosen mat (drew {rs[0]})')
        seen = []
        for n in range(3):
            t = await pg.evaluate(TOP); seen.append(t)
            if not t or t['rk'] != k: F.append(f'mat {n+1} after the pick draws {t and t["rk"]} not the locked {k}')
            if not t or 'Rack locked' not in t['line'] or 'Unlock' not in t['line']: F.append(f'mat {n+1}: no "Rack locked ... Unlock" line: {t and t["line"]}')
            await pg.evaluate(NEXT); await pg.wait_for_timeout(900)
        out['locked_swipe'] = [(x or {}).get('mat') for x in seen]
        await pg.locator('.scard[id="top-m"] .rksh [data-rkunlock]').first.click(timeout=10000); await pg.wait_for_timeout(1200)
        t = await pg.evaluate(TOP); auto = await pg.evaluate("m=>R2AUTORACK(D.sets[S.set].slug,m)", t['mat'])
        out['unlocked'] = t
        if t['info'] or t['rk'] != auto or 'Racks shown' not in t['line']: F.append(f'after Unlock: rack {t["rk"]} (auto {auto}), line {t["line"]!r}, lock {t["info"]}')
        # Use my racks: every owned rack listed with a photo, tap one -> locked
        own = await pg.evaluate("k=>{const s=D.sets[S.set];const L=Object.keys(R).filter(x=>x!==k&&!R[x].hid&&TVD.rk[x]).slice(0,3);L.forEach(x=>{if(!OWN.has('r:'+x))OWN.tog('r:'+x)});UX1PUT();return L}", k)
        await pg.wait_for_timeout(600)
        await pg.locator('.scard[id="top-m"] .rksh [data-rkmine]').first.click(timeout=10000); await pg.wait_for_timeout(600)
        sh = await pg.evaluate("()=>[...document.querySelectorAll('#rkmine .rkmi:not(.off)')].map(b=>({id:b.dataset.rkpick,img:!!(b.querySelector('img')&&b.querySelector('img').getAttribute('src'))}))")
        out['sheet'] = sh
        if sorted(x['id'] for x in sh) != sorted(own) or not all(x['img'] for x in sh): F.append(f'Use my racks sheet {sh} != owned {own}')
        # QA HOLD 2 (1.25.37): an owned rack with no table photo shows greyed, not as a dead button
        await pg.evaluate("()=>{const e=document.getElementById('rkmine');if(e)e.remove()}")
        nop = await pg.evaluate("()=>{const x=Object.keys(R).find(k=>!R[k].hid&&!TVD.rk[k]);if(x&&!OWN.has('r:'+x))OWN.tog('r:'+x);UX1PUT();return x}")
        if nop:
            await pg.wait_for_timeout(400); await pg.locator('.scard[id="top-m"] .rksh [data-rkmine]').first.click(timeout=10000); await pg.wait_for_timeout(600)
            st = await pg.evaluate("x=>{const b=[...document.querySelectorAll('#rkmine [data-rkpick]')].map(e=>e.dataset.rkpick);return {btn:b.includes(x),off:document.querySelectorAll('#rkmine .rkmi.off').length}}", nop)
            if st['btn'] or st['off'] != 1: F.append(f'no-photo owned rack {nop}: {st}')
            await pg.evaluate("x=>{OWN.tog('r:'+x);const e=document.getElementById('rkmine');if(e)e.remove();UX1PUT()}", nop); await pg.wait_for_timeout(400)
        await pg.locator('.scard[id="top-m"] .rksh [data-rkmine]').first.click(timeout=10000); await pg.wait_for_timeout(600)
        try: await pg.locator(f'#rkmine .rkmi >> nth=1').click(timeout=10000)
        except Exception as e: F.append('Use my racks sheet did not open or has no 2nd rack: ' + repr(e)[:120])
        await pg.wait_for_timeout(1200)
        t = await pg.evaluate(TOP); out['mine_locked'] = t
        if t['rk'] != own[1] or 'Rack locked' not in t['line'] or await pg.evaluate("()=>!!document.getElementById('rkmine')"): F.append(f'Use my racks pick: rack {t["rk"]} want {own[1]}, line {t["line"]!r}')
        # too short: a short rack on a set with tiles wider than 0.95 in stays and says so
        sh2 = await pg.evaluate("()=>{const i=D.sets.findIndex(s=>T[s.tile]&&T[s.tile].tw>.95);if(i<0)return null;const k=Object.keys(R).find(k=>!R[k].hid&&TVD.rk[k]&&R[k].len&&R[k].len<=18.5);return k?[i,k]:null}")
        if sh2:
            await pg.evaluate(TAP, {'data-tile': str(sh2[0])}); await pg.wait_for_timeout(1500)
            if await pg.evaluate("()=>R2LOCKINFO()"): F.append('lock not cleared by a new tile set')
            await pg.evaluate("k=>R2LOCK(k)", sh2[1]); await pg.wait_for_timeout(1200)
            t = await pg.evaluate(TOP); out['short'] = t
            if t['rk'] != sh2[1] or 'Too short for this tile set' not in t['line']: F.append(f'too short: rack {t["rk"]} want {sh2[1]}, line {t["line"]!r}')
            await page.set_viewport_size({'width': 360, 'height': 780}); await pg.wait_for_timeout(700)
            clip = await pg.evaluate("()=>{const e=document.querySelector('.scard[id=top-m] .rkshort');if(!e)return 'missing';const c=getComputedStyle(e);return e.scrollWidth>e.clientWidth+1||c.textOverflow==='ellipsis'&&c.whiteSpace==='nowrap'?'clipped':''}")
            if clip: F.append('too-short note at 360: ' + clip)
            await page.set_viewport_size({'width': 390, 'height': 844})
        else: out['short'] = 'no wide-tile set'
        out['errs'] = errs[:5]
        if errs: F.append('page errors: %r' % errs[:3])
        await b.close()
    return F, out
try: F, out = asyncio.run(run(0))
except Exception as e: F, out = ['test crashed: ' + repr(e)[:400]], {}
print(('RACKLOCK PASS ' if not F else 'RACKLOCK FAIL ' + json.dumps(F)[:1500] + ' ') + json.dumps(out)[:2500]); sys.exit(1 if F else 0)
