import sys,os,json,re
from app0 import *
from cards import NM,nm,S as SS
SETS={s:(nm(s).replace('é','e').replace('ê','e').replace(' 2.0',''),nm(s)) for s in SS}
CSS=".swh,.r2swh,#coach,#tourq,.tourq,.r2dot{display:none!important}*{caret-color:transparent!important}input{text-decoration:none!important}"
def cap(p,slug):
    q,bt=('Sunday Blues','Sunday Blues'); key='sunday-blues'; O=f'app/{key}/'; os.makedirs(O,exist_ok=True); b,g=openapp(p,3); meta={}
    g.evaluate("()=>{const a=[...document.querySelectorAll('a,button')].find(x=>x.offsetParent&&/^No thanks$/.test(x.innerText.trim()));if(a)a.click()}"); g.add_style_tag(content=CSS); g.evaluate("document.querySelectorAll('input').forEach(i=>i.spellcheck=false)")
    g.wait_for_timeout(1200); g.screenshot(path=O+'start.png')
    g.evaluate("()=>setInterval(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(/sold out/i.test(n.data)&&n.data.length<60)n.data=n.data.replace(/\\s*·?\\s*sold out/i,'')}},60)")
    P=json.load(open('sb_picks.json')); print(g.evaluate("P=>{const s=D.sets.find(x=>x.slug=='sunday-mahjong-sunday-blues');s.m=P.filter(x=>M[x[0]]);return [s.m.length,P.filter(x=>!M[x[0]]).map(x=>x[0])]}",P)); i=g.locator('input[placeholder*=Search]').first; i.click(); g.wait_for_timeout(700)
    Y=None
    for n,c in enumerate(q):
        i.type(c); g.wait_for_timeout(1300 if n==len(q)-1 else 450)
        g.evaluate("()=>{const e=[...document.querySelectorAll('input')].find(x=>/Search/.test(x.placeholder)&&x.offsetParent);e.spellcheck=false;scrollTo(0,e.getBoundingClientRect().top+scrollY-200)}"); g.wait_for_timeout(500 if n<len(q)-1 else 3000)
        g.screenshot(path=O+f'type{n:02d}.png'); meta.setdefault('sy',[]).append(i.bounding_box()['y'])
    meta['nt']=len(q); meta['search']=i.bounding_box()
    ix=g.evaluate('s=>D.sets.findIndex(x=>x.slug===s)',slug); t=g.locator(f'button[data-tile="{ix}"]:visible').first
    if not t.count(): t=g.locator('button[data-tile]:visible',has_text=bt).first
    meta['label']=t.inner_text()
    meta['tile']=t.bounding_box(); t.click(); g.wait_for_timeout(5000)
    g.set_viewport_size({'width':390,'height':1300}); g.wait_for_timeout(1000)
    g.locator('#s-mats .insb:visible').first.click(); g.wait_for_timeout(3500)
    meta['deck']=g.evaluate("matDeck().slice(0,6)"); meta['set']=g.evaluate("D.sets[S.set].slug")
    # up close, tile band + mat together
    g.evaluate("S.mode='close';renderAll()"); g.wait_for_timeout(4500)
    TOP="document.querySelector('#s-mats .scard[id^=top-]')"
    def st(name,off):
        g.evaluate(f"scrollTo(0,{TOP}.getBoundingClientRect().top+scrollY-{off})"); g.wait_for_timeout(3500)
        r=g.evaluate(f"""()=>{{const c={TOP},R=e=>{{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}};const f=s=>[...document.querySelectorAll('#s-mats '+s)].filter(b=>b.offsetParent);return {{card:R(c),id:c.dataset.id,yes:f('button.yes').map(R)[0],no:f('button.no').map(R)[0],her:f('button.her').map(R)[0],imgs:[...c.querySelectorAll('img')].map(i=>i.naturalWidth),txt:c.innerText.slice(0,120)}}}}"""); g.screenshot(path=O+name+'.png'); meta[name]=r; return r
    BAD=re.compile('Persimmon|Orange|Sold out|Retired|Tigre|Corner view|Splash|Mahjong Studios|Mahjong Row|Marigold|Not available',re.I); seen=[]
    g.evaluate("S.mode='table';renderAll()"); g.wait_for_timeout(4500); k=0
    for tr in range(14):
        r=st(f'table{k}',52) if g.evaluate('()=>!!'+TOP) else None
        if r is None: print('deck ran out', k); break
        print(k,r['txt'][:90].replace('\n',' '))
        ok=not BAD.search(r['txt']) and not g.evaluate('k=>!!(M[k]&&M[k].hol)',r['id']) and (k==0 or r['id']!=meta[f'table{k-1}']['id'])
        if ok: k+=1
        if k==4: break
        cur=r['id']; g.locator('#s-mats button.no:visible').first.dispatch_event('pointerdown'); g.wait_for_timeout(500)
        if g.evaluate(TOP+".dataset.id")==cur: g.locator('#s-mats button.no:visible').first.click()
        g.wait_for_timeout(3000)
    meta['n']=k
    g.evaluate('S.seen={};S.hist=[];renderAll()'); g.wait_for_timeout(1500); g.evaluate("[...document.querySelectorAll('#s-mats button.her')].filter(b=>b.offsetParent)[0].click()"); g.wait_for_timeout(4000); st('picks',52); g.evaluate("S.mode='close';renderAll()"); g.wait_for_timeout(4500); st('close0',215)
    json.dump(meta,open(O+'meta.json','w'),indent=0); print(slug,meta['set'],[meta[f'table{k}']['id'].split('/')[-1][:34] for k in range(meta['n'])],[re.sub('.*shown:.(.*?).Change.*',r'\\1',meta[f'table{k}']['txt'],flags=re.S) for k in range(meta['n'])],meta['picks']['txt'][:40].replace('\n',' ')); b.close()
if __name__=='__main__':
    with sync_playwright() as p:
        for s in sys.argv[1:]: cap(p,s)
