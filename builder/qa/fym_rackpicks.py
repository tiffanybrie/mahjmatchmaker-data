import sys,json
from playwright.sync_api import sync_playwright
ver=sys.argv[1]; js=open(sys.argv[2]).read() if len(sys.argv)>2 else ''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto(f'http://localhost:8799/{ver}/index.html#notour');pg.wait_for_function('window.__imgsReady===true',timeout=120000)
    if js: pg.evaluate(js)
    r=pg.evaluate("""()=>{S.door='mat';S.blk='Oh My Mahjong';const mat='www.ohmymahjong.com/starling-mat-in-tube';
      return D.sets.filter(s=>s.maker==='Oh My Mahjong'&&VIS(s)).map(s=>{const k=TVPICK(s.slug,mat);return [s.name,(TVD.backs[s.slug]||{}).b,k&&R[k].n]})}""")
    for x in r: print(x)
    b.close()
