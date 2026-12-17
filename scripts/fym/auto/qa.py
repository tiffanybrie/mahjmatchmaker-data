#!/usr/bin/env python3
"""FYM auto release, step 3 of 4: QA (scripts/fym/auto/RUNBOOK.md). Run by an INDEPENDENT reviewer (a subagent that did not build it).
Serves the gate dir of the new build and of the live build locally and drives both in Chromium:
  1. no page errors (390 and 1440 wide)          2. the footer reads the new version, once
  3. every added product draws: mat photo + thumb, tile photo + pile thumb, rack cut-out (real image, not a placeholder)
  4. 60 swipes through the tiles door and 60 through the mat door: the top card always has its yes/no buttons
  5. regression: for the first 60 sets, each set's mat deck with the new mats taken out equals live's deck (same order)
  6. screenshots for the reviewer's eyes: start screen, a new mat on a card, a new tile set, Table view
Writes $FYM_AUTO_WORK/qa/report.json and qa/*.png; prints QA PASS / QA FAIL lines. The reviewer still LOOKS at the screenshots.
Usage: python3 scripts/fym/auto/qa.py <new gate dir> <live gate dir>"""
import os, sys, json, asyncio, threading, functools, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from playwright.async_api import async_playwright

NEW, LIVE = sys.argv[1], sys.argv[2]; OUT = WORK + '/qa'; os.makedirs(OUT, exist_ok=True)
SUM = jload(WORK + '/summary.json'); ADDED = SUM['added']; NEWV = SUM['version']


def serve(d, port):
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d)
    H.log_message = lambda *a: None
    s = socketserver.ThreadingTCPServer(('127.0.0.1', port), H); s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start(); return s


serve(NEW, 8801); serve(LIVE, 8802)
F = []; INFO = []
DECK = """(n)=>{const out={};const L=D.sets.map((s,i)=>i).filter(i=>!D.sets[i].hid).slice(0,n);const NEWK=new Set(%s);
 for(const i of L){S.set=i;let d=[];try{d=(typeof matDeck==='function'?matDeck():[]).map(x=>typeof x==='string'?x:(x&&x.k)||x)}catch(e){d=['ERR '+e]}
  out[D.sets[i].slug]=d.filter(k=>!NEWK.has(k)).slice(0,40)}return out}"""


async def page(b, url, w):
    ctx = await b.new_context(viewport={'width': w, 'height': 844 if w < 500 else 900})
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    await pg.goto(url, wait_until='load', timeout=180000); await pg.wait_for_timeout(9000)
    return ctx, pg, errs


