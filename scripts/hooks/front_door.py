#!/usr/bin/env python3
"""UserPromptSubmit hook (Tiffany Nov 6 2026): before EVERY reply in EVERY chat, show what is broken or overdue.
- pulls the repo (quiet, 10s cap)
- live code/date check (scripts/checks/live_codes_check.py), re-run if the cached result is older than 3 hours
- docs/OVERDUE.md lines + DESK 'Blocked, approved' items
- coverage GAP lines (top 8) from docs/status/coverage.json (scripts/checks/coverage_check.py; file read only)
Prints nothing when all is clear. Output becomes context for the chat, which must deal with it FIRST."""
import subprocess, json, os, re, sys, datetime
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(R)
def run(cmd,t):
    try: return subprocess.run(cmd,shell=True,capture_output=True,text=True,timeout=t).stdout
    except Exception: return ''
# Dec 15: never autostash. A 10s-timeout pull killed mid-autostash dropped 236 staged renames into a dangling stash
# (recovered by hand from git fsck). Pull only on a clean tree; otherwise fetch and say so.
_dirty=run('git status --porcelain --untracked-files=no',10).strip()
if _dirty: run('git fetch -q origin',20)
else: run('git pull -q --rebase',20)
out=[];_pr=[]
if _dirty: out.append('NOTE: uncommitted changes here, so the front door fetched but did not pull: commit + push, then the next turn pulls.')
try:
    pr=json.load(open('config/pause-recovery-2026-11.json'))
    op=[x for x in pr['items'] if not x.get('done')]
    if op:
        _pr=[f"PAUSE RECOVERY (Nov 25-29 pause, {len(op)} open; Main owns; close ONLY with proof in config/pause-recovery-2026-11.json):"]
        _pr+=['  - '+x['id']+': '+x['what'][:220] for x in op]
except Exception: pass
st='docs/status/live-check.json'
try:
    age=(datetime.datetime.now()-datetime.datetime.fromisoformat(json.load(open(st))['at'])).total_seconds()/3600
except Exception: age=99
if age>3: run('python3 scripts/checks/live_codes_check.py',45)
try:
    j=json.load(open(st))
    if j['fails']: out.append(f"LIVE SITE IS WRONG ({len(j['fails'])}, checked {j['at']}): fix in Squarespace NOW if Chrome is up, then re-run scripts/checks/live_codes_check.py until PASS:"); out+= ['  - '+f for f in j['fails'][:15]]
except Exception: pass
try:
    import subprocess as _sp
    _r=_sp.run(['python3','scripts/checks/code_expiry_check.py'],capture_output=True,text=True,timeout=40)
    _l=[x for x in _r.stdout.splitlines() if x.startswith(('FAIL ','WARN '))]
    if _l: out.append('TEMPORARY DISCOUNT RATES (config/code-truth.json temporary): revert on time:'); out+=['  - '+x for x in _l]
except Exception: pass
try:
    # Dec 13 (Tiffany 7:03pm): ONE payout record = docs/payouts/*.csv -> Payout Tracker Q3r6wMhYLqoyJSYnfKmtH2; HQ keeps none.
    _rp=_sp.run(['python3','scripts/checks/payout_single_source.py'],capture_output=True,text=True,timeout=30)
    _lp=[x.strip() for x in _rp.stdout.splitlines() if x.strip().startswith('FAIL ')]
    if _lp: out.insert(0,'PAYOUT RECORD NOT SINGLE/CURRENT (docs/PAYOUT-RECONCILE.md "One record"): fix before any money write:'); out[1:1]=['  - '+x for x in _lp]
except Exception: pass
try:
    # Main Dec 14 6:05pm (Tiffany 5:44pm: "a page that hasn't been indexed? That should be an alarm somewhere.")
    _rn=_sp.run(['python3','scripts/checks/never_indexed_check.py'],capture_output=True,text=True,timeout=60)
    _ln=[x.strip() for x in _rn.stdout.splitlines() if x.startswith('NEVER SENT TO GOOGLE')]
    if _ln: out.insert(0,'CODE PAGES NEVER SENT TO GOOGLE (indexing sitting clears; scripts/checks/never_indexed_check.py):'); out[1:1]=['  - '+x for x in _ln]
