import re,html,json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
S='dear-santa rackin-rudolph holly-jolly-red holly-jolly-green holly-jolly-pink tinselle-emerald tinselle-ruby nivalee-blue nutcracker-ballet december-1994 cmc-apres-ski'.split()
h=html.unescape(open('hol.html').read()); D={s:[] for s in S}
for m in re.finditer(r'https://cdn[^"\'\s\\)<>]+?/([a-z0-9-]+?)-mahjong-tiles-([^"\'\s\\)<>/]+?)\.(?:jpg|png|webp)',h):
    if m[1] in D and m[0] not in [x[0] for x in D[m[1]]]: D[m[1]].append((m[0],m[2]))
json.dump(D,open('cards.json','w'),indent=0)
def g(j):
    s,i,u=j
    for k in range(5):
        try: open(f'cards/{s}-{i:02d}.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()); return
        except Exception as e: time.sleep(3)
    print('X',u)
J=[(s,i,x[0]) for s in S for i,x in enumerate(D[s])]
with ThreadPoolExecutor(8) as p: list(p.map(g,J))
from PIL import Image
for s in S: print(s,len(D[s]),{Image.open(f'cards/{s}-{i:02d}.jpg').size for i in range(len(D[s]))},[x[1][:-4] for x in D[s]][:6])
