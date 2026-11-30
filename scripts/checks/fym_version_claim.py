"""Before building an FYM release: fetch fym-site-preview and print the next free version, so two sessions never
both build the same number off the same base (Nov 30 2026: the Find Your Mat-ch thread and Main both made '1.24.8'
from 1.24.7 within the hour). usage: python3 scripts/checks/fym_version_claim.py <fsp worktree>"""
import subprocess,sys,re
wt=sys.argv[1] if len(sys.argv)>1 else '/home/claude/fsp'
g=lambda *a:subprocess.run(['git','-C',wt,*a],capture_output=True,text=True).stdout
g('fetch','-q','origin','+refs/heads/fym-site-preview:refs/remotes/origin/fym-site-preview')
tree=g('ls-tree','-d','--name-only','origin/fym-site-preview','site-app/')
vs=sorted({tuple(map(int,m.groups())) for m in re.finditer(r'fym-v(\d{3})-(\d+)',tree)})
last=vs[-1];maj,minr=divmod(last[0],100)
nx=(last[0],last[1]+1) if last[1]<9 else (last[0]+1,0)
print(f'last build on origin: 1.{last[0]-100}.{last[1]}  -> build the next one as 1.{nx[0]-100}.{nx[1]} = fym-v{nx[0]}-{nx[1]} on top of origin/fym-site-preview')
head=g('rev-parse','HEAD').strip();tip=g('rev-parse','origin/fym-site-preview').strip()
if g('merge-base','--is-ancestor',tip,head)=='' and subprocess.run(['git','-C',wt,'merge-base','--is-ancestor',tip,head]).returncode!=0:
    print('WARNING: your branch does not contain origin/fym-site-preview: rebase first'); sys.exit(1)