except Exception: pass
try:
    # Dec 15 12:58pm (Tiffany, Coquette reel: old cover + old cards reached her): retired assets quarantined, one current-asset register,
    # old-style albums listed as Main's work list. docs/rebuild/PASTE-2026-12-15-retired-assets-and-social-gates.md items 1-3.
    _ra=_sp.run(['python3','scripts/checks/retired_asset_check.py'],capture_output=True,text=True,timeout=60)
    _rb=_sp.run(['python3','scripts/registers/build_current_assets.py','--check'],capture_output=True,text=True,timeout=120)
    _la=[x.strip() for x in (_ra.stdout+_rb.stdout).splitlines() if x.strip().startswith('FAIL ')]
    _cs=json.load(open('docs/status/album-card-style.json'))['albums']; _old=sorted(k for k,v in _cs.items() if v.get('card_style')=='old')
    if _old: _la.append(f'FAIL {len(_old)} of {len(_cs)} live albums still serve OLD-style match cards (work list: docs/rebuild/ledger-old-style-albums.md; social_preflight refuses them)')
    if _la: out.insert(0,'OLD ASSETS CAN SURFACE (retired_asset_check / current-assets register / album card styles):'); out[1:1]=['  - '+x for x in _la]
except Exception as _e: out.insert(0,'OLD ASSETS CHECK DID NOT RUN: '+str(_e)[:120])
try:
    # Brief 2026-12-15 item 6 (Bloomjong's approval sat unread 25h): any approval for a brand not in the partner register, or a search older than 26h.
    _ra=_sp.run(['python3','scripts/checks/approval_sweep.py'],capture_output=True,text=True,timeout=20)
    _lr=[x.strip() for x in _ra.stdout.splitlines() if x.strip().startswith('FAIL ')]
    if _lr: out.insert(0,'NEW PARTNER APPROVALS NOT ONBOARDED (scripts/checks/approval_sweep.py; Gmail search + file in docs/money/approval-emails/):'); out[1:1]=['  - '+x for x in _lr]
except Exception as _e: out.insert(0,'APPROVAL SWEEP DID NOT RUN: '+str(_e)[:120])
try:
    # Main Dec 15 12:40am + 1:08am: hq/now images are /_blob/ assets; money missing[] is {brand,count} and fits the row.
    _rd=_sp.run(['python3','scripts/checks/hq_data_rules.py'],capture_output=True,text=True,timeout=20)
    _ld=[x.strip() for x in _rd.stdout.splitlines() if x.strip().startswith('FAIL ')]
    if _ld: out.insert(0,'HQ DATA RULES BROKEN (scripts/checks/hq_data_rules.py):'); out[1:1]=['  - '+x for x in _ld]
except Exception: pass
try:
    # Dec 14 (Tiffany Dec 13: Social + Albums blank, "I keep finding things in HQ completely empty"): no silent tab.
    _rt=_sp.run(['python3','scripts/checks/hq_tab_nonempty.py'],capture_output=True,text=True,timeout=30)
    _lt=[x.strip() for x in _rt.stdout.splitlines() if x.strip().startswith('FAIL ')]
    _st=json.load(open('docs/status/hq-tabs.json'))
    if _lt: out.insert(0,'HQ TABS CAN FAIL SILENTLY (scripts/checks/hq_tab_nonempty.py):'); out[1:1]=['  - '+x for x in _lt]
except Exception: pass
try:
    _rw=_sp.run(['python3','scripts/checks/weekly_redate_check.py'],capture_output=True,text=True,timeout=90)
    _lw=[x for x in _rw.stdout.splitlines() if x.startswith(('FAIL ','DUE TODAY '))]
    if _lw: out.insert(0,'WEEKLY TOP-10 CODE PAGE RE-DATE (config/weekly-redate.json; hand edit by Main, no script, no date in the block, one save + one request per page):'); out[1:1]=['  - '+x for x in _lw]
except Exception: pass
try:
    _r2=_sp.run(['python3','scripts/checks/sitemap_date_check.py','--top'],capture_output=True,text=True,timeout=60)
    _l2=[x for x in _r2.stdout.splitlines() if x.startswith('FAIL ')]
    if _l2: out.append('SITEMAP DATE BEHIND THE PAGE DATE (top code pages): re-save the page in the Squarespace editor or resubmit the sitemap in Search Console, log in 00p:'); out+=['  - '+x for x in _l2]
