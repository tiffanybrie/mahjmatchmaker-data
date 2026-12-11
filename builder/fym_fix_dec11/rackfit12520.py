"""FYM 1.25.20 (Dec 11 2026): ALLOW any rack with any tiles; a fit NOTE instead of a refusal.
Tiffany Dec 11 12:49am: "We shouldn't block anybody from doing anything." Live 1.25.19 refused every rack the fit rule called
"Too short for these tiles" (rack len <= 18.5 in AND tile width > .95 in, e.g. every Oh My Mahjong 18.5-inch rack with the 1-inch-wide
Year of the Goat tiles): Table view greyed them, the swap sheet hid them unless you searched, the racks step left them out of the deck.
Now:
  * nothing is hidden or refused for fit: the racks deck, the Table-view swap sheet, swapRack, R2SETRACK, the racks-step picks and a
    hearted / swapped rack all accept a short rack (rackTV = has a Table-view photo; rackShow = not hidden / retired / brand rule);
  * the AUTO-pick still prefers racks that fit (pickRack her/all lists keep rackOK = rackTV && fits; the deck sorts a short rack after the
    fitting ones unless it is her pick; uni() and herRacks() keep the fit test); a brand lock with no fitting rack in that brand now
    picks that brand's best rack (with the note) instead of jumping to another brand;
  * the note: "Note: these are <len>-inch racks. Your tiles may be too large for these racks; check the manufacturer's description."
    (len = R[k].len, the real length from config/rack-lengths.json / the brand page), shown as text OUTSIDE the photos: under the big view
    in the racks step (all three views), in the card screen's shop list under that rack, in the swap sheet hint + a small 'Check fit' tag
    on the rack thumbnail, and a toast when a short rack is swapped in. Never on the mat / tiles photo.
Usage: python3 rackfit12520.py <build_dir>   (index.html = copy of live 1.25.19, site-app/fym-v125-19/index.html @b486239f)
The rankings sidecar (CFG.rkb) stays pinned at fym-v125-19 c/ (unchanged data)."""
import sys, os
B = os.path.abspath(sys.argv[1]); P = B + '/index.html'
h = open(P).read()
assert h.count('Find Your Mat-ch 1.25.19') == 1, 'not a 1.25.19 page'
N = [0]


def sub(a, b, n=1):
    assert h.count(a) == n, (h.count(a), a[:120])
    globals()['h'] = h.replace(a, b); N[0] += 1


NOTE_FN = ("window.RFNOTE=k=>{const L=R[k]&&R[k].len;if(!L)return '';"
           "return 'Note: these are '+L+'-inch racks. Your tiles may be too large for these racks; check the manufacturer\\u2019s description.'};"
           "/*v12520 fit note (Tiffany Dec 11 12:49am: never block, tell)*/")

# ---- main app (racks step / deck) ----
sub("const RFIT=r=>!(R[r].len&&R[r].len<=18.5)||((T[set().tile]||{}).tw||9)<=0.95;/*v112E tile-size rack fit*/const rackOK=r=>R[r]&&!R[r].hid&&!R[r].rt&&RFIT(r)&&(!/Oh My Mahjong/.test(R[r].bn||'')||/Oh My Mahjong/.test(set().maker||''));",
    "const RFIT=r=>!(R[r].len&&R[r].len<=18.5)||((T[set().tile]||{}).tw||9)<=0.95;/*v112E tile-size rack fit*/const rackShow=r=>R[r]&&!R[r].hid&&!R[r].rt&&(!/Oh My Mahjong/.test(R[r].bn||'')||/Oh My Mahjong/.test(set().maker||''));const rackOK=r=>rackShow(r)&&RFIT(r);/*v12520: rackOK = preferred (fits); rackShow = allowed*/"
    + NOTE_FN + "const RNOTE=r=>{try{return R[r]&&!RFIT(r)?RFNOTE(r):''}catch(e){return ''}};")
# deck: every allowed rack is in the pool; a short rack sorts after the fitting ones unless it is her pick
sub("const pen=r=>(R[r].pa?0:1e5)+(R[r].lo?1e4:0);",
    "const pen=r=>(R[r].pa?0:1e5)+(R[r].lo?1e4:0)+(RFIT(r)||hr.includes(r)?0:5e4)/*v12520 short racks last, never hidden*/;")
sub("if(!S.f.r.her)return ownLift([...new Set([...hr,...U,...Object.keys(R).filter(rackOK)])]",
    "if(!S.f.r.her)return ownLift([...new Set([...hr,...U,...Object.keys(R).filter(rackShow)])]")
