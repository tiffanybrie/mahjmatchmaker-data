#!/bin/bash
# run a repo command with /home/claude/wt mounted at the hardcoded path AND git still working (worktree gitdir kept reachable)
exec unshare -m bash -c 'mkdir -p /mnt/realgit && mount --bind /home/claude/mahjmatchmaker-data/.git /mnt/realgit && mount --bind /home/claude/wt /home/claude/mahjmatchmaker-data && cd /home/claude/mahjmatchmaker-data && export GIT_DIR=/mnt/realgit/worktrees/wt GIT_COMMON_DIR=/mnt/realgit GIT_WORK_TREE=/home/claude/mahjmatchmaker-data && '"$1"
