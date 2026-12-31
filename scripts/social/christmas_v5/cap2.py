import sys,os,json,re
from app0 import *
SETS={'dear-santa':('Anders Ruff','Dear Santa'),'rackin-rudolph':('Hip Hip Mahjong',"Rackin' Rudolph"),'nutcracker-ballet':('Mahj Squad','Nutcracker Ballet'),'holly-jolly-red':('Holly Jolly','Rudolph Red'),'holly-jolly-green':('Holly Jolly','Grinch Green'),'holly-jolly-pink':('Holly Jolly','Sugarplum Pink'),'sunday-mahjong-december-1994':('December 1994','December 1994'),'tinselle-emerald':('Tinselle','Emerald Green'),'tinselle-ruby':('Tinselle','Ruby Red'),'nivalee-blue':('Nivalee','Glacier Blue'),'cmc-apres-ski':('Après Ski','Après Ski Club')}
CSS=".swh,.r2swh,#coach,#tourq,.tourq,.r2dot{display:none!important}*{caret-color:transparent!important}input{text-decoration:none!important}"
def cap(p,slug):
    q,bt=SETS[slug]; key=slug.replace('sunday-mahjong-',''); O=f'app/{key}/'; os.makedirs(O,exist_ok=True); b,g=openapp(p,3); meta={}
    g.evaluate("()=>{const a=[...document.querySelectorAll('a,button')].find(x=>x.offsetParent&&/^No thanks$/.test(x.innerText.trim()));if(a)a.click()}"); g.add_style_tag(content=CSS); g.evaluate("document.querySelectorAll('input').forEach(i=>i.spellcheck=false)")
    g.wait_for_timeout(1200); g.screenshot(path=O+'start.png')
    g.evaluate("()=>setInterval(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(/sold out/i.test(n.data)&&n.data.length<60)n.data=n.data.replace(/\\s*·?\\s*sold out/i,'')}},60)")
    i=g.locator('input[placeholder*=Search]').first; i.click(); g.wait_for_timeout(700)
    Y=None
    for n,c in enumerate(q):
        i.type(c); g.wait_for_timeout(1300 if n==len(q)-1 else 450)
        g.evaluate("()=>{const e=[...document.querySelectorAll('input')].find(x=>/Search/.test(x.placeholder)&&x.offsetParent);e.spellcheck=false;scrollTo(0,e.getBoundingClientRect().top+scrollY-200)}"); g.wait_for_timeout(500 if n<len(q)-1 else 3000)
        g.screenshot(path=O+f'type{n:02d}.png'); meta.setdefault('sy',[]).append(i.bounding_box()['y'])
    meta['nt']=len(q); meta['search']=i.bounding_box()
    t=g.locator('button[data-tile]:visible',has_text=bt)
    t=[x for x in t.all() if D_ok(x)][0] if False else t.first
    meta['tile']=t.bounding_box(); o=json.load(open(O+'meta.json')); o['tile']=meta['tile']; o['search']=meta['search']; o['sy']=meta['sy']; json.dump(o,open(O+'meta.json','w'),indent=0); print(slug,o['tile']); b.close()
if __name__=='__main__':
    with sync_playwright() as p:
        for s in sys.argv[1:]: cap(p,s)