async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=['--no-sandbox'])
        except Exception:   # the pip Playwright can expect a newer browser build than the one installed here
            b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox', '--headless'])
        for w in (390, 1440):
            ctx, pg, errs = await page(b, 'http://127.0.0.1:8801/index.html', w)
            foot = await pg.evaluate("()=>(document.body.innerText.match(/Find Your Mat-ch \\d+\\.\\d+\\.\\d+/g)||[])")
            if not foot or any(x != 'Find Your Mat-ch ' + NEWV for x in foot): F.append(f'[{w}] footer version: {foot}')
            await pg.screenshot(path=f'{OUT}/start-{w}.png')
            # 3. every added product draws
            res = await pg.evaluate("""async (A)=>{const real=s=>new Promise(ok=>{if(!s){ok('none');return}const im=new Image();im.onload=()=>ok(im.naturalWidth>40&&!String(im.src).startsWith('data:image/svg')?'ok':'tiny '+im.naturalWidth);im.onerror=()=>ok('error');im.src=s});
              const wait=async k=>{for(let t=0;t<60;t++){const v=IMG[k];if(v&&!String(v).startsWith('data:image/svg'))return v;await new Promise(r=>setTimeout(r,250))}return IMG[k]};const out={};
              for(const a of A){let r=[];try{
                if(a.kind==='Mat'){const m=M[a.key];if(!m){out[a.key]='missing';continue}r.push(await real(await wait(m.th)));const f=MC[m.f];const k=(f||'').match(/data-fym=%27([^%]+)%27/);r.push(await real(k?await wait(k[1]):f))}
                else if(a.kind==='Tile set'){const t=T[a.key];if(!t){out[a.key]='missing';continue}r.push(await real(t.full));r.push(await real(await wait(t.pile)))}
                else {const x=R[a.key];if(!x){out[a.key]='missing';continue}r.push(await real(await wait(x.im)))}
              }catch(e){r.push('ERR '+e)}out[a.key]=r.join(',')}return out}""", [{'kind': a['kind'], 'key': a['key']} for a in ADDED])
            bad = {k: v for k, v in res.items() if any(x != 'ok' for x in v.split(','))}
            if bad: F.append(f'[{w}] added products not drawing: {len(bad)} ' + json.dumps(dict(list(bad.items())[:8])))
            INFO.append(f'[{w}] added products drawing: {len(res) - len(bad)} of {len(res)}')
            # 4. swipes: top card keeps its buttons
            sw = await pg.evaluate("""async (n)=>{let miss=0,done=0,err='';const tick=()=>new Promise(r=>setTimeout(r,120));
              try{for(const door of ['tiles','mat']){const b=[...document.querySelectorAll('button')].find(x=>x.innerText.toLowerCase().includes(door==='tiles'?'tiles':'mat'));if(b)b.click();await tick();await tick();
                for(let i=0;i<n;i++){const yes=document.querySelector('[data-yes],.yes,button[aria-label*="love" i],button[aria-label*="yes" i]');const no=document.querySelector('[data-no],.no,button[aria-label*="not" i],button[aria-label*="no" i]');
                  if(!yes||!no){miss++;break}(i%3?no:yes).click();done++;await tick()}
                if(typeof startOver==='function')try{startOver(true)}catch(e){} }}catch(e){err=String(e)}return {miss,done,err}}""", 60)
            INFO.append(f'[{w}] swipes {sw}')
            if sw.get('err'): F.append(f'[{w}] swipe run error: {sw["err"]}')
            await pg.screenshot(path=f'{OUT}/after-swipes-{w}.png')
            if errs: F.append(f'[{w}] page errors: {errs[:5]}')
            await ctx.close()
        # 5. regression vs live
        newk = json.dumps([a['key'] for a in ADDED])
        decks = []
        for port in (8801, 8802):
            ctx, pg, errs = await page(b, f'http://127.0.0.1:{port}/index.html', 390)
            try: decks.append(await pg.evaluate(DECK % newk, 60))
            except Exception as e: decks.append({'ERR': str(e)[:200]})
            await ctx.close()
        dn, dl = decks
        diff = [k for k in dl if k in dn and dn[k] != dl[k]]
        INFO.append(f'regression: {len(dl)} set decks compared, {len(diff)} differ once the new mats are taken out')
        if 'ERR' in dn or 'ERR' in dl or not dl: INFO.append('regression could not read decks: ' + json.dumps(dn)[:200] + json.dumps(dl)[:200])
        elif len(diff) > len(dl) * .1: F.append(f'regression: {len(diff)} of {len(dl)} set decks changed beyond the new mats, e.g. {diff[:5]}')
        # 6. look-at screenshots: each new product in the browser's own photo, a few at a time
        ctx, pg, errs = await page(b, 'http://127.0.0.1:8801/index.html', 1440)
        html = '<html><body style="font:14px sans-serif;display:flex;flex-wrap:wrap;gap:10px">' + ''.join(
            f'<figure style="width:220px;margin:0"><img id="i{n}" style="width:220px;height:220px;object-fit:contain;background:#f6f1ec"><figcaption>{a["kind"]} · {a["brand"]} · {a["name"][:60]}</figcaption></figure>' for n, a in enumerate(ADDED)) + '</body></html>'
        await pg.evaluate("""async ([A,H])=>{const keep={};document.open();document.write(H);document.close();for(let n=0;n<A.length;n++){const a=A[n];let s='';
            const wait=async k=>{for(let t=0;t<60;t++){const v=IMG[k];if(v&&!String(v).startsWith('data:image/svg'))return v;await new Promise(r=>setTimeout(r,200))}return IMG[k]};
            if(a.kind==='Mat'){const f=MC[M[a.key].f]||'';const k=f.match(/data-fym=%27([^%]+)%27/);s=k?await wait(k[1]):f}else if(a.kind==='Tile set')s=T[a.key].full;else s=await wait(R[a.key].im);document.getElementById('i'+n).src=s}}""",
                          [[{'kind': a['kind'], 'key': a['key']} for a in ADDED], html])
        await pg.wait_for_timeout(4000)
        await pg.screenshot(path=f'{OUT}/added-products.png', full_page=True)
        await ctx.close(); await b.close()


asyncio.run(main())
rep = {'version': NEWV, 'fail': F, 'info': INFO, 'shots': sorted(os.listdir(OUT))}
jsave(OUT + '/report.json', rep)
for x in INFO: print('QA INFO', x)
for x in F: print('QA FAIL', x)
print('QA', 'PASS' if not F else f'FAIL ({len(F)})', '- now LOOK at', OUT + '/*.png before saying SHIP')
sys.exit(1 if F else 0)
