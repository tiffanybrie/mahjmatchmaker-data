"""Apply the Dec 1 OMM page bundle to the CURRENT code block text (read from the editor at paste time).
Usage: python3 apply.py <current_block.html> <out.html>
Does NOT touch any date: the month roll does that in the same save."""
import sys, json, re, os
D = os.path.dirname(os.path.abspath(__file__))
src = open(sys.argv[1]).read()
out = src
# 1. H1
assert out.count('<h1>Oh My Mahjong</h1>') == 1, 'H1 not found exactly once'
out = out.replace('<h1>Oh My Mahjong</h1>', '<h1>Oh My Mahjong Discount Code + Honest Review: MAHJMATCH for 10% Off</h1>')
# 2. worth-it section before "Where Oh My Mahjong shows up"
anchor = '<section><h2>Where Oh My Mahjong shows up on Mahj Matchmaker</h2>'
assert out.count(anchor) == 1 and 'id="worth-it"' not in out
out = out.replace(anchor, open(os.path.join(D, 'worth-it-section.html')).read().strip() + '\n' + anchor)
# 3. FAQ: worth-it question (visible + schema), travel answer names Debutante
q = 'Is Oh My Mahjong worth the money?'
a = ('In my experience as an instructor, yes, especially for their tile sets and neoprene mats: standout artwork, '
     'easy-to-read faces for beginners and great durability. For racks and bags I often mix and match with 20" acrylic '
     'racks and multi-purpose totes, depending on how you play and travel. My full breakdown is above.')
first_faq = '<details><summary>Does the old MJTI 20% code still work at Oh My Mahjong?</summary>'
assert out.count(first_faq) == 1
out = out.replace(first_faq, f'<details><summary>{q}</summary><p>{a.replace(chr(34), "&Prime;").replace("above.", "<a href=\"#worth-it\">above</a>.")}</p></details>\n' + first_faq)
old_travel = 'Yes. Oh My Mahjong carries travel-size tile sets in addition to full-size sets.'
new_travel = 'Yes. Oh My Mahjong carries smaller, lightweight Debutante tile sets (great for travel and for kids) alongside its full-size American mahjong sets.'
assert out.count(old_travel) >= 1
out = out.replace(old_travel, new_travel)
# schema
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', out, re.S)
data = json.loads(m.group(1))
faq = [g for g in data['@graph'] if g.get('@type') == 'FAQPage'][0]
names = [x['name'] for x in faq['mainEntity']]
if q not in names:
    faq['mainEntity'].insert(1, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a.replace(' My full breakdown is above.', '')}})
for x in faq['mainEntity']:
    if x['acceptedAnswer']['text'] == old_travel: x['acceptedAnswer']['text'] = new_travel
out = out[:m.start(1)] + json.dumps(data, ensure_ascii=False) + out[m.end(1):]
open(sys.argv[2], 'w').write(out)
print('ok', len(src), '->', len(out))