except Exception: pass
try:
    _r3=_sp.run(['python3','scripts/checks/code_page_standard_check.py'],capture_output=True,text=True,timeout=150)
    _l3=[x for x in _r3.stdout.splitlines() if x.startswith('FAIL ')]
    if _l3: out.insert(0,f'CODE PAGES NOT AT THE ONE STANDARD ({len(_l3)}): box + ONE merged code+verified sentence + FAQ verified + SEO description verified + schema date, all the same day. Fix per site/livepatch/verified-merge-dec03/README.md; new brand pages may not publish until this passes:'); out[1:1]=['  - '+x for x in _l3[:12]]+(['  - ... and %d more'%(len(_l3)-12)] if len(_l3)>12 else [])
except Exception: pass
try:
    _r4=_sp.run(['python3','scripts/checks/payout_tracker_check.py'],capture_output=True,text=True,timeout=30)
    if _r4.stdout.startswith('FAIL '): out.append('PAYOUT TRACKER IS BEHIND (read tiffanybrie@ PayPal emails + Marketplace statuses + GoAffPro payouts, update docs/payouts + the tracker today):'); out+=['  '+x for x in _r4.stdout.splitlines()]
except Exception: pass
try:
    _r5=_sp.run(['python3','scripts/checks/hub_latest_order_check.py'],capture_output=True,text=True,timeout=40)
    if 'FAIL' in _r5.stdout: out.append('HUB LATEST ALBUMS ORDER IS WRONG (fix on /mahjong-tile-matches today, newest first):'); out+=['  '+x for x in _r5.stdout.splitlines()]
except Exception: pass
try:
    od=[l.strip() for l in open('docs/OVERDUE.md') if l.startswith('- ')]
    if od: out.append(f'OVERDUE ({len(od)}), no owner, do it now if you can, delete the line when done:'); out+=['  '+l for l in od]
except Exception: pass
try:
    d=open('docs/DESK.md').read(); m=re.search(r'## Blocked, approved[^\n]*\n(.*?)\n## ',d,re.S)
    items=[l.strip() for l in (m.group(1).splitlines() if m else []) if l.strip().startswith(('-','1','2','3','4','5','6','7','8','9'))]
    if items: out.append(f'BLOCKED BUT APPROVED ({len(items)}): raise at the top of your reply ("These approved tasks are blocked: ... Can I do them now?") and do any you can:'); out+=['  '+l[:220] for l in items[:8]]
except Exception: pass
# Nov 8 6:55pm (Tiffany, HARD: "If the Google report ever doesn't run, it's the very first thing that you should prompt me for"):
# goes FIRST in the output. Report runs 12:13pm ET daily and commits docs/reports/google-revenue/<date>.md.
try:
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
    want=now.date() if now.hour>=13 else now.date()-datetime.timedelta(days=1)
    ds=sorted(f[:10] for f in os.listdir('docs/reports/google-revenue') if re.match(r'\d{4}-\d\d-\d\d\.md$',f))
    last=ds[-1] if ds else 'never'
    _paused_until=None
    try: _paused_until=json.load(open('config/google-report-paused-until.json')).get('until')
    except Exception: pass
    if _paused_until and str(want)<=_paused_until:
        pass  # Tiffany asked to skip the report through this date (Black Friday weekend); see config/google-report-paused-until.json
    elif last<str(want):
        out.insert(0,f"GOOGLE REPORT DIDN'T RUN (last full report {last}, expected {want}). SAY THIS FIRST to Tiffany, before anything else: 'The Google report didn't run (last one {last}). Want me to run it now?' and IN THE SAME REPLY call mcp__claude-code-remote__fire_trigger trig_01LZjGfVneN3vKwweVXwbzub so she only has to tap Approve (if it is disabled, update_trigger enabled:true first). Never wait for her to notice.")
except Exception: pass
# Coverage gaps (Tiffany Nov 7: "where do we have other gaps"): read docs/status/coverage.json ONLY (no network, no rebuild here).
# Written by scripts/checks/coverage_check.py (morning HQ cleanup runs it with --refresh).
try:
    cj=json.load(open('docs/status/coverage.json'))
    cage=(datetime.datetime.now()-datetime.datetime.fromisoformat(cj['at'])).total_seconds()/3600
    g=cj.get('gaps',[])+cj.get('unknown',[])
    if g or cage>30:
        out.append(f"COVERAGE GAPS ({len(cj.get('gaps',[]))} GAP, {len(cj.get('unknown',[]))} unknown; checked {cj['at'][:16]}"+(', STALE: run python3 scripts/checks/coverage_check.py --refresh' if cage>30 else '')+'). Not done until X of N = target:')
        out+=['  - '+l.split(' | missing:')[0][:170] for l in g[:8]]
        if len(g)>8: out.append(f'  ... +{len(g)-8} more: python3 scripts/checks/coverage_check.py')
