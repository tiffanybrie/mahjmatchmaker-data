"""ALBUM PAGES ARE EVERGREEN, REFUSED AT BUILD TIME (Tiffany Dec 9: no dates, ever; Dec 18 5:45am: "they need to be evergreen. You
don't write them with launch notes because you're not going to remember to go back and change them"; Juniper and Sadie Jane carried
launch notes for five weeks). Every album builder (site/livepatch/*-album-*/build_block.py) calls guard(out) before it writes the code
block, so launch wording never reaches a page. Patterns: scripts/checks/album_launch_wording.py (dates, years, dated launch lines) and
scripts/checks/album_no_dates_live.py (the evergreen list), read from those files so there is one source each.
scripts/checks/album_builders_guarded.py fails if a builder does not call guard."""
import re, os, html as H
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'


def _patterns():
    a = open(R + 'scripts/checks/album_launch_wording.py').read()
    ns = {'re': re}; exec(a[a.index('ALLOW = '):a.index('fails = []')], ns)
    b = open(R + 'scripts/checks/album_no_dates_live.py').read()
    nb = {'re': re}; exec(b[b.index('M = '):b.index('# Her own takes')], nb)
    return ns['ALLOW'], [ns['PAT']] + nb['PATS']


def text_of(out):
    out = re.sub(r'<style.*?</style>|<script(?![^>]*ld\+json).*?</script>', ' ', out, flags=re.S | re.I)
    return ' '.join(H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'https?://\S+', ' ', out))).split())


def problems(out, allow=()):
    ALLOW, PATS = _patterns(); t = text_of(out); hits = []
    if 'mm3-launch' in out: hits.append('the mm3-launch pill')
    for P in PATS:
        for m in P.finditer(t):
            ctx = t[max(0, m.start() - 50):m.end() + 30]
            if ALLOW.search(ctx) or any(a.lower() in ctx.lower() for a in allow): continue
            hits.append(ctx)
    return hits


def guard(out, allow=()):
    """raise if the album code block carries a date or launch wording; allow = set names that contain a date (e.g. 'December 1994')"""
    h = problems(out, allow)
    if h: raise SystemExit('ALBUM BLOCK REFUSED (album pages are evergreen, Tiffany Dec 9 + Dec 18): ' + ' | '.join(h[:5]))
