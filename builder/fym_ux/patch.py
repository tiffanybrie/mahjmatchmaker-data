#!/usr/bin/env python3
"""FYM UX fixes (Main Dec 19 10:45pm, docs/fym/AUDIT-AND-LAUNCH-PITCH-2026-12-19.md Part 1). ux1(h): items 1 (racks named in Table view,
brand + name, with Change) and 3 (one name per action). Idempotent text patches + a UX1 block (ux1.js / ux1.css)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from fym_collection.patch import once, block

# item 3: one name per thing (card button, racks verbs, the views hint, "It's a mat-ch!").
# NOT changed: the card format "Close up" (gate [38], Tiffany Oct 22 note 6 named the card formats).
TEXT = [
    ("<h1 style=\"font-size:clamp(26px,7.4vw,34px)\">It’s a match!</h1>", "<h1 style=\"font-size:clamp(26px,7.4vw,34px)\">It’s a mat-ch!</h1>"),
    ("data-make ${P.length?'':'disabled'}>Make it official \\u2665</button>", "data-make ${P.length?'':'disabled'}>Make my match card \\u2665</button>"),
    ("'1 of 2 picked. Tap another suitor to see both, or Make it official.'", "'1 of 2 picked. Tap another suitor to see both, or make your match card.'"),
    ("{k:'make',t:'Make it official',p:'Tap Make it official to build your match card.'", "{k:'make',t:'Make my match card',p:'Tap Make my match card to build your match card.'"),
    ("${P.length?'Make it official ♥':'Pick your racks to finish'}", "${P.length?'Make my match card ♥':'Pick your racks to finish'}"),
    ("{k:'tv2',t:'Shop + make my match card',p:'Love what’s on the table? Tap Shop + make my match card for the shop links and your card",
     "{k:'tv2',t:'Make my match card',p:'Love what’s on the table? Tap Make my match card for the shop links and your card"),
    ('data-r2make="1">Shop + make my match card \\u2665</button>', 'data-r2make="1">Make my match card \\u2665</button>'),
    ('class="go pkgo" data-mock="${esc(S.peek)}">Add racks ›</button><button type="button" class="pill" data-unpeek>',
     'class="go pkgo" data-mock="${esc(S.peek)}">Choose your racks ›</button><button type="button" class="pill" data-unpeek>'),
    ('`<button type="button" class="go" data-mock="${esc(S.peek)}">Add racks ›</button>`', '`<button type="button" class="go" data-mock="${esc(S.peek)}">Choose your racks ›</button>`'),
    ('<div><b>1</b>Swipe on mats</div><div><b>2</b>Pick your favorite</div><div><b>3</b>Add racks</div>', '<div><b>1</b>Swipe on mats</div><div><b>2</b>Pick your favorite</div><div><b>3</b>Choose your racks</div>'),
    ('<div><b>1</b>Swipe on tiles</div><div><b>2</b>Pick your favorite</div><div><b>3</b>Add racks</div>', '<div><b>1</b>Swipe on tiles</div><div><b>2</b>Pick your favorite</div><div><b>3</b>Choose your racks</div>'),
    ('Tap <b>Add racks</b> in your suitors above.', 'Tap <b>Choose your racks</b> in your suitors above.'),
    ('data-tadd="${pk.i}">Change racks</button>', 'data-tadd="${pk.i}">Change your racks</button>'),
    ('class="go pkgo" data-tadd="${pk.i}">Add racks ›</button>', 'class="go pkgo" data-tadd="${pk.i}">Choose your racks ›</button>'),
    ("{k:'tadd',t:'Add racks',p:'Tap Add racks to move on to the racks.'", "{k:'tadd',t:'Choose your racks',p:'Tap Choose your racks to move on to the racks.'"),
    ('data-mock="${esc(S.peek)}">Change racks</button>', 'data-mock="${esc(S.peek)}">Change your racks</button>'),
    ("k==='racks'?'Change the racks':'Change the tiles'", "k==='racks'?'Change your racks':'Change your tiles'"),
    ("'<p class=\"uxmh\">Tap to flip between Up close, Table and Aerial</p>'", "'<p class=\"uxmh\">Tap to flip between Table, Up close and Aerial</p>'"),
    # item 1 on the Racks step: brand + name ("Your racks: Pink" -> "Your racks: Oh My Mahjong Pink Quartz")
    ("'Your racks: <b>'+P.map(r=>esc(rackName(r))).join(' + ')+'</b>'", "'Your racks: <b>'+P.map(r=>esc(window.RACKFULL?RACKFULL(r):rackName(r))).join(' + ')+'</b>'"),
    ("'Suggested racks shown: <b>'+sh.map(r=>esc(rackName(r))).join(' + ')+'</b>", "'Suggested racks shown: <b>'+sh.map(r=>esc(window.RACKFULL?RACKFULL(r):rackName(r))).join(' + ')+'</b>"),
]


# RACK LOCK (Tiffany Dec 20 11:07am + 11:15am via Main, FOR-REBUILD): a Change pick locks the rack for the rest of the swipe on that
# tile set until Unlock; too short stays and says so; Use my racks (ux1.js) locks any rack in My collection.
LOCK = [
    ("function pickRack(s,mat){if(S.rstage&&mat===S.fav){",
     "function pickRack(s,mat){if(S.rstage&&mat===S.fav){const p=(S.rpick||[]).find(k=>rackTV(k,s));if(p)return p}/*RLOCK (QA HOLD 1.25.37: the Racks-step pick on the chosen mat wins over the lock)*/if(S.rlock&&s&&S.rlock.t===s.slug&&R[S.rlock.k]&&rackTV(S.rlock.k,s))return S.rlock.k;if(S.rstage&&mat===S.fav){"),
    ("TV.rack=k;TV.rackKey=(s?s.slug:'')+'|'+(S.fav||window.R2SHOWNMAT&&window.R2SHOWNMAT()||S.dmat||'');",
     "TV.rack=k;S.rlock=s?{t:s.slug,k:k}:null;/*RLOCK*/TV.rackKey=(s?s.slug:'')+'|'+(S.fav||window.R2SHOWNMAT&&window.R2SHOWNMAT()||S.dmat||'');"),
    ("window.R2AUTORACK=(slug,mat)=>{",
     "window.R2LOCKINFO=()=>{const s=curSet(),L=S.rlock;if(!L||!s||L.t!==s.slug||!R[L.k])return null;return {k:L.k,short:!fits(L.k,s)}};window.R2UNLOCK=()=>{S.rlock=null;TV.rack=null;TV.rackKey='';pass(true);try{syncAdj()}catch(e){}};window.R2LOCK=k=>{if(!swapRack(k))return false;save();pass(true);try{syncAdj()}catch(e){}return true};window.R2AUTORACK=(slug,mat)=>{"),
]


def ux1(h):
    for a, b in TEXT: h = once(h, a, b)
    for a, b in LOCK: h = once(h, a, b)
    r = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()
    return block(h, 'UX1', r('ux1.css'), r('ux1.js'))


if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read(); open(sys.argv[2], 'w', encoding='utf-8').write(ux1(h))
