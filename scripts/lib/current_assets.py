"""Read registers/current-assets.json. The ONLY way scripts get a set's cover, tall reel cover or album (Dec 15 rule).
  cover(slug) / tall(slug) -> absolute path of the CURRENT asset, or raises NotCurrent with what is missing.
  entry(slug) -> the register row. Never glob assets/ for a set name."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
class NotCurrent(Exception): pass
def _reg(): return json.load(open(os.path.join(ROOT, 'registers/current-assets.json')))['sets']
def entry(slug):
    s = _reg().get(slug)
    if not s: raise NotCurrent(f'{slug}: not in registers/current-assets.json')
    return s
def _get(slug, k):
    e = entry(slug)
    if not e.get(k): raise NotCurrent(f"{slug}: no current {k} ({'; '.join(e['needs']) or 'none registered'})")
    return os.path.join(ROOT, e[k])
def cover(slug): return _get(slug, 'cover')
def tall(slug): return _get(slug, 'reel_cover_tall')
def cards_ok(slug): return entry(slug).get('card_style') == 'current'
