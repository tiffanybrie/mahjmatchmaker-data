"""Tile widths for sets added after the Nov 1 rack-fit research (Dec 20). RFIT (ui112 E) treats a tile with no width as LARGE, so an
18.5-inch rack never 'fits' it: Oh My Mahjong's own racks sank to ~#250 behind every other brand for Juniper, Sadie Jane, Oasis,
Beaumont and LSF Coquette (gate [60]: Beaumont 51 + Sadie Jane 39 + Juniper 26 lines live). Widths from each product page, Dec 20
2026: 0.87" W x 0.6" D x 1.25" H. Source rows live in config/fym-rack-fit-nov01.json (sets), same as rackfit112.py.
apply(h) -> (h, changed). Also: missing(D) lists visible sets whose tile has no width whose own brand's racks are short (split_release refuses a build with any)."""
import os, json
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'


def missing(D):
    # the harm is narrow: a set whose OWN brand sells short (<= 18.5 in) racks and has no tile width sinks its own racks. Only those block.
    short = {r.get('bn') for r in D['racks'].values() if not r.get('hid') and r.get('len') and r['len'] <= 18.5}
    return [s['slug'] for s in D['sets'] if not s.get('hid') and (D['tiles'].get(s['tile']) or {}).get('tw') is None
            and (s.get('maker') in short or (D['tiles'].get(s['tile']) or {}).get('bn') in short)]


def apply(h):
    i = h.index('const D=') + 8; D, e = json.JSONDecoder().raw_decode(h[i:]); e += i
    F = json.load(open(R + 'config/fym-rack-fit-nov01.json'))['sets']; ch = []
    for s in D['sets']:
        x = F.get(s['slug']); t = D['tiles'].get(s['tile'])
        if x and x.get('tw') and t is not None and t.get('tw') != x['tw']: t['tw'] = x['tw']; ch.append(s['slug'])
    return h[:i] + json.dumps(D, separators=(',', ':'), ensure_ascii=False) + h[e:], ch, missing(D)
