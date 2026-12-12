#!/usr/bin/env python3
"""Caption brand check: every @handle and every '<Brand> discount code' line in a caption
must agree with config/social/ig-handles.json and config/code-truth.json.

Why (Dec 12 2026): the 12 Days review page captions carried @mahjsquad, @sundaymahjong and
@viroramahjong (real handles: @mahj_squad, @sunday_mahjong, @viroramahjongofficial) and
"Sunday Mahjong discount code: MAHJMATCH" (Sunday has no code). HQ posts had them right; the
review page was hand-built from a pattern. Run this on any caption text, page HTML or HQ
posts dump before it is shown to her or scheduled.

Usage: caption_brand_check.py <file ...>    (text, html or jsonl; '-' = stdin)
Exit 1 on any FAIL.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
H = json.load(open(os.path.join(ROOT, 'config/social/ig-handles.json')))
CT = json.load(open(os.path.join(ROOT, 'config/code-truth.json')))
# handles we tag that are people/designers, not brands in ig-handles
EXTRA_OK = {'mahjmatchmaker', 'brittmillsdesign'}


def handles():
    ok = set(EXTRA_OK)
    for k, v in H.items():
        if isinstance(v, str) and not k.startswith('_'):
            ok.add(v.lower().lstrip('@'))
    return ok


def no_code_brands():
    out = set()
    for b, t in (CT.get('terms') or {}).items():
        if isinstance(t, dict) and t.get('code') is None and 'no code' in str(t.get('status', '')):
            out.add(b.lower())
    for b in CT.get('removed_brands') or {}:
        out.add(b.lower())
    return out


def check_text(txt, where):
    fails = []
    txt = html.unescape(txt)
    ok = handles()
    for m in re.finditer(r'(?<![\w.])@([A-Za-z0-9_.]{3,30})', txt):
        hnd = m.group(1).rstrip('.').lower()
        if '.' in hnd and hnd.split('.')[-1] in ('com', 'net', 'org', 'co'):
            if hnd not in ok:
                continue  # an email address, not a handle
        if hnd not in ok:
            fails.append(f'{where}: @{hnd} is not in config/social/ig-handles.json')
    nc = no_code_brands()
    for m in re.finditer(r"([A-Z][\w!&'’. ]{2,40}?) discount code: MAHJMATCH", txt):
        b = m.group(1).strip().lower()
        if b in nc:
            fails.append(f'{where}: "{m.group(0)}" but code-truth says {m.group(1).strip()} has no code')
    return fails


def main(paths):
    fails = []
    for p in paths:
        txt = sys.stdin.read() if p == '-' else open(p, encoding='utf-8').read()
        if p.endswith('.jsonl'):
            for line in txt.splitlines():
                try:
                    r = json.loads(line)
                except Exception:
                    continue
                cap = (r.get('data') or r).get('caption') or ''
                fails += check_text(cap, f"{p}:{r.get('id', '?')}")
        else:
            for i, sec in enumerate(re.split(r'<section', txt)):
                fails += check_text(sec, f'{p}#{i}')
    for f in fails:
        print('FAIL', f)
    print('PASS' if not fails else f'{len(fails)} FAIL')
    return 1 if fails else 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
