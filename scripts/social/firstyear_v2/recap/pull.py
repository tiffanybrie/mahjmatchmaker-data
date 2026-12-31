import re,urllib.request,time,json,os,html
S='jade malachite tortoise sunday-tile-set brownstone-bloom deco-indigo deco-lagoon deco-mulberry papaya-spritz sadie-jane juniper limoncello solara lola amara pippa gemma year-of-the-goat beaumont oasis nantucket'.split()
def get(u):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read()
        except Exception as e:
            time.sleep(6*(k+1)); err=e
    print('X',u,err); return b''
out={}
for s in S:
    h=html.unescape(get(f'https://www.mahjmatchmaker.com/{s}-mahjong-tile-matches').decode('utf8','ignore'))
    u=[]
    for m in re.findall(r'https://[^"\'\s\\)<>]+?\.(?:jpg|jpeg|png|webp)',h):
        if m not in u and re.search(r'mahjong-tiles?-',m.split('/')[-1]): u.append(m)
    out[s]=u; print(s,len(u),[x.split('/')[-1][:70] for x in u[:2]]); time.sleep(2)
json.dump(out,open('mc/urls.json','w'))
for p in dict.fromkeys(re.findall(r'/blog/[a-z0-9-]+',open('/tmp/sm.xml').read())):
    t=re.search(r'<title>([^<]*)',get('https://www.mahjmatchmaker.com'+p).decode('utf8','ignore')); print(p,'|',html.unescape(t.group(1)) if t else ''); time.sleep(1.5)
