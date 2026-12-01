"""Mat-side rack overrides for Deco album cards (Tiffany Nov 26, 1:33-1:36am).
Applies to a deco build workdir spec.json AND the matching assets/cards/<key>/manifest.json.
Usage: python3 deco_mat_rack_overrides.py <spec.json> <manifest.json>
Rules: Deco Dragon (Mulberry) on every Deco album -> Bam Bird Boutique Mulberry Wood + Lagoon Wood.
Indigo 'Dark Blue Art Deco, Gold Geometric Fans' -> Bam Bird Boutique Lagoon Wood + Walnut."""
import json, sys
RULES = {
    'Deco Dragon (Mulberry)': ['Bam Bird Boutique Mulberry Wood', 'Bam Bird Boutique Lagoon Wood'],
    'Dark Blue Art Deco, Gold Geometric Fans': ['Bam Bird Boutique Lagoon Wood', 'Bam Bird Boutique Walnut'],
}
spec_path, man_path = sys.argv[1], sys.argv[2]
spec = json.load(open(spec_path))
for c in spec['cards']:
    name = c.get('mat') or c.get('title', '').split(' + ', 1)[-1]
    for k, v in RULES.items():
        if k in c.get('title', '') or c.get('mat') == k:
            c['mat_racks'] = list(v)
json.dump(spec, open(spec_path, 'w'), indent=1)
man = json.load(open(man_path))
for c in man['cards']:
    if c['mat'] in RULES: c['mat_racks'] = list(RULES[c['mat']])
json.dump(man, open(man_path, 'w'), indent=1, ensure_ascii=False)
print('patched', spec_path, man_path)
