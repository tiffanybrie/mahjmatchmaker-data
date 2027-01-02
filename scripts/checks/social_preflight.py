#!/usr/bin/env python3
"""SOCIAL PRE-FLIGHT: one command that must PASS before anything goes on HQ Social or to Tiffany
(Dec 15 12:58pm, after the Coquette restock reel: old cover, old-style album cards, headlines under her username,
a retired mat in the Find Your Mat-ch capture, a facts-only caption. "I'm tired of giving corrections.")

Usage: social_preflight.py <asset folder>            check, write <folder>/PREFLIGHT.md, exit 1 on FAIL
       social_preflight.py --verify <asset folder>   exit 0 only if PREFLIGHT.md says PASS for exactly the files there now
                                                     (HQ Social writers run this and refuse the folder otherwise)
Optional <folder>/preflight.json: {"set": "<register slug>", "caption": "caption.txt", "end_card_at": 21.5, "ig_only": false}
Checks:
  A  every reel (*.mp4): scripts/checks/reel_feed_crop_check.py PASS (with --until end_card_at), <reel>.feedview.jpg written
  B  tall reel covers (*cover*.jpg, 9:16): scripts/checks/reel_cover_check.py PASS; every cover-like image current style
  C  no image (and no reel frame, sampled each second) is an old-style cover or old-style match card
     (scripts/lib/asset_style.py), or byte-identical to a file under assets/_retired; the set must be in
     registers/current-assets.json, and a 4:5/tall cover must BE the register's current cover when it is a cover of the set
  D  caption: has the exact phrase "<Brand> discount code MAHJMATCH"; never "before you check out"; not facts-only
     (matchmaker voice: at least 3 distinct dating/flirting markers); a no-code collab (register code_applies=false, e.g.
     LoveShackFancy x Oh My Mahjong) must say its collab pieces take no codes
  F  every reel: scripts/checks/reel_motion_check.py PASS (every frame read: length, stutter, flash frames, colour streaks at the
     frame edge such as the smeared end-card logo rows, end card on screen 3 s or more). Added Dec 30 2026.
  G  every still: scripts/checks/post_layout_check.py (white brand-suite ground, never the old blush + circles; picture not
     run into the headline; no dead band). Added Dec 30 2026 from the Beaumont end card she posted unhappy.
  H  every grid-facing picture (reel cover, highlight post first image, dating-profile first image; preflight.json
     "grid_faces": [...], default = files named *cover*) shows the code MAHJMATCH (OCR). Added Dec 30 2026.
  E  no image or reel frame shows a Find Your Mat-ch mat marked "(retired)" or "Sold out" (OCR, tesseract required)
"""
import os, sys, re, json, glob, hashlib, subprocess, shutil, datetime as dt, io
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); sys.path.insert(0, os.path.join(ROOT, 'scripts/lib'))
import asset_style as S
from PIL import Image
a = sys.argv[1:]; VERIFY = '--verify' in a; a = [x for x in a if x != '--verify']
if not a: print(__doc__); sys.exit(2)
D = os.path.abspath(a[0]); P = os.path.join(D, 'PREFLIGHT.md')
SKIP = re.compile(r'(\.feedview\.jpg$|/PREFLIGHT\.md$|/_preflight/)')
def files():
    out = []
    for f in sorted(glob.glob(os.path.join(D, '**', '*'), recursive=True)):
        if os.path.isfile(f) and not SKIP.search(f) and re.search(r'\.(jpg|jpeg|png|webp|mp4|mov|txt|json)$', f, re.I): out.append(f)
    return out
