#!/usr/bin/env python3
"""Beaumont Find Your Mat-ch reel, sharp copy (Tiffany Dec 10 2026 11:53pm: it looked soft on replay). Same frames, same timing as
beaumont_reel_build.py; only the encode changes (scripts/social/reels/encode_hq.py: raw RGB in, ONE libx264 High pass, preset slow).
Source = the reel's own lossless PNG stills in assets/social/beaumont-launch/reel/v1/ + its end card clip (endcard.mp4: the only source
of the animated end card that exists; it is decoded into the same single encode, not re-joined).
Why v1 was soft (measured): every still was encoded as its own clip with `-preset veryfast -crf 18` and the end card was a THIRD-generation
encode (Deco end card mp4 -> PNG -> veryfast CRF 18), at 2.2 Mbps overall. Stills compress to a low bitrate at any quality, so for this
reel the bitrate gate is not the test: the 100% frame check is.
Out: assets/social/beaumont-launch/reel/v1/beaumont-fym-reel-hq.mp4   Usage: python3 scripts/social/reels/beaumont_reencode_hq.py"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from encode_hq import Encoder, gate
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'; OUT = R + 'assets/social/beaumont-launch/reel/v1/'
enc = Encoder(OUT + 'beaumont-fym-reel-hq.mp4', crf=10)
for k in sorted(x[:-4] for x in os.listdir(OUT) if x[:2].isdigit() and x.endswith('.png')):
    d = 2.0 if 'cta' in k or 'view-close' in k else 3.0 if 'yourturn' in k else 0.6 if '-hook-' in k else 1.0   # the builder's own durations
    enc.add_image(Image.open(OUT + k + '.png').convert('RGB'), round(d * 30))
enc.add_clip(OUT + 'endcard.mp4'); enc.close()
print(gate(OUT + 'beaumont-fym-reel-hq.mp4'))
