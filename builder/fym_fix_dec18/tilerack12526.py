"""FYM (Tiffany Dec 18 2026 5:47am): "we don't suggest Bambird racks in Find Your Match for those tiles, and it should be our first pick.
And it is my pick ... It should suggest the same tortoise racks that go with those tiles, which is Bambird Boutique's tortoise racks."
Classic Tortoise + East Meets West Tortoise Shell (Bam Bird Boutique) -> first rack suggestion is Bam Bird Boutique Lucite - Tortoise,
on every mat. A brand lock / racks filter to another brand still wins, and so does a rack she or the user picked for that card.
Idempotent. usage: tilerack12526.py <index.html>"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
MARK = '/*v12526 tile-set racks first*/'
if MARK in s: print('tilerack12526: already applied'); sys.exit(0)
BB = "www.bambirdboutique.com/lucite-rack-and-pusher-set-set-include-4-racks-and-4-pushers?v=51322611466549"
assert s.count('"' + BB + '":{"n":"Bam Bird Boutique Lucite') == 1, 'Bam Bird tortoise rack key not found'
for slug in ('tortoise', 'bam-bird-boutique-east-meets-west-tortoise-shell'):
    assert s.count('{"slug":"%s","name":' % slug) == 1, slug
a = "const B=rkBrand(),inB=k=>!B||(R[k]&&R[k].bn===B);const her=herFor(s,mat).filter(k=>rackOK(k,s)&&inB(k));if(her.length&&!B)return her.find(k=>!OOS('r',k))||her[0];"
assert s.count(a) == 1, 'pickRack anchor'
i = a.index('const her=')
b = (a[:i] + "const TFR={'tortoise':['%s'],'bam-bird-boutique-east-meets-west-tortoise-shell':['%s']};const tf=(TFR[s.slug]||[]).filter(k=>R[k]&&rackTV(k,s)&&inB(k));if(tf.length)return tf.find(k=>!OOS('r',k))||tf[0];%s" % (BB, BB, MARK) + a[i:])
open(p, 'w', encoding='utf-8').write(s.replace(a, b)); print('tilerack12526: applied')