def sha(f): return hashlib.sha256(open(f, 'rb').read()).hexdigest()
def digest(fs): return hashlib.sha256('\n'.join(f'{os.path.relpath(f, D)} {sha(f)}' for f in fs).encode()).hexdigest()
if VERIFY:
    if not os.path.exists(P): print(f'PREFLIGHT VERIFY: FAIL (no PREFLIGHT.md in {D}: run social_preflight.py first)'); sys.exit(1)
    t = open(P).read(); m = re.search(r'^Result: (PASS|FAIL)', t, re.M); h = re.search(r'^Files digest: ([0-9a-f]{64})', t, re.M)
    ok = m and m.group(1) == 'PASS' and h and h.group(1) == digest(files())
    print('PREFLIGHT VERIFY: ' + ('PASS' if ok else 'FAIL (' + ('result FAIL' if m and m.group(1) == 'FAIL' else 'files changed since the pre-flight: run it again') + ')')); sys.exit(0 if ok else 1)

F, OK, NOTE = [], [], []
man = json.load(open(os.path.join(D, 'preflight.json'))) if os.path.exists(os.path.join(D, 'preflight.json')) else {}
REG = json.load(open(os.path.join(ROOT, 'registers/current-assets.json')))['sets']
slug = man.get('set') or next((s for s in sorted(REG, key=len, reverse=True) if s in os.path.basename(D)), None)
E_ = REG.get(slug) if slug else None
if not E_ and man.get('brand_wide'): OK.append('brand-wide piece (preflight.json "brand_wide": true): no tile set; every other check still runs; the caption must carry "discount code MAHJMATCH"')
elif not E_: F.append(f'C set unknown: name it in preflight.json "set" (a slug in registers/current-assets.json); folder {os.path.basename(D)}')
else: OK.append(f'set {slug} (brand {E_.get("brand")}{", collab " + E_["collab"] if E_.get("collab") else ""}; album cards {E_.get("card_style")})')
fs = files()
imgs = [f for f in fs if re.search(r'\.(jpg|jpeg|png|webp)$', f, re.I)]
reels = [f for f in fs if re.search(r'\.(mp4|mov)$', f, re.I)]
retired = {}
for f in glob.glob(os.path.join(ROOT, 'assets/_retired/**/*'), recursive=True):
    if os.path.isfile(f) and re.search(r'\.(jpg|jpeg|png|webp)$', f, re.I): retired[sha(f)] = os.path.relpath(f, ROOT)
regc = {}
if E_:
    for k in ('cover', 'reel_cover_tall'):
        if E_.get(k): regc[sha(os.path.join(ROOT, E_[k]))] = E_[k]
OCR = shutil.which('tesseract')
if not OCR: F.append('E OCR not available: install tesseract (brew install tesseract / apt-get install tesseract-ocr); a retired or sold-out mat cannot be ruled out without it')
def ocr_text(im, frame=False):
    if not OCR: return ''
    # Reel frames carry the card tagline at ~12px: tesseract only reads it upscaled 3x (2x misses it; tested on coquette-restock 12.5s)
    if frame or max(im.size) < 1400: im = im.resize((im.width * 3, im.height * 3))
    b = io.BytesIO(); im.convert('L').save(b, 'PNG')
    return subprocess.run([OCR, 'stdin', 'stdout', '--psm', '11'], input=b.getvalue(), capture_output=True).stdout.decode('utf-8', 'replace')
def ocr_bad(t):
    # FYM marks a retired mat "Oh My Mahjong · retired" (OCR reads the dot as ":" or drops it) or "Capri (retired)";
    # bare "retired" is ordinary copy ("20+ mats, current and retired" in the approved Goat reel)
    m = re.search(r'\(\s*retired|retired\s*\)|(mahjong|mahj|co\.?|mats?|studio|press|boutique|[a-z])\s*[·:•\-.]\s*retired\b|sold\s*out', t, re.I)
    return m.group(0) if m else None
