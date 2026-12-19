"""One card per design in Find Your Mat-ch (Tiffany, settled: docs/ANSWERS.md Nov 8 "gallery shows twins as one card", Dec 8 12:54
"Plumage neoprene + Plumage 2 + leatherette = ONE card", Dec 10 ~2:25pm "That decision was already settled" + ~2:30pm correction).
Bug type (Dec 10, FYM 1.25.18): the material-word scrub left 30 neoprene/leatherette twins as two listings with one name, so a shopper
swiped the same mat twice.
FAIL when
  [a] two VISIBLE mats of the same brand share a display name (retired included: both show);
  [b] a merged card (M.tw, builder/fym_fix_dec10/twins12519.py) does not offer every listing: each entry must name a mat with a shop
      link, the kept card first and visible, every other listing hidden, labels distinct, and the page must render one Shop button
      per listing (TWGO) and the sold-out rule across listings (OOS);
  [c] a mat hidden as a material twin (mat_photo_flags note 'material twin') is not offered on any visible card.
Usage: python3 scripts/checks/fym_twin_names.py <index.html>   (exit 1 on FAIL). Wired into builder/fym_gate.py as [176]."""
import json, os, re, sys, collections
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'


def check(path):
    h = open(path, encoding='utf-8').read(); i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8; D, e = json.JSONDecoder().raw_decode(h[i:]); M = D['mats']
    ui = h[:i] + h[i + e:]
    F = []
    g = collections.defaultdict(list)
    for k, o in M.items():
        if not o.get('hid'): g[(o.get('bn') or '', re.sub(r'\s+', ' ', o['n']).strip().lower())].append(k)
    for (bn, _), ks in sorted(g.items()):
        if len(ks) > 1: F.append(f"[a] {len(ks)} visible {bn} mats named {M[ks[0]]['n']!r}: {', '.join(ks)}")
    offered = set()
    for k, o in M.items():
        if not o.get('tw'): continue
        tw = o['tw']
        if o.get('hid'): F.append(f"[b] merged card {k} is hidden"); continue
        if not tw or tw[0][1] != k: F.append(f"[b] {o['n']} ({o.get('bn')}): its own listing is not the first shop link")
        if len({t[0] for t in tw}) != len(tw): F.append(f"[b] {o['n']} ({o.get('bn')}): two shop links with one label {[t[0] for t in tw]}")
        if len(tw) < 2: F.append(f"[b] {o['n']} ({o.get('bn')}): merged card offers only one listing")
        for lab, kk in tw:
            x = M.get(kk)
            if x is None: F.append(f"[b] {o['n']} ({o.get('bn')}): {lab} listing {kk} not in the data"); continue
            if not x.get('u') and not x.get('rt'): F.append(f"[b] {o['n']} ({o.get('bn')}): {lab} listing {kk} has no shop link")
            if kk != k and not x.get('hid'): F.append(f"[b] {o['n']} ({o.get('bn')}): {lab} listing {kk} is ALSO a visible card")
            offered.add(kk)
    if any(o.get('tw') for o in M.values()):
        for a, w in (('${M[id]&&o.tw&&!o.rt?TWGO(id):', 'shop list: one Shop button per listing'), ('function TWGO(id)', 'TWGO helper'),
                     ("k==='m'&&o.tw?o.tw.every(", 'sold out only when every listing is'), ("TWL(id).map(t=>t.l+': '+t.o.u)", 'text/email list: every listing link')):
            if a not in ui: F.append(f"[b] page: {w} missing")
    FL = json.load(open(REPO + 'builder/fym_flags/mat_photo_flags.json'))
    for k, f in FL.items():
        if k in M and M[k].get('hid') and str(f.get('note', '')).startswith('material twin') and k not in offered:
            F.append(f"[c] {M[k]['n']} ({M[k].get('bn')}) {k} hidden as a material twin but no visible card offers it")
    return F


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__.strip().splitlines()[-1])
    F = check(sys.argv[1])
    for f in F: print('FAIL ' + f)
    print(f"fym_twin_names: {'FAIL (' + str(len(F)) + ')' if F else 'PASS'}")
    sys.exit(1 if F else 0)
