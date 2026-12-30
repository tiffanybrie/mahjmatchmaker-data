"""Album page add-ons (Tiffany Dec 8 2026 1:10-1:28pm): (1) the dating-profile carousel under the colour card, (2) the Find Your Mat-ch ad band.
Fonts: NONE set here. Headings, kicker and body inherit the album page's own type (Shrikhand h2, Bitter body, .mm3-kicker, .mm3-btn).
Usage: python3 build_band.py ["Set name" "Brand" key]  -> band-<key>.html (band only, the file to paste) + sections.html. SET / BRAND / slides / assets are the only per-album inputs."""
SHA_SOC = 'b53c3c56661d54363c66aa0f7f4fc74aa8a5ea45'; SHA_BAND = 'f68b66de206ddb704691bdca4c2b130e7a2a53c7'
CDN = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@'
import sys
SET, BRAND, KEY = sys.argv[1:4] if len(sys.argv) > 3 else ('Beaumont', 'Oh My Mahjong', 'beaumont')
slides = ['1', '2', '3', '4', '5', '6', '6b-play-the-field', '6c-play-the-field-2', '7']
# a long set name must be free to wrap before "yourself" or the headline is cut off on wide screens (Year of the Goat, Dec 30)
HEAD = f'<span class="mmx-nw">{SET} yourself</span>' if len(SET) <= 10 else f'<span class="mmx-nw">{SET}</span> yourself'
# same reason on phones: the one-line button spills out of the card with a long name
BTN = '' if len(SET) <= 10 else ' style="white-space:normal;text-align:center;line-height:1.3"'
car = ''.join(f'<div class="mmx-sl"><img src="{CDN}{SHA_SOC}/assets/social/{KEY}-launch/intro-framed/{s}.jpg" data-lb="" alt="{SET} dating profile, card {n}" loading="lazy" width="1080" height="1350"></div>' for n, s in enumerate(slides, 1))
B = f'{CDN}{SHA_BAND}/assets/albums/fym-band/{KEY}/'
steps = [('1', 'Tiles', f'Start with {SET}.'),
         ('2', 'Mats', 'Swipe mats, current and retired. Filter by color, brand or price.'),
         ('3', 'Racks', 'Add racks and see the whole table.'),
         ('4', 'Match card', 'Heart your favorites and make as many match cards as you like.'),
         ('5', 'Shop', f'Shop your match right from the app. Code <span class="mmx-code">MAHJMATCH</span> saves at partner brands like {BRAND}.')]
