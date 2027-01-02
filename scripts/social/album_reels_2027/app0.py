import json
from playwright.sync_api import sync_playwright
U='https://www.mahjmatchmaker.com/fymapp'
def openapp(p,scale=3):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':790},device_scale_factor=scale,is_mobile=True,has_touch=True); c.route('**/script.google.com/**',lambda r:r.abort()); c.route('**/*google-analytics*/**',lambda r:r.abort()); g=c.new_page()
    H=open('/home/claude/w/x/fym.html').read(); g.route(U,lambda r:r.fulfill(body=H,content_type='text/html; charset=utf-8')); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.goto(U,wait_until='load',timeout=120000); g.wait_for_timeout(9000); return b,g
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=openapp(p,2); g.screenshot(path='app.png')
        print(g.evaluate("D.sets.map((s,i)=>[i,s.slug,s.n||s.name||'']).filter(x=>/santa|rudolph|holly|tinselle|nivalee|nutcracker|1994|apres|spirit/i.test(x.join(' ')))"))
        print(g.evaluate("[Object.keys(S).join(),Object.keys(D).join(),D.sets.length,D.mats&&Object.keys(D.mats).length,typeof matDeck]"))
        print(g.evaluate("document.body.innerText")[:1800]); b.close()
