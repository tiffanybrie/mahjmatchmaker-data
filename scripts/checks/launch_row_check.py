"""Launch row = 3 posts (Tiffany Dec 8 12:00pm): (1) dating-profile carousel, (2) MIDDLE post (single or carousel highlight),
(3) reel. Beaumont shipped carousel + reel with no middle; this refuses to call a launch kit ready without all three.
Usage: python3 launch_row_check.py <key> [<key> ...]   (exit 1 on any FAIL)"""
import sys, os, glob
R = '/home/claude/mahjmatchmaker-data/assets/social/'
bad = 0
for key in sys.argv[1:]:
    d = R + f'{key}-launch/'
    car = glob.glob(d + 'intro-framed/1.jpg')
    mid = [p for p in ('middle/1.jpg', 'grid-v2/*.jpg', 'top4/*.jpg', 'top3/*.jpg', 'fym-carousel/1.jpg', 'middle.jpg') if glob.glob(d + p)]
    reel = glob.glob(d + 'reel/**/*.mp4', recursive=True)
    miss = [n for n, ok in (('carousel', car), ('middle post', mid), ('reel', reel)) if not ok]
    print(('FAIL ' if miss else 'PASS ') + key + (': missing ' + ', '.join(miss) if miss else f': carousel + middle ({mid[0]}) + reel'))
    bad += bool(miss)
sys.exit(1 if bad else 0)
