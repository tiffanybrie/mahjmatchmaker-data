"""Tile set names as her albums write them (Jan 2 2027): the store title split left 'Miss Darling: - Tortoise'. Idempotent."""
NEW = {'Miss Darling: - Tortoise': 'Miss Darling Tortoise', 'Miss Darling (Lilac)': 'Miss Darling Lilac'}
def apply(G):
    n = 0
    for o in list(G['T'].values()) + list(G['D']['sets']):
        for f in ('n', 'dn', 'name'):
            if o.get(f) in NEW: o[f] = NEW[o[f]]; n += 1
    print('Miss Darling names (Jan 2):', n); return n
