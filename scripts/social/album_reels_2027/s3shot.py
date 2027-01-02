import sys,os; from mk import openp
from playwright.sync_api import sync_playwright
T=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b,g=openp(p,'sb3'); tot=g.evaluate('TOTAL'); print(tot,g.evaluate('STARTS')); os.makedirs('t/s3',exist_ok=True); [os.remove('t/s3/'+f) for f in os.listdir('t/s3')]
    for i,t in enumerate(T): g.evaluate(f'render({t})'); g.screenshot(path=f't/s3/{i:02d}.jpg',type='jpeg',quality=85)
    b.close()
