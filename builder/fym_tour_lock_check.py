"""The locked tour (builder/fym_fix_jan02/tour.js; Tiffany Jan 1 2027 10:26pm). Gate [35] runs this when the build has it.
From both doors, on a small phone, a phone and a laptop: walk every step by tapping the lit thing; before each step tap random places that are not lit and
nothing may change; the box stays on screen and off its target; Table view, Up close and Aerial each show their own view; the tour reaches the end; no page errors.
Usage: python3 builder/fym_tour_lock_check.py <build_dir | index.html> [shots_dir]. Exit 1 on any fail."""
import sys, os, random, threading, http.server, functools
from playwright.sync_api import sync_playwright
B = os.path.abspath(sys.argv[1]); OUT = sys.argv[2] if len(sys.argv) > 2 else None; fails = []
if os.path.isdir(B):
    H = type('Q', (http.server.SimpleHTTPRequestHandler,), {'log_message': lambda *a: None}); srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=B)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    URL, BODY = f'http://127.0.0.1:{srv.server_port}/index.html', None
else: URL, BODY = 'https://fym.local/find-your-match', open(B, encoding='utf-8').read()
ST = "()=>JSON.stringify([TOUR.step,S.set,S.dmat,S.door,S.mode,S.liked,S.tliked,S.rpick,!!S.made,S.f.t.brand,location.href,!!(document.querySelector('#tvpanel')&&document.querySelector('#tvpanel').getClientRects().length),document.querySelectorAll('.scard').length,document.body.style.overflow])"
INFO = """()=>{const c=document.getElementById('coach');if(!TOUR.on||!c)return null;const s=TSTEPS[TOUR.step],V=x=>x&&x.getClientRects().length,L=s.next||!s.a?[]:(typeof s.a==='function'?[tourTarget(s)]:[...document.querySelectorAll(s.a)]).filter(V).slice(0,40).map(x=>{const r=x.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}),q=c.getBoundingClientRect(),t=tourTarget(s),r=t&&t.getBoundingClientRect();
 return {k:s.k,L,q:[q.left,q.top,q.right,q.bottom],next:!!s.next,op:c.style.opacity,r:r&&[r.left,r.top,r.right,r.bottom],mode:S.mode,txt:c.innerText}}"""
LIT = "([x,y])=>{const e=document.elementFromPoint(x,y);if(!e||!TOUR.on||e.closest('#coach'))return 1;const q=document.getElementById('coach').getBoundingClientRect();if(x>q.left-26&&x<q.right+26&&y>q.top-26&&y<q.bottom+26)return 1;const s=TSTEPS[TOUR.step];if(s.next||!s.a)return 0;const L=typeof s.a==='function'?s.a():[...document.querySelectorAll(s.a)];if(L.some(z=>z===e||z.contains(e)))return 1;/* a phone rounds a tap in a gap to the nearest lit tile: that is fine */return L.some(z=>{const r=z.getBoundingClientRect();return x>r.left-26&&x<r.right+26&&y>r.top-26&&y<r.bottom+26})?1:0}"
WANT = {'tiles': ['door', 'brand', 'grid', 'swipe', 'vtable', 'vclose', 'vaerial', 'racks', 'rack', 'make', 'share', 'list', 'mine'], 'mat': ['door', 'mgrid', 'swipe', 'vtable', 'vclose', 'vaerial', 'racks', 'rack', 'make', 'share', 'list', 'mine']}
MODE = {'vtable': 'table', 'vclose': 'close', 'vaerial': 'aerial', 'racks': 'table', 'make': 'table'}
def settle(g):
    for _ in range(60):
        i = g.evaluate(INFO)
        if not i or i['op'] == '1': return i
        g.wait_for_timeout(150)
    return i
