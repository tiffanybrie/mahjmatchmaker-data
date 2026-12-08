"""Album page add-ons (Tiffany Dec 8 2026 1:10-1:28pm): (1) the dating-profile carousel under the colour card, (2) the Find Your Mat-ch ad band.
Fonts: NONE set here. Headings, kicker and body inherit the album page's own type (Shrikhand h2, Bitter body, .mm3-kicker, .mm3-btn).
Usage: python3 build_band.py  -> sections.html (Beaumont). SET / BRAND / slides / assets are the only per-album inputs."""
SHA_SOC = 'b53c3c56661d54363c66aa0f7f4fc74aa8a5ea45'; SHA_BAND = '78e881b808aa2af6d35ad410522bbec9f8973f15'
CDN = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@'
SET, BRAND, KEY = 'Beaumont', 'Oh My Mahjong', 'beaumont'
slides = ['1', '2', '3', '4', '5', '6', '6b-play-the-field', '6c-play-the-field-2', '7']
car = ''.join(f'<div class="mmx-sl"><img src="{CDN}{SHA_SOC}/assets/social/{KEY}-launch/intro-framed/{s}.jpg" data-lb="" alt="{SET} dating profile, card {n}" loading="lazy" width="1080" height="1350"></div>' for n, s in enumerate(slides, 1))
B = f'{CDN}{SHA_BAND}/assets/albums/fym-band/{KEY}/'
steps = [('1', 'Tiles', f'Start with {SET}. It&rsquo;s already waiting for you.'),
         ('2', 'Mats', f'Swipe hundreds of mats under {SET}, current and retired. Filter by color, brand or price.'),
         ('3', 'Racks', 'Add racks and see the whole table: from above, up close or aerial.'),
         ('4', 'Card', 'Heart your favorites and make as many match cards as you like, to save and share.')]
