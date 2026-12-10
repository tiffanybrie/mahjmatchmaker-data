"""Material words never go in a title (Tiffany Dec 10 2026 11:24am, Year of the Goat round 2: "Don't ever put the words
'neoprene' or 'leatherette' on the title, remove them wherever you've done that").

PERMANENT RULE. A mat's DISPLAY name (card title, album page caption/alt/headings, SEO + schema text, social captions, Find Your
Mat-ch / Mat Gallery display name 'n') never carries NEOPRENE or LEATHERETTE. The brand's own product name may keep it only where it
is data, never shown: spec 'product_name', shop URLs / FYM keys / file paths of OTHER albums that are already live.

  scrub(name)          -> display name with the words removed ("Daphne Neoprene" -> "Daphne", "Classic Neoprene in Lavender" -> "Classic Lavender")
  bad(text)            -> list of the banned words found in text
  check_album(set)     -> problems for one album: spec names, manifest mats, card titles (gen2 spec), the album page block(s)
Used by: scripts/albumcard/shortname.py (every card title is scrubbed), scripts/albumcard/gen2.py (refuses a card title with the
words), scripts/checks/album_gate.py [8m] (an album fails while any display name carries them).
CLI: python3 scripts/checks/material_words.py <set>       one album (exit 1 on FAIL)
     python3 scripts/checks/material_words.py --all       every album spec, card manifest and album page block (report)"""
import json, os, re, sys, glob
R = '/home/claude/mahjmatchmaker-data/'
WORDS = ('neoprene', 'leatherette')
_RX = re.compile(r'\b(?:' + '|'.join(WORDS) + r')\b', re.I)


def bad(text):
    return sorted({m.group(0).lower() for m in _RX.finditer(text or '')})


def scrub(name):
    if not name: return name
    s = _RX.sub('', name)
    s = re.sub(r'\(\s*\)', '', s)                 # "(Neoprene)" -> ""
    s = re.sub(r'\(\s+', '(', s); s = re.sub(r'\s+\)', ')', s)   # Dec 10 (FYM 1.25.18 QA): "Betty (Pastel Floral Neoprene)" -> "Betty (Pastel Floral)", never "( " / " )"
    s = re.sub(r'\s*[-–|/,]\s*$', '', s.strip())  # dangling separators
    s = re.sub(r'^\s*[-–|/,]\s*', '', s)
    s = re.sub(r'\s{2,}', ' ', s).strip()
    s = re.sub(r'^(Classic|Solid|Plain)\s+in\s+', r'\1 ', s)  # "Classic Neoprene in Lavender" -> "Classic Lavender"
    s = re.sub(r'\s+(in|-|–)\s*$', '', s)
    return s or name


def _page_text(path):
    try: h = open(path, encoding='utf-8', errors='ignore').read()
    except Exception: return ''
    h = re.sub(r'data:[a-z]+/[a-z+.-]+;base64,[A-Za-z0-9+/=]+', '', h)   # inline images
    h = re.sub(r'(?:src|href|srcset)="[^"]*"', '', h)                      # URLs / file paths are data, not titles
    return h


def check_album(s):
    out = []
    rec = None
    try: rec = json.load(open(R + f'config/album-records/{s}.json'))
    except Exception: pass
    spec_p = (rec or {}).get('spec') or next(iter(glob.glob(R + f'scripts/albumcard/specs/{s}_*.json')), '').replace(R, '')
    try:
        spec = json.load(open(R + spec_p))
        for m in spec.get('mats', []):
            for k in ('name', 'short'):
                if bad(m.get(k)): out.append(f"spec {k}: {m.get(k)!r} ({m.get('brand')})")
    except Exception: pass
    cd = (rec or {}).get('cards_dir') or f'assets/cards/{s}'
    try:
        man = json.load(open(R + cd + '/manifest.json'))
        for c in man.get('cards', []):
            if bad(c.get('mat')): out.append(f"card manifest mat: {c.get('mat')!r} ({c.get('brand')})")
    except Exception: pass
    for f in sorted(glob.glob(R + f'site/livepatch/*{s}*/*.html')):
        t = _page_text(f)
        for m in _RX.finditer(t):
            ctx = re.sub(r'\s+', ' ', t[max(0, m.start() - 50):m.end() + 30])
            out.append(f"page {f.replace(R, '')}: ...{ctx}...")
            if len(out) > 40: break
    return out


def check_all():
    rows = []
    for f in sorted(glob.glob(R + 'scripts/albumcard/specs/*.json')):
        try: spec = json.load(open(f))
        except Exception: continue
        if not isinstance(spec, dict): continue
        for m in spec.get('mats', []) if isinstance(spec.get('mats'), list) else []:
            if isinstance(m, dict) and bad(m.get('name')): rows.append(('spec', f.replace(R, ''), m.get('name')))
    for f in sorted(glob.glob(R + 'assets/cards/*/manifest.json')):
        try: man = json.load(open(f))
        except Exception: continue
        for c in man.get('cards', []) if isinstance(man, dict) else []:
            if isinstance(c, dict) and bad(c.get('mat')): rows.append(('cards', f.replace(R, ''), c.get('mat')))
    for f in sorted(glob.glob(R + 'site/livepatch/*/*.html')):
        t = _page_text(f)
        n = len(_RX.findall(t))
        if n: rows.append(('page', f.replace(R, ''), f'{n} hit(s)'))
    return rows


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--all':
        rows = check_all()
        for r in rows: print(' | '.join(r))
        print(len(rows), 'display names / pages still carry neoprene or leatherette')
        sys.exit(1 if rows else 0)
    s = sys.argv[1]
    p = check_album(s)
    if p:
        print(f'FAIL material_words {s}: "neoprene"/"leatherette" in a display name (Tiffany Dec 10: never in a title)')
        for x in p: print('  ' + x)
        sys.exit(1)
    print(f'PASS material_words {s}')
