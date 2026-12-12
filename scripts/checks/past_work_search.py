#!/usr/bin/env python3
"""Search for past work BEFORE saying a reel, design or file doesn't exist.

Rule (Main -> Claude Code, Dec 11 8:08pm, after the Nov 19 Dear Santa album-reel template was
called lost while its sister reels sat in HQ posts /_blob/ the whole time): nobody says a past
reel or design "doesn't exist", "isn't in the repo" or "was never made" until this has run and
printed its three sources, AND Planoly drafts were listed (list_post_groups; a script can't call
the connector, so paste or save its JSON and pass --planoly).

Sources:
  1. git: commit messages on every fetched branch + file paths in this checkout
  2. HQ posts: assets/social/hq-blobs/INDEX.json (every HQ video, copied Dec 12) and, with
     --posts <dump.jsonl>, every post's id/title/note/caption/media labels
  3. Planoly: --planoly <list_post_groups JSON>; without it the run says NOT SEARCHED and exits 3

Usage: past_work_search.py <keyword> [more keywords] [--posts dump.jsonl] [--planoly groups.json]
Exit 0 = something found; 1 = searched all three, nothing found; 3 = Planoly not searched.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def git(*a):
    try:
        return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True, timeout=90).stdout
    except Exception as e:
        return f'(git failed: {e})'


def main(argv):
    posts = planoly = None
    kws = []
    it = iter(argv)
    for a in it:
        if a == '--posts':
            posts = next(it)
        elif a == '--planoly':
            planoly = next(it)
        else:
            kws.append(a)
    if not kws:
        print(__doc__); return 2
    rx = re.compile('|'.join(re.sub(r'(\\ |-|_)+', r'[\\s_-]+', re.escape(k)) for k in kws), re.I)
    hits = 0

    print('== 1. git commit messages (all fetched branches)')
    out = git('log', '--all', '--oneline', '-i', *sum((['--grep', k] for k in kws), []), '-n', '40')
    print(out.strip() or '  none'); hits += bool(out.strip())
    print('== 1b. file paths in this checkout')
    paths = [p for p in git('ls-files').splitlines() if rx.search(p)]
    print('\n'.join('  ' + p for p in paths[:60]) or '  none'); hits += bool(paths)
    if len(paths) > 60:
        print(f'  ... {len(paths) - 60} more')

    print('== 2. HQ posts videos (assets/social/hq-blobs/INDEX.json)')
    idx = os.path.join(ROOT, 'assets/social/hq-blobs/INDEX.json')
    if os.path.exists(idx):
        rows = [r for r in json.load(open(idx)) if rx.search(r.get('post_id', ''))]
        for r in rows:
            print(f"  {r['post_id']}  {r['path']}")
        print('  none' if not rows else ''); hits += bool(rows)
    else:
        print('  INDEX.json missing: sparse checkout? git sparse-checkout add assets/social/hq-blobs')
    if posts:
        print(f'== 2b. HQ posts dump {posts}')
        n = 0
        for line in open(posts):
            try:
                r = json.loads(line)
            except Exception:
                continue
            d = r.get('data') or r
            blob = ' '.join([r.get('id', ''), str(d.get('title', '')), str(d.get('note', '')),
                             str(d.get('caption', ''))] + [str(m.get('label', '')) for m in d.get('media') or []])
            if rx.search(blob):
                n += 1
                print(f"  {r.get('id')}  [{d.get('status')}]  {str(d.get('title', ''))[:80]}")
        print('  none' if not n else ''); hits += bool(n)
    else:
        print('== 2b. HQ posts dump: not given (db_list posts, save as jsonl, pass --posts)')

    print('== 3. Planoly drafts')
    if not planoly:
        print('  NOT SEARCHED: run list_post_groups (IG workspace 019fc27c-0bef-7533-bc3f-030acc19a135),'
              ' save the JSON, pass --planoly. Do not say it does not exist yet.')
        return 3
    txt = open(planoly).read()
    found = sorted(set(m.group(0) for m in re.finditer(r'[^"\n]{0,60}(' + rx.pattern + r')[^"\n]{0,60}', txt, re.I)))
    print('\n'.join('  ' + f for f in found[:30]) or '  none'); hits += bool(found)

    print('FOUND: look at these before building or answering' if hits else
          'NOTHING FOUND in git, HQ posts or Planoly: now you may say so, naming the three sources')
    return 0 if hits else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