sub("const rest=Object.keys(R).filter(r=>!hr.includes(r)&&!U.includes(r)&&rackOK(r)).map(",
    "const rest=Object.keys(R).filter(r=>!hr.includes(r)&&!U.includes(r)&&rackShow(r)).map(")
# the tile brand's own-rack lift (ownLift) lifts only racks that fit (a short own rack stays in the deck, after the fits)
sub("const ow=L.filter(r=>!mine(r)&&B.includes(R[r].bn)&&",
    "const ow=L.filter(r=>!mine(r)&&RFIT(r)&&B.includes(R[r].bn)&&")
# racks step line under the big view: the note for every shown rack that may be short (text, not on the photo)
a = "' Try Up close or Aerial to see it.</em>':''}</p>`:'';"
sub(a, "' Try Up close or Aerial to see it.</em>':''}${(()=>{const n=[...new Set(sh.map(RNOTE).filter(Boolean))];return n.length?'<br><em class=\"rfitn\">'+n.map(esc).join(' ')+'</em>':''})()}</p>`:'';")
# rack thumbnails in the chooser: a small 'Check fit' tag (only when not already 'Not in Table view')
sub("${tbl?'<span class=\"rgt\">Not in Table view</span>':''}",
    "${tbl?'<span class=\"rgt\">Not in Table view</span>':(RNOTE(id)?'<span class=\"rgt\">'+esc(R[id].len)+' in \\u00b7 check fit</span>':'')}")
# card screen shop list: the note under that rack
sub("${M[id]&&o.dfq&&DFQ?",
    "${R[id]&&!M[id]&&!T[id]&&RNOTE(id)?`<em class=\"alt rfitn\">${esc(RNOTE(id))}</em>`:''}${M[id]&&o.dfq&&DFQ?")

# ---- Table view block ----
sub("const rackOK=(k,s)=>!!(R[k]&&!R[k].hid&&TVD.rk[k]&&fits(k,s));\nconst rackWhy=(k,s)=>!TVD.rk[k]?(TVD.rkw[k]||'Only a group or angled photo of these racks.'):(!fits(k,s)?'Too short for these tiles.':'');",
    "const rackTV=(k,s)=>!!(R[k]&&!R[k].hid&&TVD.rk[k]);/*v12520: can be drawn = allowed; fit never refuses*/\nconst rackOK=(k,s)=>rackTV(k,s)&&fits(k,s);/*preferred by the auto-pick*/\nconst rackWhy=(k,s)=>!TVD.rk[k]?(TVD.rkw[k]||'Only a group or angled photo of these racks.'):'';\nconst fitNote=(k,s)=>fits(k,s)?'':(window.RFNOTE?RFNOTE(k):'');")
# pickRack: what the user picked (racks step, swap, hearted) always stands; auto lists prefer a fit
sub("function pickRack(s,mat){if(S.rstage&&mat===S.fav){const p=(S.rpick||[]).find(k=>rackOK(k,s));if(p)return p}const key=s.slug+'|'+mat;if(TV.rack&&TV.rackKey===key&&rackOK(TV.rack,s))return TV.rack;const SV=S.srk&&S.srk[key];if(SV&&rackOK(SV,s))return SV;",
    "function pickRack(s,mat){if(S.rstage&&mat===S.fav){const p=(S.rpick||[]).find(k=>rackTV(k,s));if(p)return p}const key=s.slug+'|'+mat;if(TV.rack&&TV.rackKey===key&&rackTV(TV.rack,s))return TV.rack;const SV=S.srk&&S.srk[key];if(SV&&rackTV(SV,s))return SV;")
sub("let hh=0;for(const ch of s.slug+'|'+mat)hh=(hh*31+ch.charCodeAt(0))>>>0;return slots[hh%slots.length]}\n",
    "let hh=0;for(const ch of s.slug+'|'+mat)hh=(hh*31+ch.charCodeAt(0))>>>0;return slots[hh%slots.length]}\n  if(B){const a2=Object.keys(R).filter(k=>rackTV(k,s)&&inB(k)).map(k=>[rkScore(k,s,mat)+(OOS('r',k)?40:0),k]).sort((x,y)=>x[0]-y[0]);if(a2.length)return a2[0][1]}/*v12520 brand lock: its own racks even if short (note shown)*/\n")