html = f'''<style>
.mmx-prof{{max-width:1000px;margin:44px auto 8px;padding:0 16px;text-align:center}}
.mmx-prof p.mmx-sub{{margin:0 auto 14px;max-width:640px}}
.mmx-car{{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 4px 10px;-webkit-overflow-scrolling:touch;scrollbar-width:none}}
.mmx-car::-webkit-scrollbar{{display:none}}
.mmx-sl{{flex:0 0 min(78%,380px);scroll-snap-align:center}}
.mmx-sl img{{width:100%;height:auto;display:block;border-radius:14px;box-shadow:0 2px 10px rgba(5,70,137,.12)}}
.mmx-dots{{display:flex;gap:6px;justify-content:center;margin-top:6px}}.mmx-dots i{{width:7px;height:7px;border-radius:50%;background:#e3d6c8}}.mmx-dots i.on{{background:#c8325f}}
.mmx-fym{{max-width:1080px;margin:48px auto 16px!important;padding:0 16px}}
.mmx-in{{display:grid;grid-template-columns:minmax(0,500px) minmax(0,1fr);gap:16px 36px;align-items:center;background:linear-gradient(160deg,#fde7ee 0%,#fbf0e6 100%);border-radius:28px;padding:40px 44px;overflow:hidden}}
.mmx-in>*{{min-width:0}}
.mmx-head{{grid-column:2;grid-row:1;align-self:end}}.mmx-vis{{grid-column:1;grid-row:1/3}}.mmx-copy{{grid-column:2;grid-row:2;align-self:start}}
.mmx-head h2{{text-align:left!important;margin:0;text-wrap:balance;font-size:clamp(28px,2.7vw,40px)!important;line-height:1.15!important}}
.mmx-vis{{max-width:540px;width:100%;margin:0 auto}}
.mmx-stage{{position:relative;aspect-ratio:1/1.06;width:100%}}
.mmx-card{{position:absolute;width:45%;top:14%;border-radius:10px;box-shadow:0 10px 24px rgba(29,43,79,.22);display:block}}
.mmx-card.a{{left:0;transform:rotate(-9deg)}}.mmx-card.b{{right:0;transform:rotate(9deg)}}
.mmx-phone{{position:absolute;left:50%;top:0;width:52%;transform:translateX(-50%);filter:drop-shadow(0 18px 30px rgba(29,43,79,.30))}}
.mmx-phone .mmx-fr{{width:100%;display:block;position:relative}}
.mmx-scr{{position:absolute;left:5.95%;top:2.62%;width:88.1%;height:94.76%;object-fit:cover;border-radius:12% / 5.6%;background:#fff}}
.mmx-stage img{{height:auto!important;max-width:none}}
.mmx-cap{{text-align:center;font-size:13px;font-style:italic;margin:10px 0 0;opacity:.8}}
.mmx-copy h2{{text-align:left!important;margin:0 0 .3em;text-wrap:balance}}
.mmx-nw{{white-space:nowrap}}
.mmx-lead{{margin:0 0 18px;font-size:1.06em}}
.mmx-steps{{list-style:none!important;margin:0 0 22px!important;padding:0!important;display:grid;gap:11px}}
.mmx-steps li{{display:grid;grid-template-columns:34px 1fr;gap:12px;align-items:start;margin:0}}
.mmx-steps b.n{{width:30px;height:30px;border-radius:50%;background:#c8325f;color:#fff;display:grid;place-items:center;font-size:15px;line-height:1}}
.mmx-steps strong{{display:block;letter-spacing:.06em;text-transform:uppercase;font-size:13px;color:#c8325f}}
.mmx-steps .d{{display:block;text-wrap:balance}}.mmx-lead{{text-wrap:balance}}
.mmx-steps li.shop{{background:#fff;border-radius:16px;padding:12px 14px;margin:2px -14px 0;box-shadow:0 2px 10px rgba(200,50,95,.10)}}
.mmx-chips{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px!important;padding:0!important;list-style:none!important}}
.mmx-chips li{{display:flex;align-items:center;gap:7px;background:#fff;border-radius:999px;padding:6px 14px 6px 6px;font-weight:700;font-size:15px;color:#c8325f;box-shadow:0 2px 8px rgba(200,50,95,.12);margin:0}}
.mmx-chips b{{width:24px;height:24px;border-radius:50%;background:#c8325f;color:#fff;display:grid;place-items:center;font-size:13px}}
.mmx-codeline{{margin:14px 0 0;font-size:15px;text-wrap:balance}}
.mmx-shop{{background:#fff;border-radius:16px;padding:14px 18px;margin:0 0 20px;box-shadow:0 2px 10px rgba(200,50,95,.10)}}
.mmx-shop strong.t{{display:block;font-size:1.08em;margin-bottom:2px}}
.mmx-code{{display:inline-block;background:#1d2b4f;color:#fff;border-radius:6px;padding:1px 8px;letter-spacing:.06em;font-weight:700}}
.mmx-go{{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center}}
.mmx-go .mm3-btn{{font-size:16px;padding:13px 26px;background:#c8325f}}
.mmx-go span{{font-size:14px;opacity:.85}}
@media(max-width:820px){{.mmx-in{{grid-template-columns:1fr;padding:28px 18px 30px}}.mmx-head,.mmx-vis,.mmx-copy{{grid-column:1;grid-row:auto}}.mmx-head{{text-align:center}}.mmx-head h2{{text-align:center!important;font-size:clamp(24px,7.2vw,34px)!important;line-height:1.15!important}}.mmx-copy{{text-align:center}}.mmx-copy h2{{text-align:center!important}}.mmx-steps li,.mmx-steps .d{{display:block;text-wrap:balance}}.mmx-lead{{text-wrap:balance}}
.mmx-steps li.shop{{background:#fff;border-radius:16px;padding:12px 14px;margin:2px -14px 0;box-shadow:0 2px 10px rgba(200,50,95,.10)}}
.mmx-chips{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px!important;padding:0!important;list-style:none!important}}
.mmx-chips li{{display:flex;align-items:center;gap:7px;background:#fff;border-radius:999px;padding:6px 14px 6px 6px;font-weight:700;font-size:15px;color:#c8325f;box-shadow:0 2px 8px rgba(200,50,95,.12);margin:0}}
.mmx-chips b{{width:24px;height:24px;border-radius:50%;background:#c8325f;color:#fff;display:grid;place-items:center;font-size:13px}}
.mmx-codeline{{margin:14px 0 0;font-size:15px;text-wrap:balance}}
.mmx-shop{{text-align:left}}.mmx-go{{justify-content:center}}.mmx-fym .mmx-in .mmx-copy h2{{font-size:clamp(24px,7.2vw,34px)!important;line-height:1.15!important}}.mmx-go .mm3-btn{{font-size:15px;padding:13px 18px;white-space:nowrap}}}}
</style>
<section class="mmx-prof" id="{KEY}-profile"><h2>Meet {SET}</h2><p class="mmx-sub">Swipe through {SET}&rsquo;s dating profile.</p>
<div class="mmx-car">{car}</div><div class="mmx-dots">{'<i></i>' * len(slides)}</div></section>
<section class="mmx-fym" id="find-your-match"><div class="mmx-in">
<div class="mmx-head"><p class="mm3-kicker">Two ways to match {SET}</p><h2>Now match {HEAD}</h2></div>
<div class="mmx-vis"><div class="mmx-stage">
<img class="mmx-card a" src="{B}card-a.jpg" alt="A {SET} on-the-table match card made in Find Your Mat-ch" loading="lazy" width="480" height="853">
<img class="mmx-card b" src="{B}card-b.jpg" alt="Another {SET} match card made in Find Your Mat-ch" loading="lazy" width="480" height="853">
<div class="mmx-phone"><video class="mmx-scr" src="{B}screen.mp4" poster="{B}screen-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{SET} tiles in Find Your Mat-ch as different mats swipe underneath"></video><img class="mmx-fr" src="{B}frame.webp" alt="" width="664" height="1336"></div></div>
</div>
<div class="mmx-copy">
<p class="mmx-lead">Below are my matches. Make your own in <strong class="mmx-nw">Find <em>Your</em> Mat&#8209;ch&trade;</strong>: see {SET} on any mat, add racks, and shop your match.</p>
<ul class="mmx-chips">{''.join(f'<li><b>{n}</b>{t}</li>' for n, t, d in steps)}</ul>
<p class="mmx-go"><a class="mm3-btn mm3-btn-l"{BTN} href="https://www.mahjmatchmaker.com/find-your-match">Match {SET} in Find Your Mat-ch</a></p>
<p class="mmx-codeline">Code <span class="mmx-code">MAHJMATCH</span> saves at <span class="mmx-nw">{BRAND}.</span></p></div>
</div></section>
<script>(function(){{var c=document.querySelector('.mmx-car'),d=document.querySelectorAll('.mmx-dots i');if(!c)return;function u(){{var w=c.firstElementChild.getBoundingClientRect().width+12,k=Math.round(c.scrollLeft/w);d.forEach(function(x,i){{x.classList.toggle('on',i===k)}})}}c.addEventListener('scroll',u,{{passive:true}});u()}})();</script>
'''
open(__file__.rsplit('/', 1)[0] + '/sections.html', 'w').write(html)
import re
band = re.sub(r'<section class="mmx-prof".*?</section>\n', '', html, flags=re.S)
band = re.sub(r'<script>.*?</script>\n', '', band, flags=re.S)
open(__file__.rsplit('/', 1)[0] + f'/band-{KEY}.html', 'w').write(band)
