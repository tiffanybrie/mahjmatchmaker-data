#!/usr/bin/env python3
"""ONE text-layout helper for every social builder (docs/social/LAYOUT-RULES.md section 2, Tiffany Dec 11 2026).
Our builders draw with HTML + Chromium, so the helper works on the rendered page: it lays text out, repairs it, and hands back LINE BOXES.
Rules it enforces on every text block:
  - use the full available width before breaking (a block that fits on one line is never broken; forced <br> inside a block is reported)
  - no orphans: the last line has at least 2 words, or is at least 1/3 as wide as the block's widest line
  - one alignment per block (every line of a block shares one text-align)
Use from a builder (sync or async Playwright page):
    from textfit import FIT_JS, audit, problems
    page.evaluate(FIT_JS)                      # defines window.textfit(fix)
    boxes = page.evaluate('textfit(true)')     # fix=true: re-balance, then step the size down (to 88%) until no orphan is left; false = report only
    json.dump(boxes, open(out + '.lines.json', 'w'))   # layout_lint.py reads this sidecar
audit(page, fix) wraps the two calls for the sync API. problems(boxes) -> list of human-readable failures.
A block = an element that directly holds text (has a text node child with letters) and is visible. Opt out with data-tf="off" (logos, pills).
fit_lines(words, font_path, size, max_w) is the same rule for PIL builders: greedy fill, then balance so the last line is not an orphan."""
FIT_JS = r"""
window.textfit = function(fix){
  const out=[];
  const isBlock=el=>{ if(el.closest('[data-tf="off"]')||el.closest('script,style,svg')) return false;
    const st=getComputedStyle(el); if(st.display==='none'||st.visibility==='hidden'||+st.opacity===0) return false;
    if(!el.offsetParent&&st.position!=='fixed') return false;
    if(!/^(block|flex|inline-block|list-item|grid)$/.test(st.display)) return false;
    return [...el.childNodes].some(n=>n.nodeType===3&&/[A-Za-z0-9]{2}/.test(n.textContent)); };
  const lines=el=>{ const r=document.createRange(); r.selectNodeContents(el); const rc=[...r.getClientRects()].filter(q=>q.width>2&&q.height>2); const L=[];
    rc.forEach(q=>{ const l=L.find(a=>Math.abs((a.t+a.b)/2-(q.top+q.bottom)/2)<Math.min(a.b-a.t,q.height)*.55);
      if(l){l.l=Math.min(l.l,q.left);l.r=Math.max(l.r,q.right);l.t=Math.min(l.t,q.top);l.b=Math.max(l.b,q.bottom)} else L.push({l:q.left,r:q.right,t:q.top,b:q.bottom}) });
    return L.sort((a,b)=>a.t-b.t) };
  const words=el=>{ // words per rendered line
    const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT), L=lines(el), W=L.map(()=>0); let n;
    while(n=tw.nextNode()){ const re=/\S+/g; let m; while(m=re.exec(n.textContent)){ const r=document.createRange(); r.setStart(n,m.index); r.setEnd(n,m.index+m[0].length); const q=r.getBoundingClientRect(); if(q.width<1) continue;
      let bi=0,bd=1e9; L.forEach((l,i)=>{const d=Math.abs((l.t+l.b)/2-(q.top+q.bottom)/2); if(d<bd){bd=d;bi=i}}); W[bi]++ } }
    return W };
  const orphan=(L,W)=>{ if(L.length<2) return false; const wmax=Math.max(...L.map(l=>l.r-l.l)), last=L[L.length-1]; return W[W.length-1]<2 && (last.r-last.l)<wmax/3 || (W[W.length-1]<2 && W.reduce((a,b)=>a+b,0)>3) };
  document.querySelectorAll('body *').forEach(el=>{ if(!isBlock(el)) return;
    let L=lines(el), W=words(el), fixed='';
    if(fix && orphan(L,W)){ el.style.textWrap='balance'; L=lines(el); W=words(el); fixed='balance';
      const f0=parseFloat(getComputedStyle(el).fontSize); let f=f0;
      while(orphan(L,W) && f>f0*.88){ f-=.5; el.style.fontSize=f+'px'; L=lines(el); W=words(el); fixed='size '+f0+'->'+f } }
    const st=getComputedStyle(el), box=el.getBoundingClientRect(), cw=el.clientWidth||box.width;
    const aligns=new Set([st.textAlign,...[...el.querySelectorAll('*')].filter(c=>/^(block|flex)$/.test(getComputedStyle(c).display)).map(c=>getComputedStyle(c).textAlign)]);
    const wmax=L.length?Math.max(...L.map(l=>l.r-l.l)):0, total=L.reduce((a,l)=>a+(l.r-l.l),0);
    out.push({text:el.innerText.replace(/\s+/g,' ').trim().slice(0,90), size:parseFloat(st.fontSize), align:st.textAlign, mixedAlign:aligns.size>1, fixed,
      box:[box.left,box.top,box.right,box.bottom].map(Math.round), avail:Math.round(cw), lines:L.map((l,i)=>({box:[l.l,l.t,l.r,l.b].map(Math.round),words:W[i]})),
      orphan:orphan(L,W), falseBreak: L.length>1 && st.whiteSpace!=='nowrap' && total+ (L.length-1)*parseFloat(st.fontSize)*.3 <= cw*.98, forcedBr: el.querySelectorAll(':scope > br').length}) });
  return out };
"""
def audit(page, fix=False):
    page.evaluate(FIT_JS); return page.evaluate(f'textfit({"true" if fix else "false"})')
def problems(boxes, scale=1.0):
    """failures in a list of textfit blocks (a sidecar's content)"""
    bad = []
    for b in boxes:
        t = b['text'][:60]
        if b.get('orphan'): bad.append(f'ORPHAN last line ({b["lines"][-1]["words"]} word): "{t}"')
        if b.get('falseBreak'): bad.append(f'FALSE BREAK (fits on one line, set on {len(b["lines"])}): "{t}"')
        if b.get('mixedAlign'): bad.append(f'MIXED ALIGNMENT in one block: "{t}"')
    return bad
def fit_lines(words, font_path, size, max_w):
    """PIL builders: greedy fill to max_w, then move words down so the last line has >= 2 words (or >= 1/3 of the widest line)."""
    from PIL import ImageFont
    f = ImageFont.truetype(font_path, size); w = lambda ws: f.getlength(' '.join(ws)); lines = [[]]
    for x in words:
        if lines[-1] and w(lines[-1] + [x]) > max_w: lines.append([x])
        else: lines[-1].append(x)
    while len(lines) > 1 and len(lines[-1]) < 2 and w(lines[-1]) < max(w(l) for l in lines) / 3 and len(lines[-2]) > 1:
        lines[-1].insert(0, lines[-2].pop())
    return [{'text': ' '.join(l), 'width': w(l)} for l in lines]
