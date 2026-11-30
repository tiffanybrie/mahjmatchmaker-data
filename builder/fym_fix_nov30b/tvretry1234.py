"""FYM 1.23.4: Table view never keeps a blank mat (Tiffany Nov 30 1:08pm: Starling -> Amara showed a blank mat labelled Starling, on her phone).
Cause (as far as can be seen; it does not happen in desktop Chromium): load() caches a FAILED image as null forever (IC[src]) and does not retry
inline data: photos, and tableURL() caches the finished table even when its mat image failed, so one failed decode on a phone
(memory pressure with many big photos open) stays blank for the whole session. Fix: (1) load() retries a failed photo once after 400ms
(data: and web) and forgets a failure, so the next draw tries again; (2) render() notes a table drawn with no mat photo and tableURL()
drops it from its cache, so the next draw tries again. Usage: python3 tvretry1234.py <index.html>"""
import sys
p = sys.argv[1]; h = open(p).read()
a = "const go=(u,again)=>{const i=new Image();if(web)i.crossOrigin='anonymous';i.onload=()=>r(i);i.onerror=()=>{if(web&&!again)go(u+(u.includes('?')?'&':'?')+'cors=1',true);else r(null)};i.src=u};go(src,false)});return IC[src]}"
b = "const go=(u,again)=>{const i=new Image();if(web)i.crossOrigin='anonymous';i.onload=()=>r(i);i.onerror=()=>{if(!again)setTimeout(()=>go(web?u+(u.includes('?')?'&':'?')+'cors=1':u,true),400);else{delete IC[src];r(null)}};i.src=u};go(src,false)});return IC[src]}/* v1234: retry once, never keep a failure */"
assert h.count(a) == 1; h = h.replace(a, b)
a = "const oc=document.createElement('canvas');oc.width=oc.height=N;const c=oc.getContext('2d');c.imageSmoothingQuality='high';"
assert h.count(a) == 1; h = h.replace(a, "if(!mi)TVMISS.add(mat);" + a)
a = "  const p=render(x.mat,x.s,x.rack,x.corner,N,x.rack2);cput(key,p,N>2000?3:36);return p}"
b = "  const p=render(x.mat,x.s,x.rack,x.corner,N,x.rack2).then(v=>{if(TVMISS.delete(x.mat))CACHE.delete(key);return v});cput(key,p,N>2000?3:36);return p}"
assert h.count(a) == 1; h = h.replace(a, b)
a = "async function render(mat,s,rack,corner,N,rack2){"
assert h.count(a) == 1; h = h.replace(a, "const TVMISS=new Set();" + a)
open(p, 'w').write(h); print('ok')