except Exception: pass
# Nov 9 (Tiffany 1:39-1:43am: blurry Dec 1994 + Festive Plaid card; Virora tile insets in a white box): live card sharpness +
# tile-fill scan. Reads docs/status/card-sharpness.json ONLY (written by scripts/checks/card_sharpness_check.py in the morning
# HQ cleanup and after every album/holiday paste). Fix = re-render with the brand's full-size photo (gen2.py refuses blurry/too-small).
try:
    cs=json.load(open('docs/status/card-sharpness.json'))
    cage=(datetime.datetime.now()-datetime.datetime.fromisoformat(cs['at'])).total_seconds()/3600
    if cs.get('fails') or cage>30:
        out.append(f"BLURRY / WHITE-BOXED CARDS LIVE ({len(cs.get('fails',[]))} of {cs.get('cards')} cards; checked {cs['at'][:16]}"+(', STALE: run python3 scripts/checks/card_sharpness_check.py' if cage>30 else '')+'):')
        out+=['  - '+f"{f['page']} | {f['card']} | {f['why']}" for f in cs.get('fails',[])[:8]]
        if len(cs.get('fails',[]))>8: out.append(f"  ... +{len(cs['fails'])-8} more: docs/status/card-sharpness.json")
except Exception: pass
# Dec 9 2026 (Tiffany: HQ showed old Google + Money numbers as current Dec 8-9): HQ freshness at the top.
try:
    r=subprocess.run(['python3','scripts/checks/hq_fresh_check.py','--front'],capture_output=True,text=True,timeout=20)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Dec 31 2026 2:28am (Tiffany: the Brand Watch code graphic "has to be scheduled in. Otherwise it'll get missed"): hub graphic + list == Brand Watch's pasted copy.
try:
    r=subprocess.run(['python3','scripts/checks/brand_watch_codes_tied.py'],capture_output=True,text=True,timeout=100)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Dec 31 2026 2:34am (Tiffany: Bloomjong "got a page, got a code ... but this card didn't change"): hub brands == partner logo card.
try:
    r=subprocess.run(['python3','scripts/checks/partner_card_check.py'],capture_output=True,text=True,timeout=20)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Jan 1 2027 3:23pm (Tiffany: "you lost the heart in front inside the flame. You need to fix it so that that never happens"): every dark-ink album cover keeps the pink heart.
try:
    r=subprocess.run(['python3','scripts/checks/cover_heart_check.py'],capture_output=True,text=True,timeout=40)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Dec 31 2026 1:16pm (Tiffany: do Claude's screenshots count as Find Your Mat-ch visits? They did: Dec 30 showed 346, about 315 Claude's).
try:
    r=subprocess.run(['python3','scripts/checks/fym_capture_notrack.py'],capture_output=True,text=True,timeout=30)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Nov 8 12:57pm (Tiffany: TNT recs "get missed every single time"): every album set needs a Tiles & Tablescapes search on record.
try:
    r=subprocess.run(['python3','scripts/checks/social_queue_check.py'],capture_output=True,text=True,timeout=20)
    _lq=[l for l in r.stdout.splitlines() if l.strip()]
    if _lq: out.insert(0,f'SOCIAL PIECES WITHOUT A PRE-FLIGHT PASS ({len(_lq)}; rebuild from docs/social/REEL-ARSENAL.md parts, then scripts/checks/social_preflight.py; nothing goes to HQ Social or to her before PASS):'); out[1:1]=['  - '+x for x in _lq[:14]]
except Exception as e: out.append(f'social queue check did not run: {e}')

