import json,os
from PIL import Image
R='/home/claude/mahjmatchmaker-data/assets/social/christmas-2026/covers/'; P=json.load(open('plan.json')); os.makedirs('c',exist_ok=True); C=json.load(open('cards.json'))
for k in P:
    for i in range(len(C[k])): Image.open(f'cards/{k}-{i:02d}.jpg').convert('RGB').save(f'c/{k}-{i:02d}.jpg',quality=96)
    t=Image.open(R+k+'-cover.jpg').convert('RGB'); t.save(f'c/{k}-tall.jpg',quality=97); t.crop((0,285,1080,1635)).save(f'c/{k}-cover.jpg',quality=96)
