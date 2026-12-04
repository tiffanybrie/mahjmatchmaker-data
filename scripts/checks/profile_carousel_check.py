#!/usr/bin/env python3
"""A tile-set profile she approved must have its carousel built within 12 hours (Tiffany Dec 4 8:51am: Beaumont's approved
profile sat unbuilt ~19h, "How was that missed?"). Fails for any config/profiles/<key>.json with approved_by_tiffany whose
assets/social/<key>-launch/intro/ has fewer than 7 slides after 12h. Approval time = file's `approved_at` (ISO) else its git commit time."""
import json, glob, os, sys, subprocess, datetime as dt
fails = []
for f in sorted(glob.glob("config/profiles/*.json")):
    if "text-draft" in f: continue
    try: d = json.load(open(f))
    except Exception: continue
    if not d.get("approved_by_tiffany"): continue
    key = d.get("key") or os.path.basename(f)[:-5]
    built = len(glob.glob(f"assets/social/{key}-launch/intro/[1-7].jpg"))
    if built >= 7: continue
    t = d.get("approved_at")
    if t: when = dt.datetime.fromisoformat(t)
    else:
        ts = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ct", "--", f], capture_output=True, text=True).stdout.split()
        when = dt.datetime.fromtimestamp(int(ts[-1]), dt.timezone.utc) if ts else None
    if when is None: continue
    if when.tzinfo is None: when = when.replace(tzinfo=dt.timezone.utc)
    hrs = (dt.datetime.now(dt.timezone.utc) - when).total_seconds() / 3600
    if hrs > 12: fails.append(f"{key}: profile approved {hrs:.0f}h ago, carousel {built}/7 slides built (build it: scripts/social/tileprofile/intro.py {key})")
if fails:
    print("PROFILE CAROUSEL NOT BUILT (approved profile, over 12h):"); [print("  " + x) for x in fails]; sys.exit(1)
print("PASS")
