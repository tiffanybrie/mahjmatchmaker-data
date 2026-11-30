import base64,json,os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    pg.goto('http://localhost:8799/fym-v124-8/index.html#notour');pg.wait_for_function('window.__imgsReady===true',timeout=120000)
    rows=pg.evaluate("""async()=>{const f=async u=>{if(!u)return null;if(u.startsWith('data:'))return u;try{const b=await (await fetch(u)).blob();return await new Promise(r=>{const fr=new FileReader();fr.onload=()=>r(fr.result);fr.readAsDataURL(b)})}catch(e){return null}};
      const out=[];for(const s of D.sets.filter(VIS)){const bk=TVD.backs[s.slug];if(!bk)continue;out.push({slug:s.slug,n:s.name,mk:s.maker,b:bk.b,p:await f(bk.p),t:await f(tileFull(s)||pile(s)),src:bk.src||''})}return out}""")
    meta=[]
    for r in rows:
        for k in ('p','t'):
            u=r[k]
            if not u: continue
            ext='webp' if 'webp' in u[:30] else ('png' if 'png' in u[:30] else 'jpg')
            fn=f"{r['slug']}_{k}.{ext}";open('/tmp/backs/'+fn,'wb').write(base64.b64decode(u.split(',')[1]));r[k]=fn
        meta.append(r)
    json.dump(meta,open('/tmp/backs/meta.json','w'));print(len(meta))
    print(pg.evaluate("()=>[D.sets.filter(VIS).length,D.sets.filter(VIS).filter(s=>!TVD.backs[s.slug]).length]"))
    b.close()
