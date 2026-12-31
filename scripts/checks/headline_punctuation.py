#!/usr/bin/env python3
"""Headlines carry no full stop (Tiffany Dec 30 2026 10:27pm: "This is one of those things I'd like you to just permanently
correct. On a heading ... you don't need to add a period."). An exclamation point or question mark is fine.
Reads reel / card source files: any headline element (class h) whose line ends in a full stop fails.
Usage: headline_punctuation.py <source.html|.py|.js> [...]   exit 1 on a hit. social_preflight.py runs it on preflight.json "source"."""
import re, sys, html
bad = []
for f in sys.argv[1:]:
    s = open(f, encoding='utf8').read()
    texts = re.findall(r"""el\(\w+,\s*['"]h(?: r)?['"],.*?,\s*(['"])(.*?)\1\)""", s)
    texts = [t for _, t in texts] + re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>', s, re.S) + re.findall(r'<div class="?h"?[^>]*>(.*?)</div>', s, re.S) + re.findall(r"'([^'\n]*<span class=\"?r\"?>[^'\n]*</span>[^'\n]*)'", s)
    for t in texts:
        for line in re.split(r'<br\s*/?>', t):
            x = html.unescape(re.sub(r'<[^>]+>', '', line)).strip()
            if re.search(r'[A-Za-z0-9]\.$', x): bad.append(f'{f}: "{x}"')
print('\n'.join('FAIL headline ends in a full stop: ' + b for b in sorted(set(bad))) or 'OK headlines: no full stops'); sys.exit(bool(bad))
