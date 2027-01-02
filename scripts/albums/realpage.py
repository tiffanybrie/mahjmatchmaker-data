"""Render our block inside the REAL site page (live Sunday Tile Set page, its code block swapped in the response)."""
import sys,re
from playwright.sync_api import sync_playwright
NEW=open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/mahjmatchmaker-data/site/livepatch/sunday-blues-album-jan04/sunday-blues-codeblock.html').read()
def run(w,h,mob,out,parts):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,is_mobile=mob,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Version/18.0 Mobile/15E148 Safari/604.1' if mob else 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36'); g=c.new_page(); g.route('**/script.google.com/**',lambda r:r.abort())
    def sw(r):
        if r.request.resource_type!='document' or 'sunday-tile-set' not in r.request.url: return r.continue_()
        x=r.fetch(); t=x.text(); i=t.rfind('<style>.mm3-rk a',0,t.index('id="sunday-tile-set-album"') if 'id="sunday-tile-set-album"' in t else len(t)); j=t.rfind('ALBUM-FLIP-DEC18 END -->'); 
        if i<0 or j<0: print('SWAP FAILED',x.status,i,j); return r.fulfill(response=x)
        r.fulfill(response=x,body=t[:i]+NEW+t[j+len('ALBUM-FLIP-DEC18 END -->'):])
    g.route('**/sunday-tile-set-mahjong-tile-matches*',sw); g.goto('https://www.mahjmatchmaker.com/sunday-tile-set-mahjong-tile-matches',timeout=90000); g.wait_for_timeout(6000)
    H=g.evaluate("document.documentElement.scrollHeight"); print(w,'width',g.evaluate("document.documentElement.scrollWidth"),'height',H)
    for y in range(0,min(H,parts),600): g.evaluate(f"scrollTo(0,{y})"); g.wait_for_timeout(500)
    g.evaluate("scrollTo(0,0)"); g.wait_for_timeout(600); g.screenshot(path=out,clip={'x':0,'y':0,'width':w,'height':min(H,parts)},full_page=True)
with sync_playwright() as p:
    b=p.chromium.launch(); run(393,852,True,'/tmp/r1.png',5200); run(1280,800,False,'/tmp/r2.png',3000)
