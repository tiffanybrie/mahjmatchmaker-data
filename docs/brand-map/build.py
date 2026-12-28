import json,re,collections,html
R='/home/claude/mahjmatchmaker-data/'
D=json.load(open('/tmp/fymbk/D.json')); T=collections.Counter(s['maker'] for s in D['sets'])
docs=[json.loads(l) for l in open('/tmp/claude-tool-results/02ec8737-4048-542c-b3e0-165bd04204ce/mcp-claude-artifacts-blob-1798492409360-81tkfn-4e08f609.txt') if l.strip().startswith('{')]
al=[('Oh My','ShopMy: Oh My',),]
# name, money regex, app maker, ours, MJTI, group, live albums, in review, note, star
B=[
('Oh My Mahjong',r'^Oh My Mahjong','Oh My Mahjong','10%','10%',3,37,0,'Your biggest by far',1),
('Bam Bird Boutique',r'^Bam Bird Boutique','Bam Bird Boutique','10%','10%',3,4,11,'Asked for every tile set',1),
('My Fair Mahjong',r'^My Fair','My Fair Mahjong','10%','10%',3,0,0,'No album yet',1),
('Miss Mahjong',r'^Miss Mahjong','Miss Mahjong','10%','10%',3,2,1,'Miss Darling is in review',1),
('Anders Ruff',r'^Anders Ruff','Anders Ruff','10%','10%',3,1,0,'Has reshared you',1),
('Mini Mahjer',r'^Mini Mahjer','Mini Mahjer','10%','10%',3,0,0,'Travel-size sets. No album yet',0),
('Yellow Mountain Imports',r'^Yellow Mountain','Yellow Mountain Imports','10%','10%',3,0,0,'New customers only. Kept off social',0),
('Maison Mahj',r'^Maison Mahj','Maison Mahj','Free shipping','None listed',3,0,2,'You want Après next',1),
('Virora Mahjong',r'^Virora','Virora Mahjong','10%','10%',3,0,0,'Sending tortoise racks. Petally is ready for February',1),
('Tigre de Tartán',r'^Tigre','Tigre de Tartan','10%','10%',3,0,0,'No album yet',0),
('Mac + Miller',r'^Mac ?\+','Mac + Miller Mahjong','10%','10%',3,0,0,'No album yet',0),
('Peace Love Mahjong',r'^Peace Love','Peace Love Mahjong','10%','10%',3,0,0,'Mod French Blue + Happy Hour in January',1),
('Mahj Mood',r'^Mahj Mood','Mahj Mood','10%','10%',3,0,0,'No album yet',0),
('Charleston Mahjong Club',r'^Charleston','Charleston Mahjong Club','10%','10%',3,0,0,'No album of its own yet',0),
('Middle & Main',r'^Middle','Middle & Main Mahjong','10%','10%',3,0,0,'No album yet',0),
('Hip Hip Mahjong',r'^Hip Hip','Hip Hip Mahjong','10%','10%',3,0,0,'No album of its own yet',0),
("Bam! Let's Mahjong",r'^Bam! Let','Bam! Let\'s Mahjong','10%','10%',3,0,0,'No album of its own yet',0),
('Mahj Pit',r'^Mahj Pit','Mahj Pit','10%','10%',3,0,0,'No album yet',0),
('Spools',r'^Spools','Spools','10%','10%',3,0,0,'Was 15% on Dec 3; now matches yours',0),
('Royal Mahjong Society',r'Royal Mahjong','Royal Mahjong Society','15%','15%',3,0,0,'No album yet',0),
('Splash of Color',r'^Splash','Splash of Color','15%','15%',3,0,0,'Huge catalog, on hold in the app',0),
('Amahj',r'^Amahj','Amahj','10%','None listed',3,0,0,'No album yet',0),
('Mah Jongg Maven',r'^Mah Jongg Maven','Mah Jongg Maven','5%','None listed',3,0,0,'No dashboard, so the real total may be higher',0),
('Bloomjong',r'^Bloomjong','Bloomjong','10%','None listed',3,0,0,'New partner',0),
("Let's Mahj On",r"^Let's Mahj",'Let\'s Mahj On','10%','10%',3,0,0,'No album yet',0),
('Lemondrop Mahjong Co.',r'^Lemondrop','Lemondrop Mahjong Co.','10%','None listed',3,0,0,'One tile set',0),
('Mahjong Studios',r'^Mahjong Studios','Mahjong Studios','10%','10%',3,0,0,'You keep their mats out',0),
('The Mahjong Co.',r'^The Mahjong Co','Mahjong Co.','10%','10%',3,0,0,'Going out of business, one retired set',0),
('Bird & Bamboo',r'^Bird & Bamboo','Bird & Bamboo','10%','15%',2,0,0,'',0),
('Mahj Squad',r'^Mahj Squad','Mahj Squad','10%','15%',2,0,0,'',0),
('Sweet Jojo Mahjong',r'^Sweet Jojo','Sweet Jojo Mahjong','10%','15%',2,0,0,'',0),
('Brewtifully',r'^Brewtifully','Brewtifully','15%','20%',2,0,0,'Mostly mats. You don\'t love their tiles',0),
('Averill Mahjong',r'^Averill','Averill Mahjong','10%','20%',2,0,0,'',0),
('Bird Bam Tiles',r'^Bird Bam','Bird Bam Tiles','10%','15%',2,0,0,'',0),
('Noli June',r'^Noli','Noli June','10%','15%',2,0,0,'Yours needs a $100 order',0),
('YOLO Mahjong',r'^YOLO','YOLO Mahjong','10%','15%',2,0,0,'Mostly mats, one tile set',0),
('Bespoke Mahjong',r'^Bespoke','Bespoke Mahjong','10%','10%',2,0,0,'You told me theirs is higher, but the list shows 10%',0),
('Britt Mills',r'^Britt Mills','','15%','15%',1,0,0,'Mats. Has reshared you',1),
('Amanda Toppe',r'^Amanda Toppe','','10%','10%',1,0,0,'Mats',0),
('Mahj & Vine',r'^Mahj & Vine','','10%','15%',1,0,0,'Mats',0),
('Mahjong Register',r'^Mahjong Register','','10%','None listed',1,0,0,'Mats and racks (code not for racks)',0),
("Let's Be Besties",r"^Let'?s Be",'','10%','15%',1,0,0,'Mats. Resells Spools travel tiles, not covered by your code',0),
('Soirée All Day',r'^(Soir|Hollis)','','10%','None listed',1,0,0,'Mats',0),
('Mahjong by SI',r'^Mahjong by SI','','10%','15%',1,0,0,'Mats',0),
('Mahjilune',r'^Mahjilune','','10%','None listed',1,0,0,'Mats',0),
('Wren Mats',r'^Wren','Wren Mats','10%','None listed',3,0,0,'You earn nothing here. One tile set',0),
('The Mahjong Press',r'^The Mahjong Press','','10%','None listed',1,0,0,'Card printing only',0),
('I Love Mahj',r'^I Love','','2-week trial','None listed',1,0,0,'Online game, no products',0),
]
O=[]
for n,rx,mk,us,mj,g,liv,rev,note,st in B:
    c=o=0
    for d in docs:
        for b in d['data'].get('brands') or []:
            if re.search(rx,b['brand'],re.I): c+=b.get('commission') or 0; o+=b.get('orders') or 0
    O.append(dict(n=n,us=us,mj=mj,g=g,liv=liv,rev=rev,note=note,st=st,c=round(c),o=o,t=T.get(mk,0) if mk else 0))
O.sort(key=lambda x:-x['c'])
hub=set(re.findall(r'"/([a-z-]+)-discount-code"',__import__('subprocess').run(['curl','-s','https://www.mahjmatchmaker.com/mahjong-discount-codes'],capture_output=True,text=True).stdout))
print(len(B),'hub',len(hub),collections.Counter(x['g'] for x in O))
for x in O: print(x['g'],x['n'],x['c'],x['o'],'tiles',x['t'])
used=[r for _,r,*_ in B]; miss=collections.Counter()
for d in docs:
    for b in d['data'].get('brands') or []:
        if not any(re.search(r,b['brand'],re.I) for r in used): miss[b['brand']]+=b.get('commission') or 0
print(miss); print([m for m in ('Maison Mahj','Mini Mahjer','Bloomjong','Splash of Color','Spools') if m in T], [k for k in T if k.startswith(('Mais','Mini','Bloom','Splash','Spool'))])
json.dump(O,open('/home/claude/bm/data.json','w'),ensure_ascii=False)
