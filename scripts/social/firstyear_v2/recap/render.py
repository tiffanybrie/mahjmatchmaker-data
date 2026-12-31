import json,sys,os,random,subprocess,math
from playwright.sync_api import sync_playwright
W='/home/claude/w/reel/'; o=list(json.load(open('/home/claude/w/still/order.json')))
wall=o+['holx1','holx2']
non=['tortoise','jade','deco-indigo','sunday-tile-set','malachite','brownstone-bloom','deco-lagoon','deco-mulberry']
first=['papaya-spritz','tortoise','lola','jade','nantucket','deco-indigo','pippa','sunday-tile-set','amara','malachite','solara','brownstone-bloom','seabreeze','deco-lagoon','limoncello','deco-mulberry','gemma','sadie-jane','heritage','beaumont','juniper','year-of-the-goat','oasis']
H=['dear-santa','nivalee-blue','nutcracker-ballet','tinselle-ruby','cmc-apres-ski','holly-jolly-pink','rackin-rudolph','tinselle-emerald','holly-jolly-red','december-1994','mahj-pit-merry-merry','holly-jolly-green']
h=open(W+'reel.html').read().replace('__SEQ__',open(W+'seq.json').read()).replace('__ORDER__',json.dumps(['c-'+k for k in o if k!='cypress-forest']+['h-holly-jolly-pink','h-tinselle-ruby','h-holly-jolly-red'])).replace('__HOL__',json.dumps(H)).replace('__FLIP__',json.dumps(first))
open(W+'r.html','w').write(h)
def go(times,out,scale=1,q=95):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920}); 
        g.on('pageerror',lambda e:print('ERR',e)); g.goto('file://'+W+'r.html'); g.evaluate("()=>Promise.all([...document.images].map(i=>i.decode().catch(e=>console.log(i.src))))"); g.evaluate("()=>document.fonts.load('40px C').then(()=>document.fonts.load('40px F')).then(()=>document.fonts.ready)")
        print(g.evaluate('[TOTAL,STARTS]')) if times is None or out.endswith('t') else None
        for n,t in times: g.evaluate(f'render({t})'); g.screenshot(path=f'{out}/{n:05d}.jpg',type='jpeg',quality=q)
        b.close()
if __name__=='__main__':
    if sys.argv[1]=='t':
        os.makedirs(W+'t',exist_ok=True); [os.remove(W+'t/'+f) for f in os.listdir(W+'t')]; go([(i,float(x)) for i,x in enumerate(sys.argv[2:])],W+'t')
    else:
        i,n,N=map(int,sys.argv[2:5]); go([(k,k/30) for k in range(N) if k*n//N==i],W+'f')