OLD_TAG = r'social\s*club|matching\s*mahjong\s*tiles'
def look(im_path_or_img, label, frame=False):
    """C + E on one picture. frame=True: a reel frame (stricter style thresholds; random video can look like a template)."""
    if isinstance(im_path_or_img, str):
        im = Image.open(im_path_or_img); im.load(); raw = open(im_path_or_img, 'rb').read()
    else:
        im = im_path_or_img; b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=92); raw = b.getvalue()
    tmp = raw
    cs, ct, cv = S.cover_style(tmp); ks, kt, kv = S.card_style(tmp)
    if cs == 'old' and (not frame or cv >= 0.85): F.append(f'C {label}: OLD-style cover ({ct} {cv}): use the register cover ({E_ and E_.get("cover")})')
    if ks == 'old' and (not frame or kv >= 0.8): F.append(f'C {label}: OLD-style match card ({kt} {kv}): old cards are not reel/post-ready; rebuild the album cards (docs/rebuild/ledger-old-style-albums.md)')
    t = ocr_text(im, frame)
    o = re.search(OLD_TAG, t, re.I)
    if o: F.append(f'C {label}: OLD-style card/cover text "{" ".join(o.group(0).split())}" (current style says Find Your Mat-ch): rebuild from the register (docs/rebuild/ledger-old-style-albums.md)')
    if E_ and E_.get('code_applies') is False and re.search(r'%\s*off|off\s*use\s*code', t, re.I):
        F.append(f'C {label}: shows an album-card "% OFF USE CODE" footer but {E_.get("collab") or "this set"} takes no codes')
    w = ocr_bad(t)
    if w: F.append(f'E {label}: shows "{w}": a Find Your Mat-ch capture landed on a retired or sold-out mat')
    return im
for f in imgs:
    r = os.path.relpath(f, D); h = sha(f)
    if h in retired: F.append(f'C {r}: byte-identical to retired {retired[h]}'); continue
    im = look(f, r)
    name = os.path.basename(f).lower()
    if 'cover' in name:
        tall = im.size[1] > im.size[0] * 1.6
        if tall:
            rc = subprocess.run(['python3', os.path.join(ROOT, 'scripts/checks/reel_cover_check.py'), f], capture_output=True, text=True, cwd=ROOT)
            if rc.returncode: F.append(f'B {r}: reel_cover_check FAIL: {rc.stdout.strip()[-160:]}')
        cs = S.cover_style(f)
        if h not in regc and cs[0] != 'current' and 'middle' not in name and not (man.get('brand_wide') and cs[0] != 'old'):   # a brand-wide piece has no register cover; an OLD-style one still fails
            F.append(f'B {r}: cover is {cs[0]}-style ({cs[1]} {cs[2]}) and is not the register cover; use {E_ and (E_.get("reel_cover_tall") if tall else E_.get("cover"))}')
for f in imgs:
    if man.get('layout_skip') and os.path.basename(f) in man['layout_skip']: continue
    lc = subprocess.run(['python3', os.path.join(ROOT, 'scripts/checks/post_layout_check.py'), f], capture_output=True, text=True, cwd=ROOT)
    for l in lc.stdout.splitlines():
        if l.startswith('  - '): F.append(f'G {os.path.relpath(f, D)}: {l[4:]}')
OK.append(f'G {len(imgs)} image(s): white ground, picture clear of the headline, no dead band')
# H: every picture that shows on the profile grid carries the code where it can be read
faces = [f for f in imgs if os.path.basename(f) in man.get('grid_faces', [])] or [f for f in imgs if 'cover' in os.path.basename(f).lower()]
if not (E_ and E_.get('code_applies') is False) and not man.get('no_code_on_face'):
    for f in faces:
        _im = Image.open(f).convert('RGB'); t = ocr_text(_im)
        if 'MAHJMATCH' not in t.upper().replace(' ', ''):   # busy cover (album wheel): read the middle of the card on its own, then its bands
            _w, _h = _im.size
            for _k in range(20, 90, 2):   # one-block reading (psm 6) of a thin band at a time; still has to read the word itself
                _c = _im.crop((int(_w*.2), int(_h*_k/100), int(_w*.8), int(_h*(_k+7)/100))).convert('L'); _bb = io.BytesIO(); _c.save(_bb, 'PNG')
                t += ' ' + (subprocess.run([OCR, 'stdin', 'stdout', '--psm', '6'], input=_bb.getvalue(), capture_output=True).stdout.decode('utf-8', 'replace') if OCR else '')
                if 'MAHJMATCH' in t.upper().replace(' ', ''): break
        if 'MAHJMATCH' not in t.upper().replace(' ', ''): F.append(f'H {os.path.relpath(f, D)}: this picture shows on the profile grid and does not show the code MAHJMATCH (cover, highlight post first image and profile carousel first image all carry "<Brand> discount code: MAHJMATCH")')
    OK.append(f'H {len(faces)} grid-facing image(s) read for the code')
