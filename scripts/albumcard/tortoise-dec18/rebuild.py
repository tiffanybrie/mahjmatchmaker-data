"""Classic Tortoise rack rebuild (Tiffany Dec 18 2026 11:09am: yes to Bam Bird Lucite Tortoise first, drop OMM Tortoise Shell).
Rebuilds every live Tortoise card that pictured Middle & Main Hawksbill: tile racks = config/tile-racks-picks.json (Bam Bird Lucite
Tortoise + Peace Love Oak); mat racks = the live caption's mat racks (Hawksbill / tile racks removed); same mat, title, code band."""
import json, os, sys, io, base64, re, subprocess, html
from PIL import Image
R = '/home/claude/mahjmatchmaker-data/'
OUT = R + 'assets/cards/tortoise-bambird-dec18'
TR = json.load(open(R + 'config/tile-racks-picks.json'))['final_lists']['tortoise']
L = {o['n']: o for o in json.load(open('/home/claude/wt/tmp_aio/tort/live.json'))}
NOPCT = {'Anders Ruff', 'Mahjong Register', 'The Mahjong Press'}
def flat(im):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); return bg
    return im.convert('RGB')
def trim(im):
    g = im.convert('L').point(lambda p: 255 if p < 235 else 0); bb = g.getbbox(); return im.crop(bb) if bb else im
def crop_year(im):
    Wd, H = im.size; z = .72 if Wd >= 900 else 1.0
    cw = int(Wd * z); ch = int(cw / .973)
    if ch > H: ch = H; cw = int(ch * .973)
    return im.crop((0, H - ch, cw, H))
def crop_hol(im):
    W_, H = im.size; cw = W_; ch = int(cw / .973)
    if ch > H: ch = H; cw = int(ch * .973)
    return im.crop((0, H - ch, cw, H))
def uri(im, maxs=1500):
    im = im.copy(); im.thumbnail((maxs, maxs), Image.LANCZOS); b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=91)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
M7 = 'site/livepatch/missed-album-picks-nov07/matphotos/'
HB = 'site/livepatch/holiday-backlog-nov17/matphotos/'
# n: (brand, mat photo, holiday?)
SRC = {
 18: ('Oh My Mahjong', 'assets/albums/year-of-the-goat/mats/oh-my-mahjong-delilah.jpg', 0),
 19: ('Oh My Mahjong', 'assets/colorcards/deco/mats/oh-my-mahjong-hawthorne.jpg', 0),
 20: ('Oh My Mahjong', 'assets/albums/beaumont/mats/oh-my-mahjong-palomino.jpg', 0),
 21: ('Oh My Mahjong', 'assets/albums/beaumont/adds/oh-my-mahjong-scarlett.jpg', 0),
 22: ('Tigre de Tartan', 'LOCAL:work_tort/src/tdt-cannage-blonde.jpg:0,0,1600,1600', 0),
 23: ('Tigre de Tartan', 'work_tort/src/tdt-chinoiserie-denim.jpg', 0),
 24: ('Tigre de Tartan', 'LOCAL:work_tort/src/fc1.jpg:1647,147,2794,1294', 0),
 25: ('Tigre de Tartan', 'LOCAL:work_tort/src/tdt-domino-oxblood.jpg:520,200,1130,810', 0),
 26: ('Tigre de Tartan', 'LOCAL:work_tort/src/tdt-french-mural.jpg:0,450,950,1400', 0),
 27: ('Tigre de Tartan', 'assets/mats/gallery/tigre-de-tartan--handbook-plaid.webp', 0),
 28: ('Tigre de Tartan', 'LOCAL:assets/mats/tigre-de-tartan/el-ltimo-refresco.jpg:560,240,1130,810', 0),
 29: ('Tigre de Tartan', 'assets/blog/most-versatile-mahjong-mats/nantucket-basket-tigre-de-tartan-mahjong-mat.jpg', 0),
 30: ('Tigre de Tartan', 'LOCAL:work_tort/src/tdt-plum-peony.jpg:120,120,950,950', 0),
 31: ('Tigre de Tartan', 'LOCAL:assets/mats/tigre-de-tartan/caned-trompe-l-oeil.jpg:700,700,1400,1400', 0),
 32: ('Tigre de Tartan', 'LOCAL:assets/mats/tigre-de-tartan/el-tigre.jpg:230,290,960,1040', 0),
 33: ('Tigre de Tartan', 'LOCAL:work_tort/src/tdt-hearts-horseshoes.jpg:250,1083,1300,2133', 0),
 34: ('Tigre de Tartan', 'LOCAL:work_tort/src/tdt-mantel-mates.jpg:700,0,1600,900', 0),
 47: ('Tigre de Tartan', 'LOCAL:assets/mats/tigre-de-tartan/caned-trompe-l-oeil.jpg:690,650,1390,1350', 0),
 48: ('Oh My Mahjong', 'LOCAL:assets/launches/omm-larkspur-mat/01.jpg:150,1000,1650,2541', 0),
 49: ('Bam Bird Boutique', M7 + 'www-bambirdboutique-com-origami-leather-mat-v-51114566746421.jpg', 0),
 50: ('Oh My Mahjong', 'LOCAL:assets/launches/omm-vivienne-mat/01.jpg:0,0,2195,2195', 0),
 51: ('Anders Ruff', 'assets/blog/christmas-mats/anders-ruff-very-merry-mahj-christmas-mahjong-mat.jpg', 1),
 52: ('Oh My Mahjong', 'assets/blog/christmas-mats/oh-my-mahjong-clara-christmas-mahjong-mat.jpg', 1),
 53: ('Oh My Mahjong', 'assets/blog/christmas-mats/oh-my-mahjong-sugarplum-christmas-mahjong-mat.jpg', 1),
 54: ('Mahjong Register', 'assets/blog/christmas-mats/mahjong-register-very-merry-wreath-christmas-mahjong-mat.jpg', 1),
 55: ('Peace Love Mahjong', HB + 'plm-candy-cane-lane.jpg', 1),
 56: ('Peace Love Mahjong', HB + 'plm-peace-love-and-mistletoe.jpg', 1),
 57: ('Peace Love Mahjong', HB + 'plm-pretty-little-christmas.jpg', 1),
 58: ('Peace Love Mahjong', HB + 'plm-spirit-of-christmas.jpg', 1),
 59: ('Peace Love Mahjong', HB + 'plm-sugarplum-plaid.jpg', 1),
 60: ('Oh My Mahjong', HB + 'twilight-waltz.jpg', 1),
 61: ('Oh My Mahjong', HB + 'miracle.jpg', 1),
}
HT = {51: 'Classic Tortoise + Very Merry Mahj', 52: 'Classic Tortoise + Clara', 53: 'Classic Tortoise + Sugarplum', 54: 'Classic Tortoise + Very Merry Wreath'}
def title_of(o):
    if o['n'] in HT: return HT[o['n']]
    t = html.unescape(o['txt']); m = re.search(r'Save \d+ (.*?)(?: Mahj Matchmaker.s pick)? Mat by ', t); return m.group(1).strip()
