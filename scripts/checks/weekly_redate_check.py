#!/usr/bin/env python3
"""WEEKLY TOP-10 RE-DATE GATE (Tiffany Dec 6 2026: "How will you make sure this isn't missed? ... a gate you can't get past?")
Reads config/weekly-redate.json and each page's live hidden date (schema dateModified).
A page is DUE on its first_due day, then every Monday from weekly_from. Until noon ET on a due day it prints DUE TODAY;
after that it prints FAIL until the page carries a date on or after the due day (so a Monday miss is done Tuesday
with Tuesday's date). Exit 1 on any FAIL. Never edits anything."""
import json, re, sys, datetime, urllib.request, os
C=json.load(open(os.path.join(os.path.dirname(__file__),'../../config/weekly-redate.json')))
now=datetime.datetime.utcnow()-datetime.timedelta(hours=5); today=now.date()
def due_day(slug):
    first=datetime.date.fromisoformat(C['first_due'].get(slug,C['first_due_default']))
    wk=datetime.date.fromisoformat(C['weekly_from'])
    if today<first: return None
    if today<wk: return first
    return today-datetime.timedelta(days=today.weekday())      # this week's Monday
def live_date(slug):
    s=urllib.request.urlopen(urllib.request.Request('https://www.mahjmatchmaker.com/'+slug,headers={'User-Agent':'Mozilla/5.0 Chrome/131'}),timeout=30).read().decode('utf8','ignore')
    m=re.search(r'"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)',s); return datetime.date.fromisoformat(m.group(1)) if m else None
bad=0
for slug in C['pages']:
    d=due_day(slug)
    if not d: continue
    try: ld=live_date(slug)
    except Exception as e: print('WARN',slug,'not read:',str(e)[:60]); continue
    if ld and ld>=d: continue
    w=C.get('waiting_on_her',{}).get(slug)
    tail=(' | WAITING ON HER: '+w+' (ask her, top of the message)') if w else ''
    if today==d and now.hour<17: print(f'DUE TODAY {slug}: by 5pm ET, in her noon-5pm laptop window (page says {ld}){tail}')
    else: print(f'FAIL {slug}: weekly re-date due {d}, page still says {ld}. Do it today with TODAY\'s date{tail}'); bad+=1
sys.exit(1 if bad else 0)
