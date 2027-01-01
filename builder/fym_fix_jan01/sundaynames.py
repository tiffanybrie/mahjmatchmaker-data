"""Applied inside scripts/fym/auto/build.py on every run. Tiffany Jan 1 2027 4:31pm: "you don't need to call their mats premium ...
nobody cares about the fact that it's the premium. We're looking at the design." Sunday Mahjong mats lose the word in the app; "Sunday Premium" = "Sunday".
Also covers new Sunday mats, because it runs after the adds. Links and keys are untouched."""
import re


def apply(G):
    n = 0
    for k, m in G['M'].items():
        if 'sundaymahjong.com/' not in k: continue
        for f in ('n', 'dn'):
            if isinstance(m.get(f), str) and re.search(r'\bpremium\b', m[f], re.I):
                m[f] = re.sub(r'\s{2,}', ' ', re.sub(r'\s*\bpremium\b', '', m[f], flags=re.I)).strip(' -,') or 'Sunday'; n += 1
    print('Sunday mats without "Premium" (Jan 1):', n); return n
