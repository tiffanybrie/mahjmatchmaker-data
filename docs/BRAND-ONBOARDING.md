# Full Brand Onboarding Procedure (pointer)

The procedure lives in Tiffany's Google Doc, where she can see it (Nov 19 2026, her rule "nothing can be hidden from me"):
https://docs.google.com/document/d/1N89nHjiGxXczyPzN0qpmP6V_XxzSCxmJPffh1vkVA70/edit

Trigger: Tiffany says a brand is new, OR an email shows a brand we applied to said yes. No yes from her in either case.
Change the Doc first, then any code or routine that follows it. CLAUDE.md partner rules (CODE FIRST, checklist) still hold.

- FYM TILE BACKS AT ONBOARDING (Tiffany Dec 1): a new tile set enters FYM WITH its Table view back done in the same run: brand back pattern known (config per brand), real back cut from the listing photos (not a blank face, not a measured flat colour), brand tile size from specs (once per brand). Leaving it out of Table view "for later" is not allowed; only a truly unfindable back is grayed, and Tiffany is asked that day.
- TABLE VIEW WALLS GATE (Tiffany Dec 11; added Dec 12, also in the Google Doc): no tile set ships to FYM with flat walls. Real back patch (>=100 px both sides, cut from the brand's photos with builder/table_view/patch_sheet_nov20.py) or an explicit exception WITH a reason in config/fym-backs-exceptions.json. Enforced by builder/fym_gate.py [177] (scripts/checks/fym_backs_check.py). The Dec 12 backlog in that file is frozen (303 sets; may only shrink), so a new brand cannot be parked there.
- GOOGLE CHECK GROUP AT ONBOARDING (Tiffany Dec 28 2026 1:52pm, after Bloomjong was approved Dec 14 and never checked): the day the code page goes live the brand goes into group2 in HQ aioCloud/check-groups AND config/google-check-groups.json (same edit). Main places it after two weeks. Gate on the front door: scripts/checks/google_checks_cover_partners.py (live sitemap vs groups; FAIL = a partner in no group; NOT READ is never a pass). Also in the Google Doc.
