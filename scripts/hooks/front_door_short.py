#!/usr/bin/env python3
"""SHORT FRONT DOOR (rebuild switch-over, Dec 9 2026; Tiffany: "Switch it tomorrow", Main: SWITCHOVER ACK 11:58am).
Every message: her asks first, then HQ freshness, then register alarms, then one line per ledger. About 15 lines, under 15 s.
The old 500-line door is kept word for word: python3 scripts/hooks/front_door_old.py (run it when you need its detail).
UNDO: in .claude/settings.json point UserPromptSubmit back at scripts/hooks/front_door_old.py."""
import subprocess, sys, os, datetime as dt
R = os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(R)
def run(args, t=20):
    try: return subprocess.run([sys.executable] + args, capture_output=True, text=True, timeout=t).stdout
    except Exception as e: return f"({args[0]} did not run: {type(e).__name__})\n"
out = ["=== FRONT DOOR (short; detail lives in the ledgers) ==="]
# 1. Her asks, oldest first (CLAUDE.md rule 1)
out += [l for l in run(['scripts/checks/next_job.py']).splitlines() if l.strip()][:5]
# 2. Google report missing = first thing she hears (her Nov 8 rule)
today = dt.date.today()
if not any(os.path.exists(f'docs/reports/google-revenue/{today - dt.timedelta(days=k)}.md') for k in (0, 1)):
    out.insert(1, "GOOGLE REPORT DIDN'T RUN (no report for today or yesterday in docs/reports/google-revenue). Say it first; fire trig_01LZjGfVneN3vKwweVXwbzub.")
# 3. HQ freshness (Dec 9)
out += [l for l in run(['scripts/checks/hq_fresh_check.py', '--front']).splitlines() if l.strip()]
# 3b. Rebuild questions waiting for Main (Dec 9: so she never carries pastes; Main answers in docs/FOR-REBUILD.md)
try:
    heads = [l for l in open('docs/FOR-REBUILD.md') if l.startswith('## ')]
    if heads and 'for Main' in heads[-1]:
        out.insert(1, f"REBUILD ASKS MAIN: {heads[-1][3:].strip()} in docs/FOR-REBUILD.md is unanswered. Answer under it with a '## Main answers' heading.")
except Exception: pass
# 4. Register alarms: blocked rows, hand-offs without proof, questions not asked
out += [l for l in run(['scripts/rebuild/registers.py']).splitlines() if l.strip()][:8]
# 5. One line per ledger
out += [l for l in run(['scripts/rebuild/front_door.py', '--no-write'], 40).splitlines() if l.strip()]
print("\n".join(out))
