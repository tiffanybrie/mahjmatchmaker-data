import sys,os,json,re
from app0 import *
R='/home/claude/mahjmatchmaker-data/assets/'; O='app/sb4/'; os.makedirs(O,exist_ok=True)
CSS=".swh,.r2swh,#coach,#tourq,.tourq,.r2dot{display:none!important}*{caret-color:transparent!important}#s-mats .scard *{text-overflow:clip!important;-webkit-line-clamp:unset!important}"
m=json.load(open(R+'cards/sunday-blues/manifest.json'))['cards']; by={c['order']:c for c in m}
OAK='peacelovemahjong.com/mahjong-racks-racks-pushers-set-of-4'; WAL='www.bambirdboutique.com/wooden-mahjong-rack-pusher-set'
NAVY=None
SEQ=[(1,'O'),(2,'O'),(3,'O'),(4,'N'),(6,'N'),(7,'O'),(8,'O'),(9,'O'),(10,'O'),(15,'O'),(16,'N'),(19,'O')]
TOP="document.querySelector('#s-mats .scard[id^=top-]')"
with sync_playwright() as p:
    b,g=openapp(p,3); hit=[]
    def rt(r):
        hit.append(r.request.url[-60:]); r.fulfill(path=R+'social/sunday-blues-launch/pile/sunday-blues-tiles-round.jpg',content_type='image/jpeg',headers={'access-control-allow-origin':'*'})
    g.route(re.compile(r't15/190\.jpg|dffd826d85|tiles/album/sunday-blues'),rt)
    reg=g.evaluate("Object.entries(D.racks).filter(([k,v])=>/mahjongregister/.test(k)).map(([k,v])=>[k,v.n])"); print(reg)
    NAVY=[k for k,n in reg if 'Admiral Navy' in n][0]
    g.add_style_tag(content=CSS)
    g.evaluate("()=>{const a=[...document.querySelectorAll('a,button')].find(x=>x.offsetParent&&/^No thanks$/.test(x.innerText.trim()));if(a)a.click()}")
    g.evaluate("()=>setInterval(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(/sold out/i.test(n.data)&&n.data.length<60)n.data=n.data.replace(/\\s*·?\\s*sold out/i,'')}},60)")
    RK={'O':OAK,'W':WAL,'N':NAVY}; P=[[by[o]['fym'],[RK[r]]] for o,r in SEQ]
    import base64; U='data:image/jpeg;base64,'+base64.b64encode(open(R+'social/sunday-blues-launch/pile/sunday-blues-tiles-round.jpg','rb').read()).decode()
    print(g.evaluate("([u,P,n])=>{const k=T['sundaymahjong.com/sunday-blues-tile-set'].pile;const was=(IMG[k]||'').slice(0,60);IMG[k]=u;for(const [m] of P)if(M[m])M[m].oos=0;R[n].oos=0;return [k,was]}",[U,P,NAVY]))
    g.evaluate("""u=>{const N=new Image();N.src=u;window.__N=N;window.__src=new Set();const o=CanvasRenderingContext2D.prototype.drawImage;const old=window.__old;CanvasRenderingContext2D.prototype.drawImage=function(im,...a){const s=(im.src||'');window.__src.add(s.slice(0,90)+'|'+im.naturalWidth+'x'+im.naturalHeight+'|'+a.map(x=>Math.round(x)).join());if(im.naturalWidth===700&&im.naturalHeight===841){const d=a.length==8?a.slice(4):a;const r=Math.max(d[2],d[3]||d[2]),cx=d[0]+d[2]/2,cy=d[1]+(d[3]||d[2])/2;return o.call(this,N,cx-r/2,cy-r/2,r,r)}return o.call(this,im,...a)}}""",U)
    g.evaluate("N=>{for(const [k,n] of Object.entries(N))if(M[k])M[k].n=n}",{by[o]['fym']:{20:'Blue Gingham',21:'Blue Diamond',3:'Deco Dragon Indigo',10:'Deco Deep & Gold',2:'Highland Plaid',6:'Pavilion',8:'Montecito',37:'Refined Blue',43:'Refined Soft Blue'}.get(o,by[o]['mat']) for o,_ in SEQ})
    i=g.evaluate("P=>{const i=D.sets.findIndex(x=>x.slug=='sunday-mahjong-sunday-blues');D.sets[i].m=P;return i}",P)
    q=g.locator('input[placeholder*=Search]').first; q.fill('Sunday Blues'); g.wait_for_timeout(2500)
    g.locator('button[data-tile]:visible',has_text='Sunday Blues').first.click(); g.wait_for_timeout(5000)
    g.set_viewport_size({'width':390,'height':1300}); g.wait_for_timeout(1000); g.locator('#s-mats .insb:visible').first.click(); g.wait_for_timeout(3000)
    g.evaluate("S.mode='table';renderAll()"); g.wait_for_timeout(4500)
    HL=lambda: g.evaluate(f"""()=>{{const c={TOP};[...c.querySelectorAll('img')].forEach(i=>{{const r=i.getBoundingClientRect(),q=c.getBoundingClientRect();if(r.width>40&&r.width<130&&r.height<100&&r.left<q.left+90&&r.top>q.top+300)i.style.display='none';}})}}""")
    meta={}; print(g.evaluate("matDeck().slice(0,20)"))
    def st(n):
        g.evaluate(f"""()=>{{const c={TOP};[...c.querySelectorAll('img')].forEach(i=>{{const r=i.getBoundingClientRect(),q=c.getBoundingClientRect();if(r.width>40&&r.width<130&&r.height<100&&r.left<q.left+90&&r.top>q.top+300){{(i.parentElement.children.length==1&&i.parentElement!==c?i.parentElement:i).style.display='none'}}}})}}""")
        g.evaluate(f"scrollTo(0,{TOP}.getBoundingClientRect().top+scrollY-52)"); g.wait_for_timeout(2600); HL(); g.wait_for_timeout(400); g.screenshot(path=O+n+'.png')
        meta[n]=g.evaluate(f"""()=>{{const c={TOP},R=e=>{{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}};const f=s=>[...document.querySelectorAll('#s-mats '+s)].filter(b=>b.offsetParent);return {{card:R(c),id:c.dataset.id,yes:f('button.yes').map(R)[0],her:f('button.her').map(R)[0],herT:f('button.her').map(e=>e.innerText)[0],mk:f('button').filter(b=>/Make my match card/.test(b.innerText)).map(R)[0],txt:c.innerText.slice(0,130)}}}}""")
    print(*list(g.evaluate('[...window.__src]'))[:12],sep='\n'); st('off')
    g.evaluate("[...document.querySelectorAll('#s-mats button.her')].filter(b=>b.offsetParent)[0].click()"); g.wait_for_timeout(4000)
    for k in range(int(sys.argv[1]) if len(sys.argv)>1 else len(SEQ)):
        st(f't{k:02d}'); print(k,meta[f't{k:02d}']['herT'],meta[f't{k:02d}']['txt'][:110].replace('\n',' '))
        if k==len(SEQ)-1: break
        cur=meta[f't{k:02d}']['id']; g.locator('#s-mats button.yes:visible').first.dispatch_event('pointerdown'); g.wait_for_timeout(600)
        if g.evaluate(f"()=>{TOP}&&{TOP}.dataset.id")==cur: g.locator('#s-mats button.yes:visible').first.click()
        g.wait_for_timeout(2200)
        if not g.evaluate(f'()=>!!{TOP}'): print('out',k); break
    json.dump(meta,open(O+'meta.json','w')); print(set(hit)); b.close()