OK.append(f'C/E {len(imgs)} image(s) checked against old cover/card styles, {len(retired)} retired files and OCR')
for f in reels:
    r = os.path.relpath(f, D)
    cmd = ['python3', os.path.join(ROOT, 'scripts/checks/reel_feed_crop_check.py'), f] + (['--until', str(man['end_card_at'])] if man.get('end_card_at') else []) + (['--cover-until', str(man['cover_until'])] if man.get('cover_until') else []) + (['--phone', f"{man['phone'][0]}-{man['phone'][1]}"] if man.get('phone') else [])
    rc = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    if rc.returncode: F.append(f'A {r}: feed crop FAIL: ' + ' | '.join(l.strip() for l in rc.stdout.splitlines()[1:4]))
    mc = subprocess.run(['python3', os.path.join(ROOT, 'scripts/checks/reel_motion_check.py'), f, '--min-seconds', str(man.get('min_seconds', 25)), '--json'], capture_output=True, text=True, cwd=ROOT)
    try: mj = json.loads(mc.stdout)
    except Exception: mj = {'fails': ['motion check did not run: ' + (mc.stderr or mc.stdout)[-160:]], 'notes': []}
    for x in mj['fails']: F.append(f'F {r}: {x}')
    if not mj['fails']: OK.append(f'F {r}: every frame read, no stutter, flash, edge streaks; end card held' + (' | ' + ' | '.join(mj['notes']) if mj.get('notes') else ''))
    fv = os.path.splitext(f)[0] + '.feedview.jpg'
    if not os.path.exists(fv): F.append(f'A {r}: no {os.path.basename(fv)} written')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout or 0)
    t, n = 0.5, 0
    while t < dur:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        if raw:
            look(Image.open(io.BytesIO(raw)).convert('RGB'), f'{r} @{t:.1f}s', frame=True); n += 1
        t += 1.0
    OK.append(f'A/C/E {r}: {n} frames checked')
    if dur > 60 and not man.get('story_split_at'): F.append(f'A {r}: {dur:.0f}s is over the 60 s story limit: put story_split_at (a scene change before 60) in preflight.json and TELL HER when it is delivered')
    # Dec 31 2026: a Christmas reel passed with an end card whose words were hidden behind its own background. The end card has to say who we are.
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(max(0, dur - 1.2)), '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    ec = re.sub(r'[^A-Z]', '', ocr_text(Image.open(io.BytesIO(raw)).convert('RGB'), True).upper()) if raw else ''
    if not any(w in ec for w in ('MAHJMATCH', 'FINDYOUR', 'MATCHMAKER')): F.append(f'F {r}: END CARD BLANK: no Mahj Matchmaker, Find Your Mat-ch or code can be read on the last scene')
    else: OK.append(f'F {r}: end card words read')
# I: headlines carry no full stop (Tiffany Dec 30 2026); preflight.json "source": repo path(s) of the page the piece is rendered from
for src in ([man['source']] if isinstance(man.get('source'), str) else man.get('source', [])):
    hp = subprocess.run(['python3', os.path.join(ROOT, 'scripts/checks/headline_punctuation.py'), os.path.join(ROOT, src)], capture_output=True, text=True, cwd=ROOT)
    if hp.returncode: F += ['I ' + l for l in (hp.stdout.splitlines() or [hp.stderr.strip()[-160:]])]
    else: OK.append(f'I {src}: no full stop on a headline')
