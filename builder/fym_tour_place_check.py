"""FYM tour walk (Tiffany Oct 23 9:33-9:38am; replaces the v72 6-step placement check). Gate [35] runs it.
At 390x664, 390x844 (Chromium + WebKit) and 1280x800 (Chromium), from a fresh first open:
 - the tour starts by itself and walks her 9-step script (v79: racks = swipe, then pick 1 or 2) by DOING each step (pick tiles, heart a mat, pick the suitor,
   Add racks ONCE, heart a rack, tap the rack suitor, Make it official, Next, Done);
 - the steps arrive exactly in order (tiles, mats, pick, add, racks, make, share, shop); a step never repeats or goes back;
 - Add racks moves to the racks with ONE tap;
 - each tip box names its own step (coach data-step == current step, text starts with that step's title);
 - each step's target is on screen when the step starts (auto-scroll) and the tip box does not cover it;
 - no page errors; #notour keeps the tour off; "Take the tour" replays it from step 1.
Usage: python3 builder/fym_tour_place_check.py <build_dir> [shots_dir]. Exit 1 on any fail."""
import sys, time, os, socket, subprocess
from playwright.sync_api import sync_playwright
B = os.path.abspath(sys.argv[1]); OUT = sys.argv[2] if len(sys.argv) > 2 else None
so = socket.socket(); so.bind(('127.0.0.1', 0)); port = so.getsockname()[1]; so.close()
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1', '--directory', B], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
URL = f'http://localhost:{port}/index.html'
import re as _re
_H = open(os.path.join(B, 'index.html')).read()
if 'id="tour-lock"' in _H:   # Jan 2 2027: the locked tour has its own walk
    srv.terminate(); sys.exit(subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fym_tour_lock_check.py'), B] + sys.argv[2:3]))
V114 = '/*v114 tour*/' in _H
if not V114:
    ORDER = ['tiles', 'mats', 'pick', 'add', 'racks', 'rpick', 'make', 'share', 'shop']
    if "{k:'table'," in _H: ORDER.insert(2, 'table')
    FIRST = 'tiles'
else:  # v114 tour rebuild (Tiffany Nov 3 2:54pm): finder + grid steps, Table mini-tour, rack menu, list + My match cards
    ORDER = ['door', 'find', 'grid', 'mats', 'view', 'pick', 'add', 'racks', 'rmenu', 'rpick', 'make', 'share', 'list', 'mine']
    FIRST = 'door'
ACT = {'tiles': '#s-tiles .tgrid [data-tile]', 'mats': '[data-yes="m"]', 'table': '[data-tour-next]', 'pick': '.tray .th button', 'add': 'TARGET',
       'racks': '[data-yes="r"]', 'rpick': '#rtray .th button', 'make': 'TARGET', 'share': '[data-tour-next]', 'shop': '[data-tour-next]',
       'door': '[data-door="tiles"]', 'find': '[data-tour-next]', 'grid': '#tgrid [data-tile]', 'view': '[data-tour-next]', 'tv1': '[data-tour-next]',
       'tv2': '[data-tour-next]', 'tv3': '[data-tour-next]', 'rmenu': '[data-tour-next]', 'list': '[data-tour-next]', 'mine': '[data-tour-next]',
       'mfind': '[data-tour-next]', 'mgrid': '#mdgrid button', 'tswipe': '[data-tyes]', 'tpk': '#s-tiles .tray [data-tpk]', 'tadd': '#s-tiles [data-tadd]'}
if '__fymUx123' in _H:  # v123 layout (Tiffany Nov 18): shortlist cards, racks chosen in the same frame (no rack deck / tray)
    ACT.update({'pick': '#sgw [data-spk]', 'racks': '[data-rchoose]', 'rpick': '#rch [data-rp]'})
# extra v114 walks: (name, door, view) -> the steps they must show (tv3 only when the top mat is grayed)
WALKS = [('tiles-close', 'tiles', None)] + ([('tiles-table', 'tiles', 'table'), ('mat-aerial', 'mat', 'aerial'), ('mat-table', 'mat', 'table')] if V114 else [])
def want(door, view):
    if not V114: return ORDER
    o = (['door', 'find', 'grid', 'mats', 'view'] if door == 'tiles' else ['door', 'mfind', 'mgrid', 'tswipe', 'tpk', 'tadd', 'view'])
    if view == 'table': o += ['tv1', 'tv2', 'tv3']
    o += (['pick', 'add'] if door == 'tiles' else []) + ['racks', 'rmenu', 'rpick', 'make', 'share', 'list', 'mine']
    return o
STATE = """()=>{if(!TOUR.on)return {on:false};const s=TSTEPS[TOUR.step],c=document.getElementById('coach'),t=tourTarget(s);
 const cr=c&&c.getBoundingClientRect(),tr=t&&t.getBoundingClientRect(),vh=innerHeight,vw=document.documentElement.clientWidth;
 const inter=!!(cr&&tr)&&!(cr.right<=tr.left||tr.right<=cr.left||cr.bottom<=tr.top||tr.bottom<=cr.top);
 const top=t&&t.closest&&t.closest('.tbx')?0:56;/* v114: My match cards lives in the fixed top bar */
 const vis=tr?Math.max(0,Math.min(tr.bottom,vh)-Math.max(tr.top,top))/Math.max(1,Math.min(tr.height,vh-top)):0;
 return {on:true,k:s.k,title:s.t,cstep:c&&c.dataset.step,ctext:c?c.textContent:'',target:!!t,vis:Math.round(vis*100)/100,inter,
   offX:tr?(tr.left<-1||tr.right>vw+1):false,log:TOUR.log.slice()};}"""
fails = []
def F(tag, msg): print(tag, 'FAIL', msg); fails.append(f'{tag}: {msg}')
with sync_playwright() as p:
    RUNS = [(bt, w, h, WALKS[0]) for bt in ('chromium', 'webkit') for (w, h) in ((390, 664), (390, 844), (1280, 800)) if not (bt == 'webkit' and w > 400)]
    RUNS += [(bt, 390, 844, wk) for wk in WALKS[1:] for bt in ('chromium', 'webkit')]
    for (bt, w, h, (wname, wdoor, wview)) in RUNS:
        if True:
            tag = f'{bt}-{w}x{h}' + ('' if wname == 'tiles-close' else '-' + wname)
            try: br = getattr(p, bt).launch()
            except Exception as e_: print(tag, 'SKIP: browser not installed here'); continue
            pg = br.new_page(viewport={'width': w, 'height': h}); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(URL); pg.wait_for_function('window.__imgsReady===true', timeout=90000)
            # v77 (Tiffany Oct 23 2:54pm): opening never moves the screen; the offer pops up under the doors at the tour link
            try: pg.wait_for_function("TOUR.offer===true", timeout=6000)
            except Exception: F(tag, 'tour offer did not pop up on first open'); br.close(); continue
            time.sleep(1.2)
            if pg.evaluate('window.scrollY') > 2: F(tag, f'opening the app moved the screen (scrollY {pg.evaluate("window.scrollY")})')
            o = pg.evaluate("(()=>{const c=document.getElementById('coach'),l=document.querySelector('#s-tiles [data-tour]'),d=document.querySelector('#s-tiles .door');const cr=c.getBoundingClientRect(),lr=l.getBoundingClientRect(),dr=d.getBoundingClientRect();return {top:cr.top,link:lr.bottom,door:dr.bottom,vis:cr.bottom<=innerHeight}})()")
            if not (o['top'] >= o['door'] and abs(o['top'] - o['link']) < 40 and o['vis']): F(tag, f'offer bubble is not at the tour link under the doors {o}')
            if V114:  # nothing preselected (Tiffany Nov 3): both doors look the same, neither pressed, until a tap
                d0 = pg.evaluate("[...document.querySelectorAll('#s-tiles .door button')].map(b=>[b.getAttribute('aria-pressed'),getComputedStyle(b).backgroundColor,getComputedStyle(b).color])")
                if len(d0) != 2 or any(x[0] == 'true' for x in d0) or d0[0][1:] != d0[1][1:]: F(tag, f'a door looks selected before any tap {d0}')
            if OUT: pg.screenshot(path=f'{OUT}/{tag}-0-offer.png')
            pg.locator('[data-tour-go]').click(); time.sleep(.8)
            if pg.evaluate('window.scrollY') > 2: F(tag, 'step 1 moved the screen')
            if pg.evaluate("TSTEPS[TOUR.step].b") != '#s-tiles .door': F(tag, 'step 1 is not the two doors')
            if V114 and pg.evaluate("TSTEPS[TOUR.step].k") != 'door': F(tag, 'step 1 is not the door step')
            if V114:  # nothing moves on until the person taps a door
                time.sleep(1.2)
                if pg.evaluate("TSTEPS[TOUR.step].k") != 'door': F(tag, 'the door step moved on before a door was tapped')
            seen = []; grayed = False
            for n in range(24):
                time.sleep(.9)
                st = pg.evaluate(STATE)
                if not st['on']: break
                k = st['k']
                if seen and seen[-1] == k: F(tag, f'step {k} did not move forward after its action'); break
                if k in seen: F(tag, f'step {k} came back (loop)'); break
                seen.append(k)
                if OUT: pg.screenshot(path=f'{OUT}/{tag}-{len(seen)}-{k}.png')
                if st['cstep'] != k or not st['ctext'].startswith(st['title']): F(tag, f'tip box does not match step {k}: {st["ctext"][:60]!r}')
                if not st['target']: F(tag, f'step {k}: target missing'); break
                if st['vis'] < .6 or st['offX']: F(tag, f'step {k}: target not in view when the step starts (visible {st["vis"]})')
                if st['inter']: F(tag, f'step {k}: tip box covers its target')
                sel = ACT[k]
                if k == 'door': sel = f'[data-door="{wdoor}"]'
                if k == 'view' and wview: sel = f'#s-mats .vrow [data-mode="{wview}"]'
                if k == 'tv1' and not pg.evaluate("S.mode==='table'"): F(tag, 'Table tour step shown outside Table view')
                if k == 'tv3': grayed = True
                if sel == 'TARGET':
                    sel = pg.evaluate("(()=>{const s=TSTEPS[TOUR.step];return (typeof s.b==='function'?s.b():s.b).split(',').find(x=>document.querySelector(x));})()")
                if k == 'view' and wview and not pg.locator(sel).count(): sel = f'[data-mode="{wview}"]'
                if k in ('tiles', 'grid') and not pg.locator(sel).count():  # v104: tiles door opens on brand logos; a person taps a brand, then a set
                    pg.locator('#s-tiles .blg').first.click(); time.sleep(.7)
                pg.locator(sel).first.click()
                if V114:  # QA r9: the NEXT step's bubble may never flash on top of its target while the page settles (sampled every frame)
                    fl = pg.evaluate("""()=>new Promise(res=>{const t0=performance.now(),bad=[];(function f(){if(TOUR.on){const s=TSTEPS[TOUR.step],c=document.getElementById('coach'),b=s&&!s.hand&&tourTarget(s);
                      if(c&&b&&c.dataset.step===s.k){const cs=getComputedStyle(c),q=c.getBoundingClientRect(),r=b.getBoundingClientRect();
                        if(+cs.opacity>.5&&cs.visibility!=='hidden'&&!(q.bottom<=r.top||q.top>=r.bottom||q.right<=r.left||q.left>=r.right)&&r.height+q.height+90<=innerHeight&&r.bottom>0&&r.top<innerHeight)bad.push(s.k+'@'+Math.round(performance.now()-t0));}}
                      if(performance.now()-t0<900)requestAnimationFrame(f);else res(bad);})();})""")
                    if fl: F(tag, f'bubble flashed on top of its target before docking: {fl[:4]}')
                if V114 and k == 'door':
                    time.sleep(.4)
                    if pg.evaluate(f"!document.querySelector('#s-tiles .door [data-door=\"{wdoor}\"][aria-pressed=\"true\"]')"): F(tag, 'the tapped door does not show as selected')
                if k == 'add':
                    time.sleep(.5)
                    if not pg.evaluate('!!S.fav'): F(tag, 'Add racks needed more than one tap')
            print(tag, 'steps', seen)
            _w = [x for x in want(wdoor, wview) if x != 'tv3' or grayed]
            if seen != _w: F(tag, f'step order {seen} != {_w}')
            if pg.evaluate('TOUR.on'): F(tag, 'tour still on after Done')
            if errs: F(tag, f'page errors {errs[:2]}')
            # replay from the start
            pg.locator('[data-tour]').first.click(); time.sleep(.8)
            if not pg.evaluate(f"TOUR.on&&TSTEPS[TOUR.step].k==='{FIRST}'"): F(tag, '"Take the tour" did not replay from step 1')
            br.close()
    # off-script (QA v75): picks toggle on the swipe steps, Back to the deck on step 4, Change mat on the racks step
    for (w, h) in ((390, 844), (390, 664)):
        tag = f'offscript-{w}x{h}'; br = p.chromium.launch(); pg = br.new_page(viewport={'width': w, 'height': h})
        pg.goto(URL); pg.wait_for_function('window.__imgsReady===true', timeout=90000); pg.wait_for_function('TOUR.offer===true', timeout=6000); pg.locator('[data-tour-go]').click(); time.sleep(.8)
        def chk(label):
            time.sleep(.7); st = pg.evaluate(STATE)
            if st['inter'] or st['vis'] < .6: F(tag, f'{label}: tip box covers the target or target not in view (visible {st["vis"]})')
            return st
        if not pg.locator('#s-tiles .tgrid [data-tile]').count(): pg.locator('#s-tiles .blg').first.click(); time.sleep(.7)
        pg.locator('#s-tiles .tgrid [data-tile]').first.click(); time.sleep(.9)
        if pg.locator('.frow [data-her="m"]').count(): pg.locator('.frow [data-her="m"]').first.click(); chk('picks toggle on step 2')
        U123 = '__fymUx123' in _H; PK = '#sgw [data-spk]' if U123 else '.tray .th button'
        pg.locator('[data-yes="m"]').first.click(); time.sleep(.8); pg.locator(PK).first.click(); time.sleep(.8)
        pg.locator('[data-unpeek]').click(); st = chk('Back to the deck on step 4')
        if 'Tap Add racks once' in st['ctext']: F(tag, 'step 4 still says "Tap Add racks once" with no suitor picked')
        pg.locator(PK).first.click(); time.sleep(.7); pg.locator('.acts.pk [data-mock]' if U123 else '.tray .go[data-mock]').first.click(); time.sleep(1)
        if pg.locator('.frow [data-her="r"]').count(): pg.locator('.frow [data-her="r"]').first.click(); chk('picks toggle on step 5')
        pg.locator('[data-uxback]' if U123 else '[data-back-mats]').first.click(); time.sleep(1)
        if pg.evaluate("document.getElementById('s-mats').getBoundingClientRect().bottom<0||document.getElementById('s-mats').getBoundingClientRect().top>innerHeight"): F(tag, 'Change mat during the tour did not scroll to the mats')
        if pg.evaluate("TOUR.log.length!==new Set(TOUR.log).size"): F(tag, f'tour step repeated: {pg.evaluate("TOUR.log")}')
        print(tag, 'log', pg.evaluate('TOUR.log')); br.close()
    br = p.chromium.launch(); pg = br.new_page(viewport={'width': 390, 'height': 844})
    pg.goto(URL + '#notour'); pg.wait_for_function('window.__imgsReady===true', timeout=90000); time.sleep(2.5)
    if pg.evaluate('TOUR.on||TOUR.offer'): F('notour', '#notour did not keep the tour off')
    pg.goto(URL); pg.wait_for_function('window.__imgsReady===true', timeout=90000)
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_function('TOUR.offer===true', timeout=8000); pg.locator('[data-tour-skip]').click(); time.sleep(.5)
    if pg.evaluate("TOUR.on||TOUR.offer||!!document.getElementById('coach')"): F('offer', 'No thanks did not close the offer')
    pg.reload(); pg.wait_for_function('window.__imgsReady===true', timeout=90000); time.sleep(2.5)
    if pg.evaluate("TOUR.offer"): F('offer', 'offer came back after No thanks')
    br.close()
srv.terminate()
print('FAILS', fails)
sys.exit(1 if fails else 0)
