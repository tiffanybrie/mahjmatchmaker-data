import sys,os,json,subprocess
from playwright.sync_api import sync_playwright
from mk import spec
SW={'dear-santa':'brand','rackin-rudolph':'brand','nutcracker-ballet':'brand'}
def html(k):
    s=spec(k); s['sw']=SW.get(k,'tile set'); open(f'r-{k}.html','w').write(open('holi.html').read().replace('__SPEC__',json.dumps(s))); return f'r-{k}.html'
def openp(p,k):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e)); g.on('requestfailed',lambda r:print('MISS',r.url[-60:]))
    g.goto('file://'+os.getcwd()+f'/r-{k}.html'); g.evaluate("()=>Promise.all([...document.images].map(i=>i.decode().catch(e=>0)))"); g.evaluate("()=>document.fonts.load('40px C').then(()=>document.fonts.load('40px F')).then(()=>document.fonts.ready)"); return b,g
if __name__=='__main__':
    k=sys.argv[1]
    with sync_playwright() as p:
        if len(sys.argv)<4 or sys.argv[2]=='t': html(k)
        b,g=openp(p,k); st=g.evaluate('STARTS'); tot=g.evaluate('TOTAL')
        if sys.argv[2]=='t':
            print(k,round(tot,2),st); o=f't/{k}'; os.makedirs(o,exist_ok=True); [os.remove(o+'/'+f) for f in os.listdir(o)]
            ts=[float(x) for x in sys.argv[3:]] or [i for i in range(int(tot))]
            for n,t in enumerate(ts): g.evaluate(f'render({t})'); g.screenshot(path=f'{o}/{n:03d}.jpg',type='jpeg',quality=88)
        b.close()
