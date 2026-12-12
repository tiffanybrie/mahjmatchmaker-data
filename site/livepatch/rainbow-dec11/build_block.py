import sys
cur=open('/tmp/live-block.html').read() if len(sys.argv)<2 else open(sys.argv[1]).read()
css=open('round3.css').read()+open('round3-community.css').read(); js=open('round3.js').read()+open('round3-community.js').read()
assert 'ROUND 3' not in cur
cur=cur.replace('<style id="rainbow-dec11">','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,500&display=swap">\n<style id="rainbow-dec11">',1)
cur=cur.replace('</style>\n<script id="rainbow-dec11-js">',css+'</style>\n<script id="rainbow-dec11-js">',1)
cur=cur.replace('<!-- RAINBOW-DEC11 END -->','<script id="rainbow-dec11-r3-js">\n'+js+'</script>\n<!-- RAINBOW-DEC11 END -->',1)
cur=cur.replace('no strip over photos)','no strip over photos; Round 3 Dec 11 evening: mobile menu, bar z-order, 3-phone hero)',1)
open('rainbow-block-r3.html','w').write(cur)
print(len(cur))
