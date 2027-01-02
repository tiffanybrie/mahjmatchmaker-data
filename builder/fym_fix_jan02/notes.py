"""Plain words for shoppers (Jan 2 2027, customer walk): grayed mats and racks showed our own work notes ('checked 6 listing photos: room renders and a gaming graphic').
The reasons stay in the data for us; the page shows one short line. The corner-view line sits under the photo, where the X and heart buttons no longer cover it. Idempotent."""
MARK = '/*plain notes jan02*/'
SUBS = [
 ("const matWhy=k=>TVD.why[k]||(TVD.cls[k]?'no flat, top-down photo of this mat yet.':'not checked for Table view yet (new to the app this week).');",
  "const matWhy=k=>{" + MARK + "const w=TVD.why[k]||'';return /own (colored )?racks/i.test(w)&&w.length<70?'its photo already has racks on it.':'we don\u2019t have a straight-down photo of this mat yet.'};"),
 ("(TVD.rkw[k]||'Only a group or angled photo of these racks.')", "(/double/i.test(TVD.rkw[k]||'')?'these double racks are too deep for this view.':/clear/i.test(TVD.rkw[k]||'')?'we don\u2019t have a clean photo of these clear racks yet.':'we don\u2019t have a straight-on photo of these racks yet.')"),
 ("note(card,'Corner view: we only have a close-up photo of this mat.')", "void 0/* a corner view shows itself: no label over the tile circle */"),
 ("note(card,'Walls off: back color not confirmed yet.')", "note(card,'Tile walls are off: we don\u2019t have the tile backs yet.')"),
]
HDA = '.then(x=>{x.r=Object.assign(x.r||{},'; HDB = ".then(x=>{if(x.t)delete x.t['sundaymahjong.com/sunday-blues-tile-set'];/* the old store photo carried a watermark */x.r=Object.assign(x.r||{},"
CSS = '<style id="tvna-jan02">.scard .tvna{top:10px;bottom:auto;left:10px;right:auto;width:max-content;max-width:calc(100% - 120px);font-size:11.5px}.scard:not(.tvoff) .tvna{padding:3px 9px;font-size:11px;top:8px}</style>'
def apply(h):
    if MARK in h: return h
    for a, b in SUBS:
        assert h.count(a) == 1, ('note text moved', a[:60], h.count(a)); h = h.replace(a, b)
    assert h.count(HDA) == 1, 'hd index moved'; h = h.replace(HDA, HDB)
    i = h.rfind('</body>'); return h[:i] + CSS + h[i:] if i > 0 else h + CSS
