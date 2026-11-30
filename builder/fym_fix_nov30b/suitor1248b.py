"""FYM 1.24.8 part 2 (Tiffany Nov 30 5:19-5:25pm):
(1) a hearted suitor keeps the racks that were on the table when she hearted it (S.srk slug|mat), in both doors;
    'Make my match card' and the suitor view use them; Change racks updates them.
(2) Dandy's big photo = the album pile at the same zoom as every other set, ring removed (outside of the circle
    filled by reflecting the photo), so Table view's tile circle matches the others.
(3) gate fixes: swap-sheet text keeps 'Same brand as my <x>' (wraps now); click hook safe on non-Elements; footer 1.24.8.
usage: suitor1248b.py <index.html> <dandy_fix.jpg>"""
import sys,json,base64,io,re
from PIL import Image
p,dj=sys.argv[1],sys.argv[2];h=open(p).read()
o="const key=s.slug+'|'+mat;if(TV.rack&&TV.rackKey===key&&rackOK(TV.rack,s))return TV.rack;"
assert h.count(o)==1
h=h.replace(o,o+"const SV=S.srk&&S.srk[key];if(SV&&rackOK(SV,s))return SV;/*v1248b: the racks she hearted it with*/")
o="TV.rack=k;TV.rackKey=(s?s.slug:'')+'|'+(S.fav||S.dmat||'');"
assert h.count(o)==1
h=h.replace(o,o+"try{if(S.srk&&S.srk[TV.rackKey])S.srk[TV.rackKey]=k}catch(e){}")
h=h.replace("Only ${esc(BD(b))} (same as my ${w})","Same brand as my ${w}: ${esc(BD(b))}")
h=h.replace("const t=e.target.closest&&e.target.closest('[data-dmat],[data-dchange],[data-door],[data-restart],[data-startover]');if(!t)return;if(t.matches(","const t=e.target&&e.target.closest&&e.target.closest('[data-dmat],[data-dchange],[data-door],[data-restart],[data-startover]');if(!t||!t.matches)return;if(t.matches(")
i=h.index('const D=')+8;D,end=json.JSONDecoder().raw_decode(h[i:]);end+=i
dan=next(s for s in D['sets'] if s['slug']=='dandy');td=D['tiles'][dan['tile']]
im=Image.open(dj).convert('RGB');b=io.BytesIO();im.save(b,'JPEG',quality=86);td['full']='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
b=io.BytesIO();im.resize((300,300),Image.LANCZOS).save(b,'WEBP',quality=72);pile='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
h=h[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+h[end:]
js="""<script>/* v1248b suitor racks */(function(){S.srk=S.srk||{};IMG['p1246dandy']=%s;
const RK=(slug,mat)=>{try{return window.R2AUTORACK?window.R2AUTORACK(slug,mat):null}catch(e){return null}};
const _td=tdecide;tdecide=function(yes){try{const q=tq();if(yes&&q.length&&S.dmat){const s=D.sets[q[0].i],k=RK(s.slug,S.dmat);if(k)S.srk[s.slug+'|'+S.dmat]=k}}catch(e){}return _td.apply(this,arguments)};
const _d=decide;decide=function(k,yes){try{if(k==='m'&&yes&&S.set!=null){const q=queue('m');if(q.length){const s=D.sets[S.set],r=RK(s.slug,q[0]);if(r)S.srk[s.slug+'|'+q[0]]=r}}}catch(e){}return _d.apply(this,arguments)};
})();</script>"""%json.dumps(pile)
j=h.rindex('</body>');h=h[:j]+js+h[j:]
h=re.sub(r'Find Your Mat-ch 1\.\d+\.\d+','Find Your Mat-ch 1.24.8',h,count=1)
open(p,'w').write(h);print('ok')