html = f'''<style>
.mmx-prof{{max-width:1000px;margin:44px auto 8px;padding:0 16px;text-align:center}}
.mmx-prof p.mmx-sub{{margin:0 auto 14px;max-width:640px}}
.mmx-car{{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 4px 10px;-webkit-overflow-scrolling:touch;scrollbar-width:none}}
.mmx-car::-webkit-scrollbar{{display:none}}
.mmx-sl{{flex:0 0 min(78%,380px);scroll-snap-align:center}}
.mmx-sl img{{width:100%;height:auto;display:block;border-radius:14px;box-shadow:0 2px 10px rgba(5,70,137,.12)}}
.mmx-dots{{display:flex;gap:6px;justify-content:center;margin-top:6px}}.mmx-dots i{{width:7px;height:7px;border-radius:50%;background:#e3d6c8}}.mmx-dots i.on{{background:#c8325f}}
.mmx-fym{{max-width:1080px;margin:48px auto 16px;padding:0 16px}}
.mmx-in{{display:grid;grid-template-columns:minmax(0,500px) minmax(0,1fr);gap:20px 40px;align-items:center;background:linear-gradient(160deg,#fde7ee 0%,#fbf0e6 100%);border-radius:28px;padding:40px 44px;overflow:hidden}}
.mmx-in>*{{min-width:0}}
.mmx-vis{{max-width:500px;width:100%;margin:0 auto}}
.mmx-stage{{position:relative;aspect-ratio:1/0.96;width:100%}}
.mmx-card{{position:absolute;width:46%;top:9%;border-radius:10px;box-shadow:0 10px 24px rgba(29,43,79,.22);display:block}}
.mmx-card.a{{left:0;transform:rotate(-9deg)}}.mmx-card.b{{right:0;transform:rotate(9deg)}}
.mmx-phone{{position:absolute;left:50%;top:0;width:50%;transform:translateX(-50%);border-radius:30px;padding:7px;background:#1d2b4f;box-shadow:0 18px 40px rgba(29,43,79,.38)}}
.mmx-phone img{{width:100%;display:block;border-radius:24px}}
.mmx-stage img{{height:auto!important;max-width:none}}
.mmx-cap{{text-align:center;font-size:13px;font-style:italic;margin:10px 0 0;opacity:.8}}
.mmx-copy h2{{text-align:left!important;margin:0 0 .3em;text-wrap:balance}}
.mmx-nw{{white-space:nowrap}}
.mmx-lead{{margin:0 0 18px;font-size:1.06em}}
.mmx-steps{{list-style:none!important;margin:0 0 16px!important;padding:0!important;display:grid;gap:11px}}
.mmx-steps li{{display:grid;grid-template-columns:34px 1fr;gap:12px;align-items:start;margin:0}}
.mmx-steps b.n{{width:30px;height:30px;border-radius:50%;background:#c8325f;color:#fff;display:grid;place-items:center;font-size:15px;line-height:1}}
.mmx-steps strong{{display:block;letter-spacing:.06em;text-transform:uppercase;font-size:13px;color:#c8325f}}
.mmx-shop{{background:#fff;border-radius:16px;padding:14px 18px;margin:0 0 20px;box-shadow:0 2px 10px rgba(200,50,95,.10)}}
.mmx-shop strong.t{{display:block;font-size:1.08em;margin-bottom:2px}}
.mmx-code{{display:inline-block;background:#1d2b4f;color:#fff;border-radius:6px;padding:1px 8px;letter-spacing:.06em;font-weight:700}}
.mmx-go{{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center}}
.mmx-go .mm3-btn{{font-size:16px;padding:13px 26px;background:#c8325f}}
.mmx-go span{{font-size:14px;opacity:.85}}
@media(max-width:820px){{.mmx-in{{grid-template-columns:1fr;padding:28px 20px 30px}}.mmx-copy{{text-align:center}}.mmx-copy h2{{text-align:center!important}}.mmx-steps li,.mmx-shop{{text-align:left}}.mmx-go{{justify-content:center}}.mmx-fym .mmx-in .mmx-copy h2{{font-size:clamp(24px,7.2vw,34px)!important;line-height:1.15!important}}.mmx-go .mm3-btn{{font-size:15px;padding:13px 18px;white-space:nowrap}}}}
</style>
<section class="mmx-prof" id="{KEY}-profile"><h2>Meet {SET}</h2><p class="mmx-sub">Swipe through {SET}&rsquo;s dating profile.</p>
<div class="mmx-car">{car}</div><div class="mmx-dots">{'<i></i>' * len(slides)}</div></section>
<section class="mmx-fym" id="find-your-match"><div class="mmx-in">
<div class="mmx-vis"><div class="mmx-stage">
<img class="mmx-card a" src="{B}card-a.jpg" alt="A {SET} match card made in Find Your Mat-ch" loading="lazy" width="480" height="853">
<img class="mmx-card b" src="{B}card-b.jpg" alt="Another {SET} match card made in Find Your Mat-ch" loading="lazy" width="480" height="853">
<div class="mmx-phone"><img src="{B}phone.jpg" alt="{SET} tiles on a mat in Find Your Mat-ch, shown on a phone" loading="lazy" width="585" height="992"></div></div>
<p class="mmx-cap">{SET} in Find Your Mat-ch, with two match cards made there</p>
</div>
<div class="mmx-copy"><p class="mm3-kicker">Two ways to match {SET}</p><h2>Now match <span class="mmx-nw">{SET} yourself</span></h2>
<p class="mmx-lead">Below are my matches. In <strong>Find <em>Your</em> Mat-ch&trade;</strong>, our free matching tool, you do the matching.</p>
<ul class="mmx-steps">{''.join(f'<li><b class="n">{n}</b><span><strong>{t}</strong>{d}</span></li>' for n, t, d in steps)}</ul>
<div class="mmx-shop"><strong class="t">Then shop your match, right from the app.</strong>Use code <span class="mmx-code">MAHJMATCH</span> to save at our partner brands like {BRAND}.</div>
<p class="mmx-go"><a class="mm3-btn mm3-btn-l" href="https://www.mahjmatchmaker.com/find-your-match">Match {SET} in Find Your Mat-ch</a><span>Free to use, on your phone or computer.</span></p></div>
</div></section>
<script>(function(){{var c=document.querySelector('.mmx-car'),d=document.querySelectorAll('.mmx-dots i');if(!c)return;function u(){{var w=c.firstElementChild.getBoundingClientRect().width+12,k=Math.round(c.scrollLeft/w);d.forEach(function(x,i){{x.classList.toggle('on',i===k)}})}}c.addEventListener('scroll',u,{{passive:true}});u()}})();</script>
'''
open(__file__.rsplit('/', 1)[0] + '/sections.html', 'w').write(html)