caps = [os.path.join(D, man['caption'])] if man.get('caption') else [f for f in fs if re.search(r'caption[^/]*\.txt$', f, re.I)]
VOICE = ['she', 'her', 'date', 'dating', 'dates', 'flirt', 'single', 'relationship', 'crush', 'swipe', 'heart', 'commit', 'love',
         'hard to get', 'set her up', 'match her', 'playing', 'wink', '😉', '😂', '💕', '💘', 'sorry', 'complicated', 'exclusive', 'chemistry', 'soulmate']
if not caps: F.append('D no caption file (caption.txt) in the folder')
for c in caps:
    if not os.path.exists(c): F.append(f'D caption {os.path.relpath(c, D)} missing'); continue
    t = open(c).read(); r = os.path.relpath(c, D)
    brand = (E_ or {}).get('brand')
    if man.get('her_caption') and 'MAHJMATCH' in t:   # Tiffany supplied this caption herself (quote + time in preflight.json): wording rules do not apply to her own words
        OK.append(f'D {r}: her own caption ({man["her_caption"]}), used word for word'); continue
    if man.get('brand_wide') and 'discount code MAHJMATCH' not in t: F.append(f'D {r}: brand-wide piece is missing the phrase "discount code MAHJMATCH"')
    if brand and f'{brand} discount code MAHJMATCH' not in t: F.append(f'D {r}: missing the exact phrase "{brand} discount code MAHJMATCH"')
    if re.search(r'before you check\s*out', t, re.I): F.append(f'D {r}: contains "before you check out" (Tiffany: "I hate the \'before you check out\' part")')
    hits = sorted({v for v in VOICE if re.search(r'(?<![a-z])' + re.escape(v) + r'(?![a-z])', t, re.I)})
    if len(hits) < 3: F.append(f'D {r}: facts-only (matchmaker voice markers: {hits or "none"}); write it like the approved Year of the Goat / Coquette captions')
    if E_ and E_.get('code_applies') is False and not re.search(r"(too exclusive for (discount )?codes|no (discount )?codes?|(don't|doesn't|do not|does not|can't|cannot) take (discount )?codes?|not eligible for (discount )?codes?)", t, re.I):
        F.append(f'D {r}: {E_.get("collab")} pieces take no codes; the caption must say so and point the code at the brand\'s own mats and racks')
    OK.append(f'D {r}: {len(hits)} voice markers ({", ".join(hits[:6])})')
_g = {}
for x in F:
    m = re.match(r'(\w) (.+?) @([\d.]+)s: (.*)$', x)
    k = (m.group(1), m.group(2), m.group(4)) if m else (x,)
    _g.setdefault(k, []).append(m.group(3) if m else None)
F = [(f'{k[0]} {k[1]} @{", ".join(v)}s: {k[2]}' if len(k) == 3 else k[0]) for k, v in _g.items()]
now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
res = 'PASS' if not F else 'FAIL'
L = [f'# Pre-flight: {os.path.relpath(D, ROOT)}', '', f'Result: {res}', f'Checked: {now} by scripts/checks/social_preflight.py',
     f'Files digest: {digest(fs)}', f'Files: {len(fs)} ({len(imgs)} images, {len(reels)} reels)', '',
     'HQ Social writers: run `social_preflight.py --verify <folder>` and refuse the folder unless it prints PASS.', '']
L += ['## Fails'] + [f'- {x}' for x in F] + [''] if F else []
L += ['## Checked'] + [f'- {x}' for x in OK]
open(P, 'w').write('\n'.join(L) + '\n')
print(f'SOCIAL PREFLIGHT {os.path.relpath(D, ROOT)}: {res}'); [print('  FAIL ' + x) for x in F[:25]]; [print('  ok   ' + x) for x in OK]
sys.exit(1 if F else 0)