try:
    r=subprocess.run(['python3','scripts/checks/tnt_check.py'],capture_output=True,text=True,timeout=20)
    if r.returncode: out+=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Dec 4 (Tiffany 8:51am: Beaumont's approved profile sat unbuilt 19h): an approved profile's carousel must be built within 12h.
try:
    r=subprocess.run(['python3','scripts/checks/profile_carousel_check.py'],capture_output=True,text=True,timeout=20)
    if r.returncode: out+=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Dec 4 (Tiffany Dec 3 9:53pm: OMM page missing albums): every live album must be linked from its brand code page.
# Reads docs/status/brand-page-albums.json only (refresh: python3 scripts/checks/brand_page_albums_check.py; the daily read runs it).
try:
    _b=json.load(open('docs/status/brand-page-albums.json'))
    _age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(_b['at'])).days
    if not _b.get('ok'):
        out.append(f"ALBUMS MISSING FROM THEIR BRAND PAGE ({len(_b.get('fails',[]))}): add each tile to its brand code page (docs/status/brand-page-albums.json):")
        out+=['  - '+f for f in _b.get('fails',[])[:6]]
    elif _age>=2: out.append(f"BRAND-PAGE ALBUM CHECK NOT RUN FOR {_age} DAYS: python3 scripts/checks/brand_page_albums_check.py")
except Exception: pass
# Nov 8 (Album Playbook "How it's enforced"): album_gate for every album in progress (upcoming + colour cards with no live album).
# Reads docs/status/live-albums.json only (refresh: python3 scripts/checks/album_gate.py --refresh-live).
try:
    r=subprocess.run(['python3','scripts/checks/album_gate.py','--in-progress'],capture_output=True,text=True,timeout=20)
    if r.returncode:
        ls=[l for l in r.stdout.splitlines() if l.strip()]
        out.append(f'ALBUMS IN PROGRESS MISSING PLAYBOOK STEPS ({len(ls)}): the review page refuses to build until album_gate passes (config/album-records/<set>.json, Album Playbook steps 1-8):')
        out+=['  - '+l for l in ls[:8]]
except Exception: pass
# Nov 8 1:37pm (Tiffany, Album Playbook step 0): an album tile photo sent for her yes and not answered goes FIRST, every message,
# until she answers (no card is built before it: gen2.py refuses).
try:
    r=subprocess.run(['python3','scripts/checks/tile_photo_check.py'],capture_output=True,text=True,timeout=20)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.startswith('ASK TIFFANY NOW')]
