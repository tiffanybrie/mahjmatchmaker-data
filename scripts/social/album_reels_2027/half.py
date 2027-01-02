
import sys; from mk import *
k,i,fd=sys.argv[1],int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b,g=openp(p,k); N=round(g.evaluate('TOTAL')*30)
    for n in range(i,N,2): g.evaluate(f'render({n/30})'); g.screenshot(path=f'{fd}/{n:05d}.jpg',type='jpeg',quality=94)
    b.close()