sub("return cand.find(k=>rackOK(k,s)&&!OOS('r',k))||cand.find(k=>rackOK(k,s))}",
    "return cand.find(k=>rackOK(k,s)&&!OOS('r',k))||cand.find(k=>rackOK(k,s))||cand.find(k=>rackTV(k,s))}")
sub("window.TVROK=(k,slug)=>{const s=D.sets.find(x=>x.slug===slug);return !!(s&&rackOK(k,s))};",
    "window.TVROK=(k,slug)=>{const s=D.sets.find(x=>x.slug===slug);return !!(s&&rackTV(k,s))};window.TVFITS=(k,slug)=>{const s=D.sets.find(x=>x.slug===slug);return !!(s&&fits(k,s))};")
sub("if(x.fixed&&!rackOK(x.rack,x.s)){note(card,'Not available in Table view: '+rackWhy(x.rack,x.s),true);return}\n  if(!x.rack){note(card,'No rack with a clean photo fits these tiles yet.',true);return}",
    "if(x.fixed&&!rackTV(x.rack,x.s)){note(card,'Not available in Table view: '+rackWhy(x.rack,x.s),true);return}\n  if(!x.rack){note(card,'No rack with a clean photo for Table view yet.',true);return}")
sub("window.R2SETRACK=k=>{if(k&&!rackOK(k,curSet()))return;", "window.R2SETRACK=k=>{if(k&&!rackTV(k,curSet()))return;")
# swap sheet rows: grey only when Table view cannot draw it; short = a 'Check fit' tag, never hidden, sorted after the fits
sub("const ok=rackOK(k,s);return {k,n:o.n,bn:o.bn,th:TRS(k),pa:o.pa,so:OOS('r',k),pk:her.has(k),off:!ok,why:rackWhy(k,s),tag:ok?'':rackWhy(k,s).replace(/\\.$/,''),short:!fits(k,s),",
    "const ok=rackTV(k,s),sh_=!fits(k,s);return {k,n:o.n,bn:o.bn,th:TRS(k),pa:o.pa,so:OOS('r',k),pk:her.has(k),off:!ok,why:rackWhy(k,s),tag:ok?(sh_&&R[k].len?R[k].len+' in \\u00b7 check fit':''):rackWhy(k,s).replace(/\\.$/,''),short:sh_,")
sub("if(SW.tab==='racks'&&!q&&!SW.brand){info.cut=rows.filter(r=>r.short).length;rows=rows.filter(r=>!r.short)}",
    "if(SW.tab==='racks'){info.cut=rows.filter(r=>r.short).length}/*v12520: short racks stay (note), sorted after the fits*/")
sub("rows.sort((a,b)=>(a.off?1:0)-(b.off?1:0));return [rows,info,q]}",
    "rows.sort((a,b)=>((a.off?1:0)-(b.off?1:0))||((a.short?1:0)-(b.short?1:0)));return [rows,info,q]}")
sub("if(SW.tab==='racks')h=`Only racks that fit ${s?esc(s.name):'these'} tiles can go on the table${info.cut?` (${info.cut} shorter racks show when you search)`:''}. ♥ = Tiffany’s rack picks for this mat.`;",
    "if(SW.tab==='racks')h=`♥ = Tiffany’s rack picks for this mat.${info.cut?` Racks marked “check fit” are shorter racks: ${s?esc(s.name):'these'} tiles may be too large for them, so check the manufacturer’s description.`:''}`;")
sub("function swapRack(k){const s=curSet();if(!rackOK(k,s)){toast(R[k].n+': '+rackWhy(k,s));return false}",
    "function swapRack(k){const s=curSet();if(!rackTV(k,s)){toast(R[k].n+': '+rackWhy(k,s));return false}if(s&&!fits(k,s))try{toast(fitNote(k,s))}catch(e){}")
# note style: small, quiet, wraps on a phone
sub(".rkln{margin:8px 2px 4px;text-align:center;font:600 13.5px/1.35 var(--body);color:#2a2036}",
    ".rkln{margin:8px 2px 4px;text-align:center;font:600 13.5px/1.35 var(--body);color:#2a2036}.rkln em.rfitn,.si em.rfitn{display:block;margin-top:4px;font:italic 500 12px/1.35 var(--body);color:#76687f;overflow-wrap:anywhere}")
sub('Find Your Mat-ch 1.25.19', 'Find Your Mat-ch 1.25.20')
open(P, 'w').write(h)
print('ok', N[0], 'edits')
