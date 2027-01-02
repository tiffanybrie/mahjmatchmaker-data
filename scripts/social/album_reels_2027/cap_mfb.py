import sys,os,json,re
from app59 import *
R='/home/claude/mahjmatchmaker-data/assets/'; O='app/mfb/'; os.makedirs(O,exist_ok=True)
CSS=".swh,.r2swh,#coach,#tourq,.tourq,.r2dot{display:none!important}*{caret-color:transparent!important}#s-mats .scard *{text-overflow:clip!important;-webkit-line-clamp:unset!important}"
m=json.load(open(R+'cards/mod-french-blue/manifest.json'))['cards']; by={c['order']:c for c in m}
OAK='peacelovemahjong.com/mahjong-racks-racks-pushers-set-of-4'; WAL='www.bambirdboutique.com/wooden-mahjong-rack-pusher-set'
NAVY=None
SEQ=[(1,'G'),(3,'C'),(4,'O'),(2,'O'),(5,'G'),(6,'O'),(7,'G'),(8,'O'),(10,'G'),(12,'O')]
TOP="document.querySelector('#s-mats .scard[id^=top-]')"
with sync_playwright() as p:
    b,g=openapp(p,3); hit=[]
    GR='plm:Dark Green'; CHA='plm:Chartreuse'
    pass
    g.add_style_tag(content=CSS)
    g.evaluate("()=>{const a=[...document.querySelectorAll('a,button')].find(x=>x.offsetParent&&/^No thanks$/.test(x.innerText.trim()));if(a)a.click()}")
    g.evaluate("()=>setInterval(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(/sold out/i.test(n.data)&&n.data.length<60)n.data=n.data.replace(/\\s*·?\\s*sold out/i,'')}},60)")
    RK={'O':OAK,'G':GR,'C':CHA}; P=[[by[o]['fym'],[RK[r]]] for o,r in SEQ]
    g.evaluate("P=>{for(const [m] of P)if(M[m])M[m].oos=0}",P)
    g.evaluate("N=>{for(const [k,n] of Object.entries(N))if(M[k])M[k].n=n}",{by[o]['fym']:by[o]['mat'] for o,_ in SEQ})
    i=g.evaluate("P=>{const i=D.sets.findIndex(x=>x.slug=='peace-love-mahjong-mod-french-blue');D.sets[i].m=P;return i}",P)
    q=g.locator('input[placeholder*=Search]').first; q.fill('Mod French Blue'); g.wait_for_timeout(2500)
    g.locator('button[data-tile]:visible',has_text='Mod French Blue').first.click(); g.wait_for_timeout(5000)
    g.set_viewport_size({'width':390,'height':1300}); g.wait_for_timeout(1000); g.locator('#s-mats .insb:visible').first.click(); g.wait_for_timeout(3000)
    g.evaluate("S.mode='table';renderAll()"); g.wait_for_timeout(4500)
    HL=lambda: g.evaluate(f"""()=>{{const c={TOP};[...c.querySelectorAll('img')].forEach(i=>{{const r=i.getBoundingClientRect(),q=c.getBoundingClientRect();if(r.width>18&&r.width<130&&r.height<100&&r.left<q.left+45&&r.top>q.top+300)i.style.display='none';}})}}""")
    meta={}; print(g.evaluate("matDeck().slice(0,20)"))
    def st(n):
        g.evaluate(f"""()=>{{const c={TOP};[...c.querySelectorAll('img')].forEach(i=>{{const r=i.getBoundingClientRect(),q=c.getBoundingClientRect();if(r.width>18&&r.width<130&&r.height<100&&r.left<q.left+45&&r.top>q.top+300){{(i.parentElement.children.length==1&&i.parentElement!==c?i.parentElement:i).style.display='none'}}}})}}""")
        g.evaluate(f"scrollTo(0,{TOP}.getBoundingClientRect().top+scrollY-52)"); g.wait_for_timeout(2600); HL(); g.wait_for_timeout(400); g.screenshot(path=O+n+'.png')
        meta[n]=g.evaluate(f"""()=>{{const c={TOP},R=e=>{{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}};const f=s=>[...document.querySelectorAll('#s-mats '+s)].filter(b=>b.offsetParent);return {{card:R(c),id:c.dataset.id,yes:f('button.yes').map(R)[0],her:f('button.her').map(R)[0],herT:f('button.her').map(e=>e.innerText)[0],mk:f('button').filter(b=>/Make my match card/.test(b.innerText)).map(R)[0],txt:c.innerText.slice(0,130)}}}}""")
    st('off')
    g.evaluate("[...document.querySelectorAll('#s-mats button.her')].filter(b=>b.offsetParent)[0].click()"); g.wait_for_timeout(4000)
    for k in range(int(sys.argv[1]) if len(sys.argv)>1 else len(SEQ)):
        st(f't{k:02d}'); print(k,meta[f't{k:02d}']['herT'],meta[f't{k:02d}']['txt'][:110].replace('\n',' '))
        if k==len(SEQ)-1: break
        cur=meta[f't{k:02d}']['id']; g.locator('#s-mats button.yes:visible').first.dispatch_event('pointerdown'); g.wait_for_timeout(600)
        if g.evaluate(f"()=>{TOP}&&{TOP}.dataset.id")==cur: g.locator('#s-mats button.yes:visible').first.click()
        g.wait_for_timeout(2200)
        if not g.evaluate(f'()=>!!{TOP}'): print('out',k); break
    json.dump(meta,open(O+'meta.json','w')); print(set(hit)); b.close()
