"""Assemble a local build dir the FYM gate can read, from a sparse fym-site-preview clone (Nov 30 2026, 1.24.5).
The live app is one index.html whose photos/chunks live in ~40 pinned release folders (jsDelivr @sha/site-app/fym-vNN/...).
builder/fym_gate.py reads them as local files under the build dir, so this merges every release folder (oldest first, later wins),
lays the build's own files on top, and maps each pinned jsDelivr prefix the build or its hd files name back to the local folder.
Usage: python3 gate_dir.py <fsp_clone> <build_folder_name e.g. fym-v124-5> <out_dir>
The clone needs every site-app/fym-v*/ file except old index.html files (git sparse-checkout add, ~1150 files, ~450 MB).
Also needs work/albums.json (gitignored): the gate only reads album tile names from it; use the same file for baseline and new build."""
import os, re, sys, glob, shutil
fsp, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
SA = os.path.join(fsp, 'site-app')
def key(d):
    m = re.match(r'fym-v(\d+)(?:-(\d+))?$', d); return (int(m.group(1)), int(m.group(2) or 0)) if m else None
dirs = sorted([d for d in os.listdir(SA) if key(d) and d != name and key(d) < key(name) and key(d) >= (72, 0)], key=key) + [name]
if os.path.exists(out): shutil.rmtree(out)
os.makedirs(out)
for d in dirs:
    for root, _, files in os.walk(os.path.join(SA, d)):
        rel = os.path.relpath(root, os.path.join(SA, d))
        for f in files:
            if rel == '.' and f == 'index.html' and d != name: continue
            dst = os.path.join(out, rel, f); os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.lexists(dst): os.remove(dst)
            os.symlink(os.path.join(root, f), dst)
for p in glob.glob(os.path.join(out, 'V*PIN')):
    if os.path.isdir(p) and not os.path.islink(p): os.rmdir(p)
pin = re.findall(r'"(V\d+PIN)/', open(os.path.join(out, 'index.html')).read())
for p in set(pin):
    if not os.path.lexists(os.path.join(out, p)): os.symlink('.', os.path.join(out, p))
txt = open(os.path.join(out, 'index.html')).read() + ''.join(open(f).read() for f in glob.glob(os.path.join(out, 'hd', '*.json')))
# FYM split step 2 (Dec 19): the catalog (and the pinned photo URLs in it) moved from index.html to c/d/*.json
txt += ''.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(out, 'c', 'd', '*.json')))
n = 0
for sha, d in set(re.findall(r'cdn\.jsdelivr\.net/gh/tiffanybrie/mahjmatchmaker-data@([0-9a-f]+)/site-app/(fym-v[0-9-]+)', txt)):
    tgt = os.path.join(out, 'https:', 'cdn.jsdelivr.net', 'gh', 'tiffanybrie', 'mahjmatchmaker-data@' + sha, 'site-app')
    os.makedirs(tgt, exist_ok=True)
    if not os.path.lexists(os.path.join(tgt, d)) and os.path.isdir(os.path.join(SA, d)): os.symlink(os.path.join(SA, d), os.path.join(tgt, d)); n += 1
print('gate dir', out, 'from', len(dirs), 'folders;', n, 'pinned prefixes mapped')
