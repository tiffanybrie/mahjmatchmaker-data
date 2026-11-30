"""FYM 1.23.8: mat door tile suitors = the same tiled shortlist grid the tiles door got (Tiffany Nov 30 1:08pm note 2: the mat side still had
the old tiny '38 SUITORS swipe for more' strip). Usage: python3 tgrid1238.py <index.html>"""
import sys
p = sys.argv[1]; h = open(p).read()
a = h.find(' const tray=`<div class="tray ttr" id="ttray">'); b = h.find('\n el.innerHTML=lock+doorBtns()', a); assert a > 0 and b > a
new = r""" const tray=L.length?`<div class="sgw" id="ttray"><h3 class="sgh">Your shortlist (${L.length})</h3><p class="sgp">Tap one to see it on your mat.</p><div class="sgrid">${L.slice().reverse().map(i=>`<button type="button" class="sgc${S.tpeek===i?' on':''}" data-tpk="${i}" aria-pressed="${S.tpeek===i}"><span class="sgi"><img src="${pile(D.sets[i])}" alt="" loading="lazy">${S.tpeek===i?'<span class="sgon">Showing ✓</span>':''}</span><b>${esc(D.sets[i].name)}</b><small>${esc(BDN(D.sets[i].maker||''))}</small></button>`).join('')}</div>${pk?`<button type="button" class="big" data-tadd="${pk.i}" style="margin-top:12px">Choose your racks ›</button>`:''}</div>`:`<div class="sgw" id="ttray"><h3 class="sgh">Your shortlist</h3><p class="sgp">${q.length>1?'Swipe right':'Tap ♥'} on tile sets you like. They’ll wait here so you can see each one on your mat.</p></div>`;"""
h = h[:a] + new + h[b:]
h = h.replace('Round 2g design preview (draft, not live)', 'Find Your Mat-ch 1.23.8')
h = h.replace('</script>', "document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#ttray [data-tpk]');if(!b)return;setTimeout(()=>{const c=document.querySelector('#s-tiles .cmp');if(c)c.scrollIntoView({block:'start',behavior:'smooth'});},60);});\n</script>", 1) if False else h
k = h.rindex('</script>'); h = h[:k] + "\ndocument.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#ttray [data-tpk]');if(!b)return;setTimeout(()=>{const c=document.querySelector('#s-tiles .cmp');if(c){const y=c.getBoundingClientRect().top+window.scrollY-70;window.scrollTo({top:y,behavior:'smooth'});}},80);});\n" + h[k:]
open(p, 'w').write(h); print('ok')
