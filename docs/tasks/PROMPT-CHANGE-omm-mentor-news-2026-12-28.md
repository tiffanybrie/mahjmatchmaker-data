# Task prompt change (needs Tiffany's yes): Oh My Mahjong + Mahji Mentors news stays on top of HQ

Her ask, Dec 9 11:38am: every new Oh My Mahjong thing and every new Mahji Mentors group post goes in front of her (red, top of HQ) and stays there.
Read each task's CURRENT prompt first (list_triggers), add only these lines, keep every other word.

1. Mahji Mentors / Oh My Mahjong check task. ADD at the end of the "report" step:
   "For every NEW post or product news from Oh My Mahjong or the Mahji Mentors group, add one item to hq/now `vip`: {nid:'omm-news-<yyyy-mm-dd>-<short>', since:<ISO now>, text:'<what it is, one plain line>', why:'<date/time/link>', url:'<link>'}. Read hq/now first, write with its version, never remove another item."
2. Morning HQ cleanup task. ADD to its rules:
   "Never archive, move or reword a hq/now `vip` item whose nid starts with 'omm-news-' unless Tiffany tapped Done on it."
   ADD (second open request, FOR-REBUILD: archivedPlan came back): "Days dropped from hq/social `plan` go to archive/social-plans/docs/<first>_to_<last>, never into an archivedPlan* field on hq/social."
