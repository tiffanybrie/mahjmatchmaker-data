#!/usr/bin/env python3
"""FYM QA: slow-start freeze check (Dec 19 2026, split step 2 QA round 1 HOLD: on a slow phone, a tap in the first seconds froze the page
8.8 s while 80 catalog files loaded one by one). Serves a gate dir, delays every c/d request by 100 ms and blocks the background (fetch)
downloads, so the first tap must use the synchronous fallback; measures how long one tap into the mat door and into a tile set blocks the page.
FAIL if either is over 1500 ms, or the page errors. Usage: python3 scripts/fym/auto/qa_slowstart.py <gate dir>   (exit 1 = FAIL)"""
import os, sys, re, asyncio, threading, functools, http.server, socketserver
from playwright.async_api import async_playwright

D = os.path.abspath(sys.argv[1]); LIMIT = 1500


def serve(d):
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d); H.log_message = lambda *a: None
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H); s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]


PORT = serve(D)


async def local(route):
    u = route.request.url.split('?')[0]
    if u.startswith(f'http://127.0.0.1:{PORT}'): return await route.continue_()
    fp = None
    m = re.search(r'/V\d+(?:PIN|RAW)/(.+)$', u)
    if m: fp = os.path.join(D, m.group(1))
    else:
        m = re.search(r'(https?:)//(.+)$', u)
        if m: fp = os.path.join(D, 'https:', m.group(2))
    if '/c/d/' in u:
        if route.request.resource_type == 'fetch': return await route.fulfill(status=404, body='')
        await asyncio.sleep(0.1)
    if fp and os.path.isfile(fp): return await route.fulfill(path=fp)
    return await route.fulfill(status=404, body='')


async def main():
    out, errs = {}, []
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=['--no-sandbox'])
        except Exception: b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox', '--headless'])
        for act in ('door', 'tile'):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}); await ctx.route('**/*', local)
            pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            await pg.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
            await pg.goto(f'http://127.0.0.1:{PORT}/index.html', wait_until='load', timeout=180000); await pg.wait_for_timeout(1500)
            js = ("()=>{const t=performance.now();const b=document.createElement('button');"
                  + ("b.dataset.door='mat'" if act == 'door' else "b.dataset.tile=String(D.sets.findIndex(s=>!s.hid))")
                  + ";document.body.appendChild(b);b.click();b.remove();return performance.now()-t}")
            out[act] = round(await pg.evaluate(js)); await ctx.close()
        await b.close()
    bad = [f'{k} {v} ms' for k, v in out.items() if v > LIMIT]
    print(('QA SLOWSTART FAIL: ' + ', '.join(bad + errs[:3])) if bad or errs else f'QA SLOWSTART PASS: one tap blocks mat door {out["door"]} ms, tile set {out["tile"]} ms (limit {LIMIT})')
    sys.exit(1 if bad or errs else 0)

asyncio.run(main())
