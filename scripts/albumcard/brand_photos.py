"""Full-size flat mat photos from the brand's own product page (Jan 1 2027). For each app mat key, opens <store>/products/<handle>.json,
compares every product picture with the app's picture and keeps the closest match at the brand's full size; the app picture is the fallback.
usage: brand_photos.py <cands.json {name: app key}> <dir of app pictures named <name>.*> <out dir>   -> <out>/<name>.jpg + report.json"""
import sys,json,os,io,urllib.request,urllib.parse,concurrent.futures as cf
import numpy as np
from PIL import Image
K=json.load(open(sys.argv[1])); P=sys.argv[2]; O=sys.argv[3]; os.makedirs(O,exist_ok=True)
ext={f.rsplit('.',1)[0]:f for f in os.listdir(P)}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=45).read()
def sig(i): return np.asarray(i.convert('RGB').resize((32,32),Image.BOX)).astype(float)
def trim(i):
    a=np.asarray(i.convert('RGB')).astype(int); bg=np.median(np.concatenate([a[:6,:6].reshape(-1,3),a[:6,-6:].reshape(-1,3),a[-6:,:6].reshape(-1,3)]),0); d=np.abs(a-bg).max(2)>14
    ys=np.where(d.mean(1)>.25)[0]; xs=np.where(d.mean(0)>.25)[0]
    if len(ys)<50 or len(xs)<50: return i
    b=(xs[0],ys[0],xs[-1]+1,ys[-1]+1); r=(b[2]-b[0])/(b[3]-b[1])
    return i.crop(b) if .85<r<1.18 else i
def one(n,k):
    app=Image.open(P+'/'+ext[n]).convert('RGB'); best=(1e9,app,'app photo'); s=sig(trim(app)); e=''
    if not k.startswith('alb') and 'etsy.com' not in k and '/' in k:
        h,rest=k.split('/',1); rest=rest.split('?')[0]
        try:
            p=json.loads(get(f'https://{h}/products/{rest}.json'))['product']
            for im in p['images'][:14]:
                try: i=Image.open(io.BytesIO(get(im['src']))).convert('RGB')
                except Exception: continue
                t=trim(i); d=np.abs(sig(t)-s).mean()
                if d<best[0]: best=(d,t,im['src'])
        except Exception as x: e=str(x)[:60]
    if best[2]!='app photo' and best[0]>24: best=(best[0],app,'app photo (no brand picture close enough)')
    i=trim(best[1]); i.thumbnail((1700,1700)); i.save(f'{O}/{n}.jpg',quality=94); return n,{'key':k,'size':i.size,'diff':round(float(best[0]),1) if best[0]<1e8 else None,'src':best[2],'err':e}
with cf.ThreadPoolExecutor(6) as ex: R=dict(ex.map(lambda x:one(*x),K.items()))
json.dump(R,open(O+'/report.json','w'),indent=1)
for n,r in R.items(): print(n,r['size'],r['diff'],r['src'][:60],r['err'])
