M=[('oasis','Oasis','Elysium'),('nantucket','Nantucket','Delilah'),('papaya-spritz','Papaya Spritz','Heiress'),('smith','Smith','Hawthorne'),('juniper','Juniper','Lotus Cove'),('pippa','Pippa','Hampton'),('brownstone-bloom','Brownstone Bloom','Scarlett'),('beaumont','Beaumont','Jade')]
app='https://www.mahjmatchmaker.com/find-your-match'
gal=''.join(f'<figure><img src="i/t-{s}.jpg" width="900" height="900" loading="lazy" alt="{t} mahjong tiles on the {m} mat with racks"><figcaption>{t} <span>♥</span> {m}</figcaption></figure>' for s,t,m in M)
def card(s,t,m,cls=''): return f'<img class="{cls}" src="i/c-{s}.jpg" width="672" height="1156" alt="Match card: {t} tiles on the {m} mat">'
steps=[('Pick your tiles','Or start with a mat you love and find the tiles that belong on it.'),('Swipe the mats','♥ the ones you like, ✕ the rest. Narrow by color, brand, price or in stock.'),('Choose your racks','See them on the mat before you buy a single one.'),('Save your match card','Every piece is named on it. Send it to your group and let them vote.')]
st=''.join(f'<li><b>{i}</b><h3>{h}</h3><p>{p}</p></li>' for i,(h,p) in enumerate(steps,1))
faq=[('What mat goes with my mahjong tiles?','Pick your tile set and Find <i>Your</i> Mat-ch shows you mats that match its colors, starting with the closest. You see each one on the table with your tiles and racks.'),
('Is it free?','Yes. You can match, save cards and build your collection without paying anything.'),
('Do I need to download an app?','No. It opens in the browser on your phone, tablet or computer.'),
('Do I need an account?','No. Your collection is saved on your device. Sign in if you want it on all of them.'),
('Can I use tiles or a mat I already own?','Yes. Search for them by name and add them to My collection. If a piece is not in our catalog, you can add your own.'),
('Which mahjong brands are in it?','Oh My Mahjong, Bam Bird Boutique, My Fair Mahjong, Miss Mahjong, Virora, Sweet Jojo, Peace Love Mahjong, Anders Ruff, Britt Mills and many more.')]
fq=''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(faq))
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Find Your Mat-ch app page (draft)</title>
<meta name="claude:search" content="Second draft of the Find Your Mat-ch landing page for Mahj Matchmaker: real match cards and table pictures from the app, how it works, and questions and answers. No phone mock-ups. For review before it goes on the website.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caprasimo&family=Bitter:ital,wght@0,400;0,600;0,700;1,700&display=swap"><style>
*{{box-sizing:border-box;min-width:0}}body{{margin:0;color-scheme:light;background:#fff;color:#1c2f55;font:18px/1.55 Bitter,Georgia,serif;overflow-x:clip}}
h1,h2{{font-family:Caprasimo,Bitter,serif;font-weight:400;line-height:1.08;margin:0;text-wrap:balance}}h1{{font-size:clamp(40px,5.6vw,66px);color:#054689}}h2{{font-size:clamp(31px,4.2vw,46px);color:#054689;text-align:center}}h3{{margin:10px 0 0;font-size:20px;color:#054689;line-height:1.25}}
p{{margin:14px 0 0;text-wrap:pretty}}img{{display:block;max-width:100%;height:auto}}
.dr{{background:#062a55;color:#fff;font-size:15px;padding:10px 18px;text-align:center}}section{{padding:clamp(44px,6vw,80px) max(4vw,18px)}}.w{{max-width:1160px;margin:auto}}
.hero{{background:#fbe3ea;overflow:hidden}}.hero .w{{display:grid;grid-template-columns:.9fr 1.1fr;gap:40px;align-items:center}}.wm{{width:230px;margin-bottom:22px}}
.fan{{position:relative;aspect-ratio:1/.92}}.fan img{{position:absolute;width:47%;border-radius:18px;box-shadow:0 18px 40px #05468938;top:8%}}.fan .l{{left:0;transform:rotate(-8deg)}}.fan .r{{right:0;transform:rotate(8deg)}}.fan .m{{left:26.5%;top:0;width:47%}}
.a{{display:inline-flex;align-items:center;min-height:56px;margin-top:26px;padding:0 32px;border-radius:99px;background:#c8325f;color:#fff;font-weight:700;text-decoration:none}}.a:focus-visible,summary:focus-visible{{outline:3px solid #054689;outline-offset:3px}}
.n{{background:#054689;color:#fff;padding-block:30px}}.n .w{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;text-align:center}}.n b{{display:block;font:400 clamp(32px,4.4vw,48px)/1.1 Caprasimo,serif}}
.lead{{text-align:center;max-width:36em;margin:14px auto 0}}
.gal{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px 18px;margin-top:36px}}figure{{margin:0}}figure img{{width:100%;border-radius:14px;box-shadow:0 8px 22px #05468926}}figcaption{{text-align:center;font-weight:700;font-size:16px;margin-top:10px;line-height:1.3}}figcaption span{{color:#f56c8c}}
ol{{list-style:none;padding:0;margin:36px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}}li{{background:#fff;border-radius:20px;padding:24px 20px;text-align:center}}li b{{display:inline-grid;place-items:center;width:46px;height:46px;border-radius:99px;background:#c8325f;color:#fff;font:400 22px Caprasimo,serif}}li p{{font-size:16px;margin-top:8px}}
.own .w{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,64px);align-items:center}}.own h2{{text-align:left}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}.two img{{border-radius:18px;box-shadow:0 14px 30px #05468930}}
.q{{max-width:820px;margin:28px auto 0}}details{{border-bottom:1px solid #f0c4d3;padding:6px 0}}summary{{cursor:pointer;font-weight:700;padding:12px 0;min-height:48px}}details p{{margin:0 0 14px}}.c{{text-align:center}}
@media(max-width:820px){{.hero .w,.own .w{{grid-template-columns:minmax(0,1fr)}}.hero .w{{text-align:center}}.wm{{margin-inline:auto}}.gal{{grid-template-columns:1fr 1fr;gap:18px 12px}}ol{{grid-template-columns:1fr}}.n .w{{grid-template-columns:1fr 1fr}}.own h2,.own{{text-align:center}}}}
</style></head><body>
<div class="dr">Draft 2 for Tiffany. Nothing is on the website yet.</div>
<section class="hero"><div class="w"><div><img class="wm" src="i/wordmark.png" alt="Mahj Matchmaker"><h1>See your mahjong tiles on any mat</h1><p>Find <i><b>Your</b></i> Mat-ch™ puts your tiles, a mat and racks together on one table, so you know they go before you buy.</p><a class="a" href="{app}">Find your match ♥</a></div>
<div class="fan">{card("oasis","Oasis","Elysium","l")}{card("papaya-spritz","Papaya Spritz","Heiress","r")}{card("nantucket","Nantucket","Delilah","m")}</div></div></section>
<section class="n"><div class="w"><div><b>400+</b>tile sets</div><div><b>2,400+</b>mats</div><div><b>250+</b>racks</div><div><b>35+</b>brands</div></div></section>
<section><div class="w"><h2>It's a mat-ch!</h2><p class="lead">Every one of these was put together in the app: the tiles, the mat and the racks, all on one table.</p><div class="gal">{gal}</div><p class="c"><a class="a" href="{app}">Try yours</a></p></div></section>
<section style="background:#f6e9df"><div class="w"><h2>How it works</h2><ol>{st}</ol></div></section>
<section class="own"><div class="w"><div><h2>Start with what you own</h2><p>Add the tile sets, mats and racks in your closet. Switch to Only mine to plan game night, or see what's new that goes with what you have.</p><p>Ready to shop? Each piece links to the brand that makes it, and code <b>MAHJMATCH</b> saves at most of our partner brands.</p></div><div class="two">{card("smith","Smith","Hawthorne")}{card("brownstone-bloom","Brownstone Bloom","Scarlett")}</div></div></section>
<section style="background:#fbe3ea"><div class="w"><h2>Good questions</h2><div class="q">{fq}</div><p class="c"><a class="a" href="{app}">Find your match ♥</a></p></div></section>
</body></html>'''
open('site/index.html','w').write(html)