def mat_racks(o):
    t = html.unescape(o['txt'])
    m = re.search(r'Match the mat:(.*?)(?:Why|$)', t) or re.search(r'(?:Racks shown|Rack matches):(.*?)(?:Why|$)', t)
    out = []
    for x in m.group(1).split('·'):
        x = re.sub(r'\s+', ' ', x).strip()
        x = re.split(r' (?:Shop|Retired|This mat)', x)[0].strip()
        if not x or 'Hawksbill' in x or 'Oh My Mahjong Tortoise Shell' in x or x in TR or x in out: continue
        out.append(x)
    return out
def build(only=None):
    cards = []; rep = []
    for n, (brand, src, hol) in SRC.items():
        if only and n not in only: continue
        o = L[n]; fn = o['src'].split('/')[-1]
        if src.startswith('LOCAL:'):
            _, f, c = src.split(':'); im = flat(Image.open(R + f)).crop(tuple(int(v) for v in c.split(','))); m = im
        else:
            im = trim(flat(Image.open(R + src))); m = crop_hol(im) if hol else crop_year(im)
        title = title_of(o); mr = mat_racks(o)
        c = {'slug': fn[:-4], 'set': 'tortoise', 'title': title, 'col': '#aa5a15', 'tile_file': 'assets/tiles/album/classic-tortoise.png', 'tilefit': 'cover',
             'racks': TR, 'mat_racks': mr, 'file': fn, 'code': 'SAVE WITH CODE : MAHJMATCH' if brand in NOPCT else '10% OFF  USE CODE : MAHJMATCH',
             'mat': uri(m), 'tile_brand': 'Bam Bird Boutique', 'tile_mode': 'loose'}
        if hol: c.update(hol=True, flame='data:image/png;base64,' + base64.b64encode(open(R + 'assets/brand/flame-heart-holiday.png', 'rb').read()).decode())
        cards.append(c); rep.append({'n': n, 'file': fn, 'title': title, 'mat_src': src, 'mat_racks': mr, 'holiday': bool(hol), 'src_px': im.size})
    json.dump(rep, open(R + 'work_tort/report.json', 'w'), indent=1)
    for i in range(0, len(cards), 12):
        spec = {'_note': 'Tortoise Bam Bird racks Dec 18', 'cards': cards[i:i + 12], 'max_racks': 4, 'navy': 'assets/brand/card_navy_logo_v4.png', 'true_len': True}
        json.dump(spec, open('/tmp/tort_spec.json', 'w'))
        r = subprocess.run(['python3', R + 'scripts/albumcard/gen2.py', '/tmp/tort_spec.json', OUT], capture_output=True, text=True)
        print(r.stdout[-600:], r.stderr[-1500:])
if __name__ == '__main__':
    build([int(x) for x in sys.argv[1:]] or None)
