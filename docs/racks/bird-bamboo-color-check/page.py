import sys,os,json,re
sys.argv=['x']; src=open('mk.py').read(); exec(src[:src.index("if __name__=='__main__'")])
from PIL import Image
os.makedirs('pg/r',exist_ok=True); os.makedirs('pg/s',exist_ok=True); os.makedirs('pg/o',exist_ok=True)
B='/home/claude/bbr/'; P=Image.open(B+'g/9.jpg').convert('RGB')
H={x['name']:x['hex'] for x in json.load(open('/home/claude/mahjmatchmaker-data/builder/bbracks.json'))}
# column groups from their PAINTED WOOD SAMPLES photo: (x of clear paint to the right of the label, [(name, y centre)])
def col(x0,x1,ys,names): return [(n,(x0,y-9,x1,y+9)) for n,y in zip(names,ys)]
G=[('Reds',col(208,234,[140,179,219,259,299,338],['Wine','Radish','Red','Cherry Red','Brick Red','Magenta'])),
('Oranges',col(208,234,[405,444,484,526,566,606],['Persimmon','Orange','Carrot','Mango','Coral','Peachy'])),
('Yellows',col(382,410,[143,182,222,262,303],['Retro Mustard','Dijon','Sunshine','Yellow','Butter'])),
('Pinks',col(384,411,[361,402,443,483,523,563,604],['Hot Pink','Peony','Flamingo','Pink Coral','Light Pink','Ballet Pink','Shell Pink'])),
('Greens',col(557,588,[132,170,210,248,287,326],['Dark Teal','Evergreen','Basil','Moss','Forest Green','Kelly Green'])+[('Teal',(553,359,576,377))]+col(560,592,[409,448,489,528,567,607,646,686],['Jade','Matcha','Avocado','Pistachio','Lime Green','Mermaid','Seafoam','Icy Mint'])),
('Blues',col(774,800,[140,178,216,254,294,333,373,413],['Dark Navy','Cadet','Harbor Blue','Dark Blue','Periwinkle Blue','French Blue','Ocean Slate','Turquoise Blue'])+col(766,787,[453,493,531,573,612,652],['Electric Blue','Turks Blue','Tiffany Dusk','Light Blue','Cornflower Blue','Powder Blue'])),
('Purples',col(752,782,[731,771,812,852,893,934,975,1016],['Eggplant','Purple','Mulberry','Berry Purple','Mauve','Lavender','Petal Purple','Lilac'])),
('Neutrals',col(916,934,[478],['True Black'])+col(916,942,[518,559,599,639,681,719,759],['Blackboard Black','Tudor','Graphite','Pebble','Almond','Cream','White'])),
('Metallics',col(208,240,[681,720,761,802,842,884,925,966],['Bronze Metallic','Gold Metallic','Rose Gold Metallic','Penny Metallic','Silver Metallic','Taupe Metallic','Champagne Metallic','White Metallic'])+col(382,412,[663,703,743,783,823,864,905,945,988,1029],['Navy Metallic','Blue Metallic','Mother Of Dragons Metallic','Glacier Metallic','Jade Metallic','Rust Metallic','Hot Pink Metallic','Lavender Metallic','Peach Metallic','Lilac Blush Metallic'])),
('Wood stains',col(560,588,[757,798,838,878,918,960],['Dark Walnut','Red Mahogany','Provincial','Weathered Oak','White Wood Stain','Clear']))]
sl=lambda n:re.sub('[^a-z]+','-',n.lower()).strip('-')
if __name__=='__main__':
    from PIL import ImageDraw
    chk=P.copy(); d=ImageDraw.Draw(chk); miss=[]; seen=set(); rows=[]
    for g,L in G:
        for n,b in L:
            d.rectangle(b,outline=(255,0,255)); seen.add(n); s=P.crop(b); c=np.median(np.asarray(s).reshape(-1,3),0); h='#%02x%02x%02x'%tuple(int(v) for v in c)
            if n not in H: miss.append((n,h))
            rows.append((g,n,H.get(n),h))
    print('not in ours',miss); print('ours not in photo',[n for n in H if n not in seen]); chk.save('chk.png')
    from skimage.color import rgb2lab,deltaE_ciede2000 as dE
    L2=lambda h:rgb2lab(np.array([[[int(h[i:i+2],16)/255 for i in(1,3,5)]]]))[0,0]
    for g,n,a,h in rows: 
        if a: print(n,a,h,round(float(dE(L2(a),L2(h)))),end=' | ')
