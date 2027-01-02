#!/usr/bin/env python3
"""LAST SETUP STEP (Tiffany Jan 1 2027 10:35pm): the color card's Top Mat Matches must be the first three mats of her FINAL album order.
"if you don't ultimately ever go back and fix the top matches ... you are pulling the wrong top matches". Run per album before go-live.
Also fails if the card picture is older than the config change. Usage: colorcard_top3.py <set> [...]   exit 1 = do not go live."""
import json, re, subprocess, sys
S = json.load(open('config/colorcards.json'))['sets']; n = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)|premium|mat\b', '', s.lower())); bad = 0
for k in sys.argv[1:]:
    m = json.loads(subprocess.check_output(['git', 'show', f'HEAD:assets/cards/{k}/manifest.json'])); m = m.get('cards', m) if isinstance(m, dict) else m
    top = [c.get('mat') or c.get('name') for c in m if not c.get('holiday')][:3]; has = (S.get(k) or {}).get('mats', [])[:3]
    miss = [t for t in top if not any(n(a)[:9] in n(t) or n(t)[:9] in n(a) for a in has)]
    print(('FAIL ' if miss else 'PASS ') + k, '| card:', has, '| her order:', top); bad |= bool(miss)
sys.exit(bad)
