#!/usr/bin/env python3
"""Stop hook: 'Am I allowed to stop working?' (Tiffany Nov 21 2026 5:10pm: "After you complete a task... am I allowed to
stop working? Couldn't someone just ask you that? And you would be like, actually, no, I'm not. I better grab something else.")
Runs every time Claude is about to end a turn. If docs/OVERDUE.md still has lines, it refuses the stop ONCE and puts the
question and the next lines in front of Claude. The second time (stop_hook_active) it lets the turn end, so it can never loop.
Rule: CLAUDE.md NEVER STOP WORKING."""
import json, os, sys
try: d = json.load(sys.stdin)
except Exception: d = {}
# Dec 5 2026 10:42pm (Tiffany: "there's no reason to wait and yet you just did"): Main answered her and left two doable asks for a wake
# 20 minutes later. While docs/HER-ASKS.md has a line NOT marked BLOCKED, the stop is refused again and again (up to 4 times a turn,
# so a broken tool cannot loop forever); "I answered her and set a wake" is no longer a way out.
try:
    _R0=os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    _open=[l for l in open(os.path.join(_R0,'docs/HER-ASKS.md'),encoding='utf-8') if l.startswith('- asked ') and 'BLOCKED:' not in l]
    _cf='/tmp/may_i_stop_count_'+str(d.get('session_id','x'))
    _n=int(open(_cf).read()) if os.path.exists(_cf) and d.get('stop_hook_active') else 0
    if _open and _n<4:
        open(_cf,'w').write(str(_n+1))
        print('YOU MAY NOT STOP. Her asks are open and doable right now. Do line 1 in THIS turn; a wake is only a safety net, never the plan. '
              'Only a line marked "BLOCKED: <what only she can do>" (and she has been told) may be left.\n'+''.join(_open[:4]),file=sys.stderr); sys.exit(2)
except SystemExit: raise
except Exception: pass
if d.get('stop_hook_active'): sys.exit(0)
# Dec 1 2026 (Lemondrop page sat 6 days after approval): an approved brand with no live code page blocks the stop.
try:
    import subprocess
    _r=os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    _nb=subprocess.run(['python3','scripts/checks/new_brand_floor.py'],cwd=_r,capture_output=True,text=True,timeout=15).stdout.strip()
    if _nb:
        print('YOU MAY NOT STOP: an approved partner has no live code page / codes-page row. Build and publish it now (Main does it, in her Chrome).\n'+_nb,file=sys.stderr); sys.exit(2)
    _fy=subprocess.run(['python3','scripts/checks/new_partner_fym_floor.py'],cwd=_r,capture_output=True,text=True,timeout=200).stdout.strip()
    if _fy:
        print('YOU MAY NOT STOP: a new partner is not in Find Your Mat-ch (onboarding step, same day as its page; Tiffany Dec 2). Bring its tile sets and mats in now (all-or-nothing gate, three places).\n'+_fy,file=sys.stderr); sys.exit(2)
except Exception: pass
R = os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Dec 5 2026: her direct asks come first (docs/HER-ASKS.md); the old message showed only the 6 NEWEST overdue lines, so older asks never surfaced.
try:
    import subprocess as _sp
    _nj=_sp.run(['python3',os.path.join(R,'scripts/checks/next_job.py')],capture_output=True,text=True,timeout=10)
    if 'DO LINE 1' in _nj.stdout: print('YOU MAY NOT STOP while her asks are open, unless this reply answers her and a wake is set whose first act is next_job.py line 1.\n'+_nj.stdout,file=sys.stderr); sys.exit(2)
except SystemExit: raise
except Exception: pass
try: lines = [l for l in open(os.path.join(R, 'docs/OVERDUE.md'), encoding='utf-8').read().split('\n') if l.startswith('- since ')]
except Exception: sys.exit(0)
if not lines: sys.exit(0)
msg = ["AM I ALLOWED TO STOP WORKING? (CLAUDE.md NEVER STOP WORKING, Tiffany Nov 21 2026)",
       f"docs/OVERDUE.md still has {len(lines)} open lines. A deadline is the latest date, not the start date.",
       "You may end this turn ONLY if one of these is true:",
       " (a) Tiffany asked a direct question and this reply answers it, AND a wake-up (send_later) naming the next line is already set; or",
       " (b) every line left needs something you cannot reach right now (her Chrome, her yes), AND the hourly Chrome re-test wake is set.",
       "Otherwise do not stop: start the next doable line now. The last 6 lines on the list:"]
msg += ['  ' + l[:260] for l in lines[-6:]]
print('\n'.join(msg), file=sys.stderr)
sys.exit(2)
