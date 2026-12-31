import json,urllib.request,time,re,io
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
u=json.load(open('mc/urls.json')); J=[]
bad=re.compile('cover|guide|color-|tigre|spec|holiday|christmas|santa|winter|merry|snow|noel|hanukkah|nutcracker')
for s,l in u.items():
    c=[x for x in l if not bad.search(x.split('/')[-1].lower())][:6]
    for i,x in enumerate(c): J.append((s,i,x))
def g(j):
    s,i,x=j
    for k in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(x+'?format=1500w',headers={'User-Agent':'Mozilla/5.0','Accept':'image/jpeg'}),timeout=40).read(); m=Image.open(io.BytesIO(d)).convert('RGB'); m.save(f'mc/{s}-{i}.jpg',quality=94); return s,i,m.size,x.split('/')[-1]
        except Exception as e: time.sleep(4)
    return s,i,None,x
with ThreadPoolExecutor(6) as p: R=list(p.map(g,J))
json.dump(R,open('mc/r.json','w')); print(len(R),{r[2] for r in R})
S=Image.new('RGB',(21*125,6*172),'white'); D=ImageDraw.Draw(S); ss=list(u)
for s,i,z,n in R:
    if z: m=Image.open(f'mc/{s}-{i}.jpg'); m=m.resize((121,int(121*z[1]/z[0]))).crop((0,0,121,155)); S.paste(m,(ss.index(s)*125,i*172)); D.text((ss.index(s)*125,i*172+157),f'{s[:14]} {i}',fill='black')
S.save('mc/sheet.png')
