"""Rebuild the tile backs review page (claude.ai/artifact/PW8ukJNHs2U3XhwaejpUKq) data from /tmp/backs/meta2.json + flags.
usage: backs_review_page.py <page index.html> <flags.py> [fixed-label slug ...]"""
import json,base64,io,re,sys,os
from PIL import Image
page,flags=sys.argv[1],sys.argv[2];exec(open(flags).read())
FIX={}
lab=None
for a in sys.argv[3:]:
    if a.startswith('1.'): lab=a
    else: FIX[a]=lab
meta=json.load(open('/tmp/backs/meta2.json'))
A='/home/claude/mahjmatchmaker-data/assets/table-view/backs/'
def du(im,q=70):
    b=io.BytesIO();im.save(b,'WEBP',quality=q);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
rows=[]
for r in meta:
    try:
        t=Image.open('/tmp/backs/'+r['t']).convert('RGB');s=min(t.size);t=t.crop(((t.width-s)//2,(t.height-s)//2,(t.width+s)//2,(t.height+s)//2)).resize((200,200),Image.LANCZOS);tu=du(t)
    except Exception: tu=''
    pu='';kind='c'
    if r.get('s'): pi=Image.open('/tmp/backs/'+r['s']).convert('RGB');pi.thumbnail((90,120));pu=du(pi,80);kind='s'
    elif r['slug'] in FIX and os.path.exists(A+r['slug']+'.webp'): pi=Image.open(A+r['slug']+'.webp').convert('RGB');pi.thumbnail((160,160));pu=du(pi,75);kind='p'
    elif str(r.get('p','')).endswith(('webp','png','jpg')): pi=Image.open('/tmp/backs/'+r['p']).convert('RGB');pi.thumbnail((160,160));pu=du(pi,75);kind='p'
    f=F.get(r['n'],'')
    if r['slug'] in FIX: f=f'fixed in {FIX[r["slug"]]}: '+('real pearl back from the photo (was flat dark nude)' if r['slug']=='pearlescent' else 'walls now show the real back from the photo (was one flat colour)')
    k=0 if f.startswith('redo') else 1 if f.startswith('check') else 2 if f.startswith('fixed') else 3
    rows.append({'s':r['slug'],'n':r['n'],'b':r['mk'],'t':tu,'p':pu,'kd':kind,'c':r['b'],'f':f,'k':k})
rows.sort(key=lambda x:(x['k'],x['b'],x['n']))
h=open(page).read();i=h.index('const ROWS=')+11;j=h.index(';</script>',i)
h=h[:i]+json.dumps(rows).replace('<','\\u003c')+h[j:]
nr=sum(1 for x in rows if x['k']==0);nc=sum(1 for x in rows if x['k']==1);nf=sum(1 for x in rows if x['k']==2)
h=re.sub(r'flagged [^<]*<b>[^<]*</b>[^<]*<b>[^<]*</b>(, <b>[^<]*</b>)?',f'flagged {nr+nc+nf}: <b>{nf} fixed</b>, <b>{nr} still to redo</b>, <b>{nc} to check</b>',h,count=1)
h=re.sub(r'My flags \(\d+\)',f'My flags ({nr+nc+nf})',h)
h=h.replace('My call: looks right${r.p?\'\':\' (flat \'+esc(r.c)+\')\'}','My call: ${r.f?esc(r.f.replace(/^ok: /,\'\')):\'looks right\'}${r.p?\'\':\' (flat \'+esc(r.c)+\')\'}')
h=h.replace("const fl=r.f?","const fl=(r.f&&r.k<3)?")
open(page,'w').write(h);print(nr,nc,nf)
