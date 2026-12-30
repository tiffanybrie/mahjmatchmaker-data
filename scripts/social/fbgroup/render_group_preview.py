#!/usr/bin/env python3
"""Render a group-post draft as it will look on Facebook. usage: render_group_preview.py <YYYY-MM-DD>
Reads docs/social/group-post-<date>.post.txt (text between the DRAFT line and NOTES) + assets/social/group-post-<date>/*.jpg
Writes docs/social/group-post-<date>-preview.png (playwright + /usr/bin/google-chrome)."""
import sys, os, glob, html, re
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
d = sys.argv[1]
t = open(R + f'docs/social/group-post-{d}.post.txt').read().split('NOTES FOR MAIN')[0]
body = '\n'.join(t.split('\n')[3:]).strip() if t.startswith('DRAFT') else t.strip()
body = body.split('\n', 0)[0]
lines = [l for l in t.split('\n')]
# drop the DRAFT + Images header lines
while lines and (lines[0].startswith('DRAFT') or lines[0].startswith('Images:') or not lines[0].strip()): lines.pop(0)
txt = html.escape('\n'.join(lines).strip())
txt = txt.replace('@everyone', '<span style="color:#1877f2;font-weight:600">@everyone</span>')
txt = re.sub(r'(https?://\S+)', r'<span style="color:#1877f2">\1</span>', txt)
imgs = sorted(glob.glob(R + f'assets/social/group-post-{d}/*.jpg'))
def im(p, h): return f'<div style="flex:1;height:{h}px;background:url(file://{p}) center/cover"></div>'
top = ''.join(im(p, 300) for p in imgs[:2]); bot = ''.join(im(p, 200) for p in imgs[2:5])
more = len(imgs) - 5
import datetime
dl = datetime.date.fromisoformat(d).strftime('%a %b %-d')
ov = f'<div style="position:absolute;right:0;bottom:0;width:33.3%;height:200px;background:rgba(0,0,0,.5);color:#fff;font:600 40px Arial;display:flex;align-items:center;justify-content:center">+{more}</div>' if more > 0 else ''
page = f'''<html><body style="margin:0;background:#f0f2f5;font-family:Helvetica,Arial,sans-serif"><div style="width:608px;margin:16px;background:#fff;border-radius:8px;box-shadow:0 1px 2px rgba(0,0,0,.2)">
<div style="display:flex;padding:12px 16px;align-items:center"><div style="width:40px;height:40px;border-radius:50%;background:#f9c6d4;margin-right:10px"></div><div><div style="font-weight:600;font-size:15px">Tiffany Emery › Mahj Matchmaker</div><div style="color:#65676b;font-size:13px">Admin · draft for your OK · {dl}</div></div></div>
<div style="padding:0 16px 12px;font-size:15px;line-height:1.33;white-space:pre-wrap;color:#050505">{txt}</div>
<div style="display:flex;gap:2px">{top}</div><div style="display:flex;gap:2px;margin-top:2px;position:relative">{bot}{ov}</div>
<div style="padding:8px 16px;color:#65676b;font-size:13px;border-top:1px solid #ddd;margin-top:8px">👍 Like &nbsp;&nbsp; 💬 Comment &nbsp;&nbsp; ↗ Share</div></div></body></html>'''
open('/tmp/_gp.html', 'w').write(page)
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': '/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {})); pg = b.new_page(viewport={'width': 640, 'height': 800}, device_scale_factor=2)
    pg.goto('file:///tmp/_gp.html'); pg.wait_for_timeout(800)
    pg.screenshot(path=R + f'docs/social/group-post-{d}-preview.png', full_page=True); b.close()
