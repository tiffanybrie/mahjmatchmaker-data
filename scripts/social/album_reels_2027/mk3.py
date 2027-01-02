import subprocess,sys
if subprocess.call([sys.executable,'/home/claude/mahjmatchmaker-data/scripts/checks/reel_cards_unaltered.py','sunday-blues','c']): sys.exit('STOP: a match card was altered')
import json
def mk():
    m=json.load(open('app/sunday-blues/meta.json'))
    open('r-sb3.html','w').write(open('sb3.html').read().replace('__SPEC__',json.dumps(dict(k='sunday-blues',name='Sunday Blues',n=76,cnt='76',n6=62,acc='#2f6fc4',m=m,m3=json.load(open('app/sb5/meta.json')),wall=[],albums='51'))))
mk()
