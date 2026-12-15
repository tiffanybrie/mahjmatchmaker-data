#!/usr/bin/env python3
"""Build registers/current-assets.json: per tile set, the ONE current 4:5 cover, the ONE current tall reel cover, the album
slug and the album's card_style (Tiffany Dec 15 12:58pm: "Why does old stuff like that surface? It shouldn't.").
Anything that needs a cover or match cards reads this register (scripts/lib/current_assets.py); nothing globs assets/.
Inputs: assets/covers/albums/uniform-v3/*.jpg and reel-tall/*.jpg (styles read by scripts/lib/asset_style.py, overrides in
config/current-assets-overrides.json), docs/status/album-card-style.json (scripts/checks/album_card_style_check.py),
config/album-brand-pages.json (brand). A cover is only "current" when its tagline is current style; otherwise the set
gets cover=null and a 'needs' line (a work item for Main, never a question for Tiffany).
Usage: build_current_assets.py [--check]   (--check: rebuild in memory and FAIL if the file on disk differs or is stale)"""
import json, os, sys, glob, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); sys.path.insert(0, os.path.join(ROOT, 'scripts/lib'))
import asset_style as S
C = 'assets/covers/albums/'
OUT = os.path.join(ROOT, 'registers/current-assets.json')
def rel(p): return os.path.relpath(p, ROOT)
def build():
    ov = json.load(open(os.path.join(ROOT, 'config/current-assets-overrides.json')))
    cs = json.load(open(os.path.join(ROOT, 'docs/status/album-card-style.json')))
    bp = json.load(open(os.path.join(ROOT, 'config/album-brand-pages.json')))
    def style(path):
        if path in ov['covers']: return ov['covers'][path]['style'], 'override: ' + ov['covers'][path]['why']
        s, t, v = S.cover_style(os.path.join(ROOT, path)); return s, f'{t} {v}'
    slugs = {os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ROOT, C, 'uniform-v3/*.jpg')) + glob.glob(os.path.join(ROOT, C, 'reel-tall/*.jpg'))}
    slugs |= set(cs['albums'])
    for f in glob.glob(os.path.join(ROOT, 'assets/_retired/covers/albums/[0-9][0-9]-*.jpg')):
        slugs.add(os.path.basename(f)[3:].split('-mahjong-tiles')[0])
    sets = {}
    for s in sorted(slugs):
        e = {'slug': s, 'needs': []}
        cov = f'{C}uniform-v3/{s}.jpg'
        if os.path.exists(os.path.join(ROOT, cov)):
            st, why = style(cov); e['cover_style'] = st; e['cover_style_why'] = why
            e['cover'] = cov if st == 'current' else None
            if st != 'current': e['needs'].append(f'4:5 cover {cov} is {st}-style ({why}): rebuild it in the uniform format (scripts/covers/uniform_covers.py)')
        else:
            e['cover'] = None; e['cover_style'] = 'missing'; e['needs'].append('no uniform 4:5 cover: build one (scripts/covers/uniform_covers.py; old source photo under assets/_retired/covers/albums)')
        tall = f'{C}reel-tall/{s}.jpg'
        if os.path.exists(os.path.join(ROOT, tall)):
            st, why = style(tall); e['reel_cover_tall_style'] = st
            e['reel_cover_tall'] = tall if st == 'current' else None
            if st != 'current': e['needs'].append(f'tall reel cover {tall} is {st}-style ({why}): rebuild from the current 4:5 cover (scripts/social/covers/reel_tall.py)')
        else:
            e['reel_cover_tall'] = None
        a = cs['albums'].get(s)
        e['album'] = f'{s}-mahjong-tile-matches' if a and 'error' not in a else None
        e['album_url'] = f'https://www.mahjmatchmaker.com/{e["album"]}' if e['album'] else None
        e['card_style'] = (a or {}).get('card_style', 'no-album')
        e['card_counts'] = (a or {}).get('counts', {})
        if e['card_style'] == 'old': e['needs'].append('album serves old-style match cards: rebuild them by the album playbook (docs/rebuild/ledger-old-style-albums.md); social_preflight refuses them meanwhile')
        b = ov['brands'].get(s, {})
        bpg = (bp.get(f'{s}-mahjong-tile-matches') or {}).get('brand', '')
        e['brand'] = b.get('brand') or (bpg.replace('-discount-code', '').replace('-', ' ').title().replace('Omm', 'OMM') if bpg else None)
        e['brand_page'] = bpg or None
        e['collab'] = b.get('collab'); e['code_applies'] = b.get('code_applies', True)
        sets[s] = e
    return {'_about': open(__file__).read().split('"""')[1].split('\n')[0], 'built_by': 'scripts/registers/build_current_assets.py',
            'card_style_from': cs['at'], 'sets': sets}
if __name__ == '__main__':
    R = build()
    if '--check' in sys.argv:
        try: old = json.load(open(OUT))
        except Exception: print('CURRENT ASSETS REGISTER: FAIL\n  FAIL registers/current-assets.json missing'); sys.exit(1)
        F = []
        if old.get('sets') != R['sets']: F.append('registers/current-assets.json is out of date with assets/covers + docs/status/album-card-style.json: run scripts/registers/build_current_assets.py')
        age = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(R['card_style_from'].replace('Z', '+00:00'))).days
        if age > 8: F.append(f'album card styles are {age} days old: run scripts/checks/album_card_style_check.py')
        print('CURRENT ASSETS REGISTER: ' + ('FAIL' if F else 'PASS')); [print('  FAIL ' + x) for x in F]
        n = sum(1 for e in R['sets'].values() if e['needs']); print(f'  ok   {len(R["sets"])} sets; {n} with work items for Main')
        sys.exit(1 if F else 0)
    json.dump(R, open(OUT, 'w'), indent=1, ensure_ascii=False); print(f'wrote {rel(OUT)}: {len(R["sets"])} sets')
