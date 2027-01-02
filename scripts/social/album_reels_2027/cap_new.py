import sys,os,json,re
from app59 import *
R='/home/claude/mahjmatchmaker-data/assets/'; K=sys.argv[1]; E=json.load(open('newsets.json'))[K]; O=f'app/{K}/'; os.makedirs(O,exist_ok=True)
CSS=".swh,.r2swh,#coach,#tourq,.tourq,.r2dot{display:none!important}*{caret-color:transparent!important}#s-mats .scard *{text-overflow:clip!important;-webkit-line-clamp:unset!important}"
m=json.load(open(R+f'cards/{K}/manifest.json'))['cards']; by={c['order']:c for c in m}
OAK='peacelovemahjong.com/mahjong-racks-racks-pushers-set-of-4'; WAL='www.bambirdboutique.com/wooden-mahjong-rack-pusher-set'
NAVY=None
SEQ=E['seq']   # [album order, rack id in the app or null] : her top picks, the brand's own mats first
TOP="document.querySelector('#s-mats .scard[id^=top-]')"
with sync_playwright() as p:
    b,g=openapp(p,3); hit=[]
    GR='plm:Dark Green'; CHA='plm:Chartreuse'
    pass
    g.add_style_tag(content=CSS)
    g.evaluate("()=>{const a=[...document.querySelectorAll('a,button')].find(x=>x.offsetParent&&/^No thanks$/.test(x.innerText.trim()));if(a)a.click()}")
    g.evaluate("()=>setInterval(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(/sold out/i.test(n.data)&&n.data.length<60)n.data=n.data.replace(/\\s*·?\\s*sold out/i,'')}},60)")
    P=[[by[o]['fym'],[r] if r else []] for o,r in SEQ]
    g.evaluate("P=>{for(const [m] of P)if(M[m])M[m].oos=0}",P)
    g.evaluate("N=>{for(const [k,n] of Object.entries(N))if(M[k])M[k].n=n}",{by[o]['fym']:E.get('short',{}).get(str(o),by[o]['mat']) for o,_ in SEQ})
    i=g.evaluate("P=>{const i=D.sets.findIndex(x=>x.slug=='"+E['app_slug']+"');D.sets[i].m=P;return i}",P)
    meta={}; g.evaluate("document.querySelectorAll('input').forEach(i=>i.spellcheck=false)"); g.wait_for_timeout(1200); g.screenshot(path=O+'start.png')
    q=g.locator('input[placeholder*=Search]').first; q.click(); g.wait_for_timeout(700); W=E['name']
    for n,c in enumerate(W):
        q.type(c); g.wait_for_timeout(1300 if n==len(W)-1 else 450)
        g.evaluate("()=>{const e=[...document.querySelectorAll('input')].find(x=>/Search/.test(x.placeholder)&&x.offsetParent);scrollTo(0,e.getBoundingClientRect().top+scrollY-200)}"); g.wait_for_timeout(500 if n<len(W)-1 else 3000)
        g.screenshot(path=O+f'type{n:02d}.png'); meta.setdefault('sy',[]).append(q.bounding_box()['y'])
    meta['nt']=len(W); meta['search']=q.bounding_box(); T0=g.locator('button[data-tile]:visible',has_text=E['name']).first; meta['tile']=T0.bounding_box(); T0.click(); g.wait_for_timeout(5000)
    g.set_viewport_size({'width':390,'height':1300}); g.wait_for_timeout(1000); g.locator('#s-mats .insb:visible').first.click(); g.wait_for_timeout(3000)
    g.evaluate("S.mode='table';renderAll()"); g.wait_for_timeout(4500)
    HL=lambda: g.evaluate(f"""()=>{{const c={TOP};[...c.querySelectorAll('img')].forEach(i=>{{const r=i.getBoundingClientRect(),q=c.getBoundingClientRect();if(r.width>18&&r.width<130&&r.height<100&&r.left<q.left+45&&r.top>q.top+300)i.style.display='none';}})}}""")
    print(g.evaluate("matDeck().slice(0,20)"))
    def st(n):
        g.evaluate(f"""()=>{{const c={TOP};[...c.querySelectorAll('img')].forEach(i=>{{const r=i.getBoundingClientRect(),q=c.getBoundingClientRect();if(r.width>18&&r.width<130&&r.height<100&&r.left<q.left+45&&r.top>q.top+300){{(i.parentElement.children.length==1&&i.parentElement!==c?i.parentElement:i).style.display='none'}}}})}}""")
        g.evaluate(f"scrollTo(0,{TOP}.getBoundingClientRect().top+scrollY-52)"); g.wait_for_timeout(2600); HL(); g.wait_for_timeout(400); g.screenshot(path=O+n+'.png')
        meta[n]=g.evaluate(f"""()=>{{const c={TOP},R=e=>{{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}};const f=s=>[...document.querySelectorAll('#s-mats '+s)].filter(b=>b.offsetParent);return {{card:R(c),id:c.dataset.id,yes:f('button.yes').map(R)[0],her:f('button.her').map(R)[0],herT:f('button.her').map(e=>e.innerText)[0],mk:f('button').filter(b=>/Make my match card/.test(b.innerText)).map(R)[0],txt:c.innerText.slice(0,130)}}}}""")
    print('COUNTS',g.evaluate("[D.sets.length,Object.keys(M).length]"))
    for k in range(4):
        st(f'table{k}'); print(k,meta[f'table{k}']['herT'],meta[f'table{k}']['txt'][:90].replace('\n',' '))
        if k==3: break
        cur=meta[f'table{k}']['id']; g.locator('#s-mats button.yes:visible').first.dispatch_event('pointerdown'); g.wait_for_timeout(600)
        if g.evaluate(f"()=>{TOP}&&{TOP}.dataset.id")==cur: g.locator('#s-mats button.yes:visible').first.click()
        g.wait_for_timeout(2200)
    meta['n']=4; g.evaluate('S.seen={};S.hist=[];renderAll()'); g.wait_for_timeout(1500); g.evaluate("[...document.querySelectorAll('#s-mats button.her')].filter(b=>b.offsetParent)[0].click()"); g.wait_for_timeout(4000); st('picks')
    g.evaluate("S.mode='close';renderAll()"); g.wait_for_timeout(5000); g.evaluate(f"scrollTo(0,{TOP}.getBoundingClientRect().top+scrollY-215)"); g.wait_for_timeout(3000); g.screenshot(path=O+'close0.png')
    json.dump(meta,open(O+'meta.json','w')); print(set(hit)); b.close()