except Exception: pass
# Nov 10 7:52am (Tiffany: Domino Blonde caught Monday, filed, never acted on): partner launches in the next 48h.
try:
    r=subprocess.run(['python3','scripts/checks/launch_48h_check.py'],capture_output=True,text=True,timeout=20)
    if r.returncode: out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Nov 30 (Tiffany 1:04pm: "you're updating a mat onto a page saying new mat... I'm not going to add it to the mat gallery. I'm not going to
# update it on Find Your Match"): every new partner product is a ledger row that stays here until it is on Brand Watch AND in FYM (+ Gallery).
# (Replaces the Nov 10 check that compared the list to the old claude.ai preview: the website page is checked by brand_watch_gate [8].)
try:
    r=subprocess.run(['python3','scripts/watch/new_product_ledger.py','--front'],capture_output=True,text=True,timeout=90)
    if r.stdout.strip(): out.insert(0,r.stdout.strip())
except Exception: pass
# Nov 30 (Tiffany 1:13pm + 1:18pm: we must receive a newsletter from every brand that sends one; "why this all isn't just documented in a
# really good list"): the ONE list is docs/PARTNER-NEWSLETTERS.md. NOT receiving rows + a stale 'Last full Gmail check' line show here.
try:
    import datetime as _dt, re as _re
    _pn=open('docs/PARTNER-NEWSLETTERS.md').read()
    _lc=_re.search(r'Last full Gmail check: (\d{4}-\d\d-\d\d)',_pn)
    _nr=[m.group(1) for m in _re.finditer(r'^\| ([^|]+?) \|[^\n]*\| NOT receiving',_pn,_re.M)]
    _age=(_dt.date.today()-_dt.date.fromisoformat(_lc.group(1))).days if _lc else 99
    if _nr or _age>7: out.append(f"NEWSLETTERS: {len(_nr)} partners NOT receiving ({', '.join(_nr[:8])}); last full Gmail check {_lc.group(1) if _lc else 'never'}{' (OVER 7 DAYS)' if _age>7 else ''}. Fix per docs/PARTNER-NEWSLETTERS.md.")
except Exception: pass
# Nov 30 (Tiffany 1:17pm: "Is Sweet Jojo even a partner?... I've been asking this for weeks... why am I the one having to bring it up?"):
# a pipeline brand that is not approved must carry a follow_up date; a missing or past date shows here until someone acts.
try:
    import datetime as _dt2
    for _b in json.load(open('config/partners-pipeline.json'))['brands']:
        if not _b.get('approved') and (not _b.get('follow_up') or _b['follow_up'] <= _dt2.date.today().isoformat()):
            out.insert(0, f"PARTNER NOT APPROVED, FOLLOW-UP DUE: {_b['brand']} ({(_b.get('stage') or '')[:140]}). Send the follow-up (Gmail web as Mahj Matchmaker) and set the next follow_up date in config/partners-pipeline.json.")
except Exception: pass
# Nov 10 10:33pm (Tiffany: new affiliates get forgotten and left out of everything): new partners with open onboarding steps.
try:
    r=subprocess.run(['python3','scripts/checks/partner_checklist.py','--front'],capture_output=True,text=True,timeout=30)
    out[0:0]=[l for l in r.stdout.splitlines() if l.startswith('NEW PARTNER')]
except Exception: pass
# Nov 23 11:12pm (Tiffany: the Gmail forward + captcha newsletters sat 'blocked' since Nov 16-19 and she was never asked again):
# any OVERDUE line or newsletter row that is waiting on HER and older than 1 day is printed as an ASK, every message, until done.
try:
    import re as _re, datetime as _dt
    _asks=[]
    for _l in open('docs/OVERDUE.md'):
        if not _re.search(r'RETIRED|DONE', _l) and _re.search(r'needs Tiffany|blocked on (her|Tiffany|Google|the phone)|her (tap|phone|step)|Verify it.s you|hCaptcha', _l, _re.I):
            _m=_re.search(r'(Nov|Oct|Dec)\s*(\d{1,2})|20\d\d-(\d\d)-(\d\d)', _l)
            _asks.append(_l.strip()[:170])
    _nl=[_l.split('|')[1].strip() for _l in open('docs/PARTNER-NEWSLETTERS.md') if _l.startswith('|') and _re.search(r'needs Tiffany|STALE', _l)]
    if _asks or _nl:
        out.append(f"ASK TIFFANY NOW (waiting on her, she has NOT been asked again): put ONE line on hq/now vip + say it in this reply.")
        out += ['  - '+a for a in _asks[:6]]
        if _nl: out.append(f"  - newsletters only she can tap (captcha): {', '.join(_nl)}: send her the tap list with links, or do them in her Chrome when she is there to tap")
except Exception: pass
# Nov 23 11:24pm (Tiffany: 'why do I keep having to give this correction?' = the white phone): unverified phone builders
try:
    r=subprocess.run(['python3','scripts/checks/phone_white_check.py','--front'],capture_output=True,text=True,timeout=20)
    if r.stdout.strip(): out.append(r.stdout.strip())
except Exception: pass
# Nov 23 11:10pm (Tiffany: Brand Watch errors, Duet's work unchecked): the Brand Watch gate (no store read here; publish runs --stores)
try:
    r=subprocess.run(['python3','scripts/checks/brand_watch_gate.py','--front'],capture_output=True,text=True,timeout=20)
    if r.stdout.strip(): out+=r.stdout.strip().splitlines()
except Exception: pass
# Nov 24 8:05pm (Tiffany: Sadie Jane countdown story only a Planoly reminder, never reached her): hand-post wake gate
try:
    r=subprocess.run(['python3','scripts/checks/handpost_wake_check.py','--front'],capture_output=True,text=True,timeout=20)
    if r.stdout.strip(): out+=r.stdout.strip().splitlines()
except Exception: pass
# Nov 23 2:38pm (Tiffany: Spools + Brewtifully approved Nov 18-19, no page Nov 23: "dropping money on the floor... we need a safety check").
try:
    r=subprocess.run(['python3','scripts/checks/new_brand_floor.py'],capture_output=True,text=True,timeout=60)
    _nb=[l for l in r.stdout.splitlines() if l.startswith('NEW BRAND NOT FINISHED')]
except Exception: pass
# Dec 2 (Tiffany 11:02am: new partners live with codes but not in Find Your Mat-ch): top of the front door, every message.
try:
    r=subprocess.run(['python3','scripts/checks/new_partner_fym_floor.py'],capture_output=True,text=True,timeout=200)
    _nb=(_nb if '_nb' in dir() else [])+r.stdout.splitlines()
except Exception: pass
# Nov 11 2:19pm (Tiffany: Fait à Main + Maison Mahj half set up; "no gap between what we say and what happens"):
# every partner, in ANY of our partner lists, checked against the codes page AND the app (tile sets + mats).
try:
    r=subprocess.run(['python3','scripts/checks/partner_coverage.py','--front'],capture_output=True,text=True,timeout=40)
    out[0:0]=[l for l in r.stdout.splitlines() if l.startswith('PARTNER HALF SET UP')]
except Exception: pass
# Nov 11 5:28pm (Tiffany: one FB group a day, approve the week in one place, "I want to be asked about Facebook groups every day").
try:
    r=subprocess.run(['python3','scripts/checks/fb_groups_check.py'],capture_output=True,text=True,timeout=10)
    out[0:0]=[l for l in r.stdout.splitlines() if l.strip()]
except Exception: pass
# Nov 11 5:53pm (Tiffany: FYM is all or nothing; nothing half-ready in Table view / price / colour).
try:
    _rd=json.load(open('config/fym-readiness.json'))
    if _rd.get('total_gaps'): out.append(f"FYM ALL-OR-NOTHING (OVERDUE): {_rd['total_gaps']} visible items not ready in every view/filter (" + ', '.join(f"{b}: {sum(c.values())}" for b,c in sorted(_rd['brands'].items(),key=lambda x:-sum(x[1].values()))[:6]) + "). Details config/fym-readiness.json; fix in the next FYM release.")
except Exception: pass
# Nov 18 2:58am (Tiffany: "you can't just make a page for a partner brand and not send it to me"; keep prompting until she approves).
try:
    _bp=json.load(open('config/brand-page-reviews.json'))['pages']
    _pend=[f"{b} {v['url']}" for b,v in _bp.items() if v.get('status')!='approved']
    if _pend: out.append(f"BRAND PAGES WAITING ON TIFFANY'S REVIEW ({len(_pend)}): ask her in THIS reply for her personal note + to check the 'my favorite' picks, with the links: " + '; '.join(_pend) + ". Only her yes sets approved in config/brand-page-reviews.json.")
except Exception: pass
# Nov 9 / Nov 22 (YES-vs-LIVE: her yeses must not be dropped): reads the last run of scripts/checks/yes_live_check.py
# (docs/status/yes-live-check.json; rerun the script after any album page edit), and the code-paused revert list.
try:
    _yl=json.load(open('docs/status/yes-live-check.json'))
    if not _yl.get('pass'): out.append(f"YES NOT LIVE (OVERDUE): {_yl.get('summary')} (last run {_yl.get('at')}; list: docs/audits/yes-live-check-2026-11-22.md; rerun scripts/checks/yes_live_check.py after fixing)")
except Exception: pass
try:
    import datetime as _dt
    _today=_dt.date.today().isoformat()
    _due=[r['brand'] for r in json.load(open('config/code-paused-reverts.json'))['rows'] if str(r.get('revert_on',''))[:10]<=_today and str(r.get('revert_on',''))[:4]=='2026']
    if _due: out[0:0]=[f"CODE PAUSED -> LINKS: PUT THE CODE BACK TODAY for {', '.join(_due)} (config/code-paused-reverts.json has the exact text; Tiffany Nov 21: links must never stay without their code)"]
except Exception: pass
if out:
    out=_pr+out
    # Dec 1 2026 12:49am (Tiffany, Lemondrop sat 6 days: "how are you going to make sure it doesn't happen again?"):
# the NEW BRAND alarm sat at line 40 of a 358-line front door because every later check prepended above it. It is now
# inserted LAST, so it is always line 1, with the order that goes with it.
try:
    if _nb: out[0:0]=['!!! DO THIS BEFORE ANYTHING ELSE IN THIS TURN (money on the floor): finish every new partner NOW, yourself (Main): code page + codes-page row in her Chrome, AND its tile sets + mats into Find Your Mat-ch the same day. Never a hand-off line.']+_nb
except NameError: pass
print('=== FRONT DOOR (automatic, every message) ===\n'+'\n'.join(out)+'\nRule: if you tell Tiffany you will fix something, fix it BEFORE you reply, or add it to docs/OVERDUE.md in the same turn and tell her who/when.')
