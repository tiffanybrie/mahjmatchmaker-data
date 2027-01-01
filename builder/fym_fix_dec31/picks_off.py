#!/usr/bin/env python3
"""HQ hand-off 2026-11-23-fym-picks-off-do-not-lead (Tiffany Nov 21 6:21pm): with Tiffany's picks OFF the mat deck is ordered
by match only. Patches a built FYM index.html. usage: picks_off_patch.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
R = [
 ('if(!f.her){const hp=MSL(matPool()).filter(herMat),hs=new Set(hp);ids=[...hp,...ids.filter(x=>!hs.has(x))];}/*v114: picks off by default, her picks still lead*/',
  '/*picks off = match order only (Tiffany Nov 21 6:21pm)*/'),
 ('ids=[...ids.filter(herMat),...CSORT(ids.filter(id=>!herMat(id)),C)];', 'ids=f.her?[...ids.filter(herMat),...CSORT(ids.filter(id=>!herMat(id)),C)]:CSORT(ids,C);'),
 ('if(!f.brand)ids=BCAP(ids,herMat,id=>M[id].bn);', 'if(!f.brand)ids=BCAP(ids,f.her?herMat:NOK,id=>M[id].bn);'),
 ('const hp=d.filter(x=>typeof herMat===\'function\'&&herMat(x));', 'const hp=d.filter(x=>S.f.m.her&&typeof herMat===\'function\'&&herMat(x));'),
 ('const ord=s?[...her,...s.rank.map(i=>D.order[i])]:[];', 'const ord=s?(S.f.m.her?[...her,...s.rank.map(i=>D.order[i])]:[...(s.cr||[]),...s.rank].map(i=>D.order[i])):[];'),
]
for a, b in R:
    assert s.count(a) == 1, ('expected once', a[:80], s.count(a))
    s = s.replace(a, b)
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('patched', len(R))
