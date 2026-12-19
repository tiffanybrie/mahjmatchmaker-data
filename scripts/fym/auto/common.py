"""Shared helpers for the FYM auto release (scripts/fym/auto/RUNBOOK.md)."""
import os, re, json, datetime, urllib.request, urllib.parse, hashlib

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')) + '/'
WORK = os.environ.get('FYM_AUTO_WORK', '/tmp/fymauto')
ET = datetime.timezone(datetime.timedelta(hours=-5))
UA = {'User-Agent': 'Mozilla/5.0 (compatible; MahjMatchmakerFYM/1.0; +https://www.mahjmatchmaker.com)'}
RAW_LIVE = 'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/fym-site-preview/site-app/live.json'
JSD = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@'
RAWB = 'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/'
dec = json.JSONDecoder()


def now(): return datetime.datetime.now(ET)


def get(url, timeout=40, binary=False):
    # Dec 19: jsDelivr answered our own burst with 429 once; the same pinned file is on raw GitHub, so retry there, then back off
    import re as _re, time as _t
    urls = [url]; m = _re.match(r'https://cdn\.jsdelivr\.net/gh/tiffanybrie/mahjmatchmaker-data@([0-9a-f]{40})/(.+)$', url)
    if m: urls.append(f'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/{m.group(1)}/{m.group(2)}')
    err = None
    for k in range(3):
        for u in urls:
            try:
                r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=timeout).read()
                return r if binary else r.decode('utf-8', 'replace')
            except Exception as e: err = e
        _t.sleep(5 * (k + 1))
    raise err


def getjson(url, timeout=40): return json.loads(get(url, timeout))


def load(p):
    h = open(p, encoding='utf-8').read(); i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8; D, e = dec.raw_decode(h[i:]); return h, i, e + i, D


def dump(h, i, end, D): return h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]


def cfg_span(h):
    m = re.search(r'CFG=(\{"v":1,"bases":)', h); ci = m.start(1); cfg, ce = dec.raw_decode(h[ci:]); return cfg, ci, ce + ci


def version(h):
    v = re.findall(r'Find Your Mat-ch (\d+)\.(\d+)\.(\d+)', h); assert len(set(v)) == 1, v; return '.'.join(v[0])


def bump(v): a, b, c = map(int, v.split('.')); return f'{a}.{b}.{c + 1}'


def folder(v): a, b, c = v.split('.'); return f'fym-v{a}{b}-{c}'   # 1.25.23 -> fym-v125-23


def tag(v): return 'auto' + v.replace('.', '')                    # 1.25.23 -> auto12523


def host(u): return urllib.parse.urlparse(u or '').netloc.lower()


def nohost(h): return h[4:] if h.startswith('www.') else h


def handle_of(u):
    """(host, handle) of a product link, direct or through /discount/CODE?redirect=, else None."""
    if not u: return None
    p = urllib.parse.urlparse(u); q = urllib.parse.parse_qs(p.query); path = p.path
    if 'redirect' in q: path = urllib.parse.urlparse(q['redirect'][0]).path
    m = re.search(r'/products?/([^/?#]+)', path)
    return (p.netloc.lower(), m.group(1).lower()) if m else None


def slug(s): return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and'))).strip('-')


def key_id(s): return hashlib.md5(s.encode()).hexdigest()[:10]


def jload(p, default=None):
    try: return json.load(open(p, encoding='utf-8'))
    except FileNotFoundError: return default


def jsave(p, o, indent=1):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + '.tmp'; json.dump(o, open(tmp, 'w', encoding='utf-8'), indent=indent, ensure_ascii=False); os.replace(tmp, p)


def state_path(): return os.path.join(WORK, 'state.json')


def state(): return jload(state_path(), {})


def save_state(s): jsave(state_path(), s)
