# FYM fast-load, step 1 (Dec 7 2026) - build notes for the next person who ships a release

Plan: docs/fym/LOAD-TIME-PLAN-dec07.md. Build: Version 1.25.16 = live 1.25.15, loader change only (data identical, proven by selftest).
Status: READY FOR MAIN'S REVIEW. Not pasted, not on live.json, artifact not published.

## What it does
- The page no longer holds photos. The 46 blocking script tags (b*.js, thumbs*.js), the inline IMG blocks and the old end-of-page loader are gone.
  All 4,398 photos (59.8 MB) + 214 photos typed into the page (logos etc.) live in 235 JSON chunks `c/NNN.json` (~300 KB each, {key: data URI}).
- `builder/fym_fastload_rt.js` is inlined as the first script. `window.IMG` is a lookup: a photo not here yet answers with a small placeholder
  (SVG data URI that carries the key + exact size), its chunk is fetched, and the real photo is swapped in. `new Image().src = placeholder`
  waits for the real photo, so the match card / share canvas / Table view never draw a placeholder.
- Chunk order = what the start screen, tiles door and mat door ask for first (measured with the runtime's own log: `--prio`), then deck order, then the rest.
- `D.sets[i].rank` / `.cr` (1.6 MB gzipped) are in `c/rk.json`, fetched right after first paint. If someone picks a set before it lands, a synchronous XHR fetches it (never wrong, one short wait).
- Chunk requests go through a queue (6 at once): photos the card/share canvas is waiting for first, then photos on or near the visible screen (re-checked on every scan and on scroll, so a screen the shopper left is dropped), then idle prefetch. Swapping runs on a non-resetting timer so a constantly mutating element can't starve it (QA round 1 defect D1/D2).
- Idle prefetch of the remaining chunks; skipped on Save-Data / 2g / 3g and hidden tabs.
- Chunk bases: pinned jsDelivr first, raw.githubusercontent.com second (each file retried once).

## Numbers (headless Chrome, CDP 10 Mbps / 40 ms, cache off)
See docs/reports/fym/FYM-fastload-QA-dec07.md for the independent QA. My own runs: live 1.25.15 usable in 31.6 s (390) / 33.5 s (1440) after 36.2 MB;
new usable in about 1.8-2.4 s after about 1.0 MB, 1.7 MB in the first 3 s (QA, Resource Timing: live 33-34 s, ~36 MB).

## Release SHAs (branch fym-site-preview, site-app/fym-v125-16/)
Chunks: 6607872d17b5144a0ca099ee1beb153a9afdbfde. Index (runtime fixes rounds 1-2, chunks unchanged): d44c13e6e6482c9c2b0b48a625f1a637469316d7.
Index URL: https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@d44c13e6e6482c9c2b0b48a625f1a637469316d7/site-app/fym-v125-16/index.html

## Rebuild (every FYM release from now on)
The release pipelines still produce the old-form index. Run, on that index:
```
python3 builder/fym_fastload.py build --src <old-form index.html> --site-app <dir with fym-v72 + thumbs dirs> --out <dir> --bases <pinned chunk base>[,<fallback base>] --prio <keys json> --first 32
python3 builder/fym_fastload.py selftest <dir> --src <old-form index.html> --site-app <dir>      # 0 photos lost, D identical, 0 unresolved placeholders
```
Two commits: chunks (`<dir>/c/*`) first, then the index built with `--bases` pinned to that commit (jsDelivr 403 "package size" on first fetch: retry until 200).
Artifact copy: same build with `--bases c/` (chunks sit next to index.html, 237 files, under the 511 limit).
`--prio` = list of keys the first screens ask for (from `FYMLAZY.log` after loading start screen, both doors, at 390 and 1440).

## Gate
`builder/fym_gate.py` rehydrates a fast build into a temp old-form dir first (`fym_fastload.py rehydrate`), so every older check still runs, and adds [175]:
FAIL if the page has more than 3 blocking `<script src>`, the first-screen download (gzipped index + first chunks) is over 2 MB, a chunk / rk.json is missing,
a placeholder has no stored photo, a chunk base is not pinned, rankings are back inside the page, or the runtime does not start in node. [119] counts chunk keys.
[175] needs `--site <website index>` for the website copy. Cloud-clone note: the full gate has ~636 baseline failures here (missing assets, work/albums.json stubbed); compare by check id with a run on the live index.

## Not done here (Main's ship step)
Mat Gallery /mahjong-mats: rows come from D, which is identical to live, so no row changes; the `data-fym` stamp rebuild needs the full asset checkout (assets/launches ~2.4 GB, not in the cloud sparse clone).
Page-block pin / live.json: untouched. Ship = set live.json index to the 1.25.16 index URL (pinned), paste nothing else.
