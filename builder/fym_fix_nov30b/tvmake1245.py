"""FYM 1.24.5 (Tiffany Nov 30 5:00pm): in Table view the racks are already on the table, so picking a suitor must not ask for racks again.
In Table view the suitor buttons say 'Make my match card' (uses the racks on the table: the auto colour match, or the rack picked for
that card); 'Change racks' stays as a small option. Up close / Aerial keep 'Add racks' / 'Choose your racks' (no racks shown there).
Usage: python3 tvmake1245.py <index.html>"""
import sys, re
p = sys.argv[1]; h = open(p).read()
def rep(a, b, n=1):
    global h; assert h.count(a) == n, (h.count(a), a[:80]); h = h.replace(a, b)
rep('<div class="acts pk"><button type="button" class="go pkgo" data-tadd="${pk.i}">Add racks ›</button>',
    '<div class="acts pk">${S.mode===\'table\'?`<button type="button" class="go pkgo" data-tmake="${pk.i}">Make my match card ♥</button><button type="button" class="pill" data-tadd="${pk.i}">Change racks</button>`:`<button type="button" class="go pkgo" data-tadd="${pk.i}">Add racks ›</button>`}')
rep('class="big" data-tadd="${pk.i}" style="margin-top:12px">Choose your racks ›</button>',
    'class="big" ${S.mode===\'table\'?\'data-tmake\':\'data-tadd\'}="${pk.i}" style="margin-top:12px">${S.mode===\'table\'?\'Make my match card ♥\':\'Choose your racks ›\'}</button>')
rep('<div class="acts pk"><button type="button" class="go pkgo uxpl" data-mock="${esc(S.peek)}">Choose your racks ›</button>',
    '<div class="acts pk">${S.mode===\'table\'?`<button type="button" class="go pkgo uxpl" data-pmake="${esc(S.peek)}">Make my match card ♥</button><button type="button" class="pill" data-mock="${esc(S.peek)}">Change racks</button>`:`<button type="button" class="go pkgo uxpl" data-mock="${esc(S.peek)}">Choose your racks ›</button>`}')
k = h.rindex('</script>')
h = h[:k] + r"""
/* v1245 Table view: make the card straight from a suitor with the racks already on the table */
document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('[data-tmake],[data-pmake]');if(!t)return;e.preventDefault();e.stopPropagation();
 try{if(t.dataset.tmake!==undefined){const i=+t.dataset.tmake,dm=S.dmat;S.tpeek=null;pairUp(i);const ar=window.R2AUTORACK&&window.R2AUTORACK(D.sets[i].slug,dm);S.rpick=ar?[ar]:[];}
  else{const id=t.dataset.pmake;S.fav=id;if(!S.liked.includes(id))S.liked.push(id);const ar=window.R2AUTORACK&&window.R2AUTORACK(set().slug,id);S.rpick=ar?[ar]:[];S.peek=null;}
  S.rstage=false;S.rch=false;S.made=true;S.view='table';if(S.fmt==='sticker')S.fmt='post';try{trk('card',{mat:S.fav,rack:S.rpick.join(' + '),via:'table-suitor'})}catch(x){}try{acctSaveMatch()}catch(x){}renderAll();jump('s-card');}catch(err){console.error(err)}},true);
""" + h[k:]
h = re.sub(r'Find Your Mat-ch 1\.\d+\.\d+', 'Find Your Mat-ch 1.24.5', h, count=1)
open(p, 'w').write(h); print('ok')
# --- (Tiffany Nov 30 5:01pm) default card size = Story; the app remembers the size and the view you last picked ---
h = open(p).read()
a = "fmt:'fb',hinted:false}"; assert h.count(a) == 1
h = h.replace(a, "fmt:(function(){try{return localStorage.getItem('fym_fmt')||'story'}catch(e){return 'story'}})(),hinted:false}")
h = h.replace("if(!CARD_SIZES[S.fmt])S.fmt='post'", "if(!CARD_SIZES[S.fmt])S.fmt='story'")
n = h.count("S.view=({table:'table',close:'stack',aerial:'tri'})[S.mode]||S.view;")
h = h.replace("S.view=({table:'table',close:'stack',aerial:'tri'})[S.mode]||S.view;", "S.view=LSV()||({table:'table',close:'stack',aerial:'tri'})[S.mode]||S.view;")
h = h.replace("S.made=true;S.view='table';if(S.fmt==='sticker')", "S.made=true;S.view=LSV()||'table';if(S.fmt==='sticker')")
k = h.rindex('</script>')
h = h[:k] + r"""
function LSV(){try{const v=localStorage.getItem('fym_view');return v&&VIEWS.some(x=>x[0]===v)?v:null}catch(e){return null}}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#s-card [data-fmt],#s-card [data-view]');if(!b)return;setTimeout(()=>{try{if(S.fmt&&S.fmt!=='sticker')localStorage.setItem('fym_fmt',S.fmt);if(S.view)localStorage.setItem('fym_view',S.view)}catch(x){}},80);});
""" + h[k:]
open(p, 'w').write(h); print('size/view memory', n)
