import json
open('r-mfb.html','w').write(open('mfb.html').read().replace('__SPEC__',json.dumps(dict(k='mod-french-blue',name='Mod French Blue',n=52,cnt='52',n6=52,acc='#2f6fc4',m={},m3=json.load(open('app/mfb/meta.json')),wall=[],albums='51'))))