with sync_playwright() as p:
    for door, w, h in (('tiles', 390, 844), ('mat', 390, 844), ('tiles', 360, 640), ('mat', 375, 667), ('tiles', 1280, 800), ('mat', 820, 1180)):
        tag = f'{door} {w}x{h}'; random.seed(5); phone = w < 700; b = p.chromium.launch(args=['--no-sandbox']); c = b.new_context(viewport={'width': w, 'height': h}, has_touch=phone, is_mobile=phone); g = c.new_page(); errs = []; g.on('pageerror', lambda e: errs.append(str(e)[:160]))
        g.route('https://script.google.com/**', lambda r: r.abort())
        if BODY: g.route('https://fym.local/**', lambda r: r.fulfill(content_type='text/html; charset=utf-8', body=BODY))
        F = lambda m: (fails.append(f'{tag}: {m}'), print('FAIL', tag, m)); tap = lambda x, y: g.touchscreen.tap(x, y) if phone else g.mouse.click(x, y)
        g.goto(URL); g.wait_for_timeout(8000); go = g.locator('[data-tour-go]:visible'); (go if go.count() else g.locator('[data-tour]:visible')).first.click(); g.wait_for_timeout(1200); seen = []
        for _ in range(20):
            i = settle(g)
            if not i: break
            k = i['k']; seen.append(k); q = i['q']; r = i['r']
            if i['op'] != '1': F(f'{k}: the box never showed')
            if q[1] < 0 or q[3] > h + 1 or q[0] < 0 or q[2] > w + 1: F(f'{k}: the box is off screen {q}')
            if k in MODE and i['mode'] != MODE[k]: F(f'{k}: the app is in {i["mode"]}')
            lit = [z for z in i['L'] if z[3] > 20 and z[1] < h - 20]
            if not i['next'] and not lit: F(f'{k}: nothing lit on screen to tap')
            if not i['next'] and lit and all(z[1] >= q[1] - 4 and z[3] <= q[3] + 4 and z[0] >= q[0] - 4 and z[2] <= q[2] + 4 for z in lit): F(f'{k}: the box covers the thing to tap')
            if OUT: os.makedirs(OUT, exist_ok=True); g.screenshot(path=f'{OUT}/{door}-{w}-{len(seen):02d}-{k}.png')
            s0 = g.evaluate(ST); n = t = 0
            while n < 8 and t < 60:
                x, y = random.randint(3, w - 4), random.randint(3, h - 4); t += 1
                if g.evaluate(LIT, [x, y]): continue
                tap(x, y); n += 1
            if k == 'swipe':   # Jan 2 QA: full screen, the pencils, Change, hearts and the photo itself opened things the tour then locked
                for bx in g.evaluate("()=>{const c=[...document.querySelectorAll('.scard[id^=\"top-\"]')].find(x=>x.getClientRects().length);return [...c.querySelectorAll('button,[role=button]')].filter(x=>!x.matches('.r2yn,[data-no],[data-yes],[data-tno],[data-tyes]')).concat([...c.querySelectorAll('.ph')]).map(x=>{const r=x.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}).filter(z=>{const e=document.elementFromPoint(z[0],z[1]);return e&&!e.closest('#coach,.r2yn,[data-no],[data-yes],[data-tno],[data-tyes]')})}"):
                    tap(bx[0], bx[1]); g.wait_for_timeout(120)
            g.wait_for_timeout(500)
            if g.evaluate(ST) != s0: F(f'{k}: a tap outside the lit thing did something'); break
            i = g.evaluate(INFO)
            if i['next']: g.locator('#coach [data-tour-next]').click()
            elif k == 'grid': z = g.evaluate("()=>{const r=document.querySelector('#tgrid [data-tile]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}"); tap(z[0], z[1])   # 'All brands' is lit too; a tile set is what goes on
            elif k == 'swipe':
                r = i['r']; x, y = (r[0] + r[2]) / 2, max(r[1], 60) + 130; g.mouse.move(x, y); g.mouse.down(); [g.mouse.move(x + a * 22, y) for a in range(1, 12)]; g.mouse.up()
            else:
                L = [z for z in i['L'] if z[1] >= 0 and z[1] + 24 < h and not (z[1] >= i['q'][1] and z[1] + 24 <= i['q'][3])] or i['L']; z = L[1] if k == 'door' and door == 'mat' else L[0]; tap((z[0] + z[2]) / 2, min((z[1] + z[3]) / 2, z[1] + 90, h - 8))
            g.wait_for_timeout(5000 if k == 'make' else 1300)
        if seen != WANT[door]: F(f'steps {seen}')
        if g.evaluate("()=>!!document.getElementById('tspot')||document.documentElement.classList.contains('tourlock')"): F('the dimming stayed on after the end')
        if errs: F(f'page errors {errs[:2]}')
        print('ok  ' if not any(f.startswith(tag) for f in fails) else 'bad ', tag, len(seen), 'steps'); b.close()
print('TOUR LOCK', 'PASS' if not fails else 'FAIL'); sys.exit(1 if fails else 0)
