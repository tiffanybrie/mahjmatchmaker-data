"""The locked tour (Tiffany Jan 1 2027 10:26pm). tour.js = last script of the app page; GATE = first script, so it hears every tap before the app does. apply(html) -> html"""
import os, re
GATE = "<script id=\"tour-gate\">for(const v of ['click','dblclick','pointerdown','pointerup','mousedown','mouseup','touchstart','touchend','change','input','keydown'])addEventListener(v,e=>{window.__tourGate&&window.__tourGate(v,e)},{capture:true,passive:/^touch/.test(v)});</script>"
def apply(h):
    js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tour.js'), encoding='utf-8').read(); tag = '<script id="tour-lock">' + js + '</script>'
    assert 'const TSTEPS=[' in h, 'the tour code moved'
    h = re.sub(r'<script id="tour-(?:gate|lock)">.*?</script>', '', h, flags=re.S)
    j = h.index('<head>') + 6 if '<head>' in h else h.index('<script'); h = h[:j] + GATE + h[j:]
    i = h.rfind('</body>'); return h[:i] + tag + h[i:] if i > 0 else h + tag
