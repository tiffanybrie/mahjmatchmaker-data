# Album -> Find Your Mat-ch button (Dec 9 2026)
footer-injection.html goes in Squarespace Settings > Developer Tools > Code Injection > FOOTER (appended, nothing else touched).
On every single-set album page it (1) adds a button "Match <Set> in Find Your Mat-ch" under the brand button in the hero and
(2) points the footer "Try it in Find Your Mat-ch" link at /find-your-match?set=<slug> (FYM 1.25.16 deep link).
Map = FYM D.sets[].album (build 1.25.15/1.25.16), 45 pages; the holiday page (10 sets) is skipped.
NEW ALBUM: add its path -> [fym slug, name] to the map and re-paste (album step 'album_opens_set_in_fym').
Rebuild: python3 builder/fym_fix_dec09/album_fym_map.py (TODO) or edit the JSON in place.
