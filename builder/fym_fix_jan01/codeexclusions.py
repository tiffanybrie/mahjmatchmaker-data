"""Applied inside scripts/fym/auto/build.py on every run. Tiffany Jan 1 2027 7:53pm: MAHJMATCH does not work on Miss Mahjong's starter sets.
Products in config/code-exclusions.json show their store price only (no code price), carry no code, and link with our affiliate ref."""
import json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'


def apply(G):
    X = json.load(open(R + 'config/code-exclusions.json'))['hosts']; S = json.load(open(R + 'config/partner-products-snapshot.json')); n = 0
    for D in (G['M'], G['T'], G['R']) if 'R' in G and isinstance(G['R'], dict) else (G['M'], G['T']):
        for k, o in D.items():
            m = re.match(r'(?:www\.)?([^/]+)/([^/?#]+)$', k); r = next((r for r in X.get(m.group(1), []) if r['match'] in m.group(2)), None) if m else None
            if not r or not isinstance(o, dict): continue
            o['nc'] = True; o['u'] = f'https://{m.group(1)}/products/{m.group(2)}?{r["ref"]}'; n += 1
            for t in ('pm', 'pt', 'price'):
                p = G['TV'].get(t, {}).get(k)
                if p: v = (S.get(m.group(1), {}).get(m.group(2)) or {}).get('min') or p[0]; G['TV'][t][k] = [v, v, 0]
    print('Products our code does not cover, shown at store price:', n); return n
