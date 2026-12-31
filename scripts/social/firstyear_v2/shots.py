from lib import app
W=['amara','solara','limoncello','jade','oasis','juniper','osler','preppy-soiree','gemma','sadie-jane','lagoon','jasmine']
with app() as (pg,f):
    for w in W:
        r=f.evaluate("""async(w)=>{const i=D.sets.findIndex(x=>x.slug===w);try{TOUR.on=false}catch(e){};S.set=i;S.tilesOpen=false;S.mode='table';S.her=true;S.fav=null;S.rstage=false;S.rpick=[];S.peek=null;S.seen={};renderAll();await new Promise(r=>setTimeout(r,2500));
        const c=document.querySelector('#s-mats .scard[id^=top-]');const y=c.getBoundingClientRect().top+scrollY-78;window.scrollTo(0,y);await new Promise(r=>setTimeout(r,2500));const q=c.getBoundingClientRect();return [q.x,q.y,q.width,q.height]}""",w)
        pg.screenshot(path=f't/{w}.png'); print(w,r)
