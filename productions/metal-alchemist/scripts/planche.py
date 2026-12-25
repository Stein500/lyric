"""Planches : planche.py scenes <salve> <out.jpg> | scenes [all] | <clip.mp4> <out.jpg> (1 image/plan)"""
import glob, json, subprocess, sys
import numpy as np
from PIL import Image
from moteur import BASE, FF
if sys.argv[1] == 'scenes':
    if len(sys.argv) > 2 and sys.argv[2] != 'all':  # planche d'une salve : scenes salve-a out.jpg
        paths, c, out = sorted(glob.glob(str(BASE / f'scenes/{sys.argv[2]}/scene-*.jpg')), key=lambda x: x.split('scene-')[1]), 5, BASE / sys.argv[3]
        ims = [Image.open(p).resize((275, 440), Image.LANCZOS) for p in paths]
    else:
        ims = [Image.open(p).resize((384, 480), Image.LANCZOS) for p in sorted(glob.glob(str(BASE / 'scenes/*/scene-*.jpg')), key=lambda x: x.split('scene-')[1])]; c, out = 5, BASE / 'qa/planche-24-scenes.jpg'
else:
    H = 1920 if '9x16' in sys.argv[1] else (1350 if '4x5' in sys.argv[1] else 1760); W = 1100 if H == 1760 else 1080; P = json.load(open(BASE / 'plans.json')); ims = []; c, out = 9, sys.argv[2]
    for a, b in zip(P, P[1:] + [dict(debut=97.93)]):
        r = subprocess.run([FF, '-v', 'error', '-ss', f"{(a['debut'] + b['debut']) / 2:.2f}", '-i', sys.argv[1], '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        ims.append(Image.fromarray(np.frombuffer(r, np.uint8).reshape(H, W, 3)).resize((216, H // 5), Image.LANCZOS))
w, h = ims[0].size; S = Image.new('RGB', (w * c, h * -(-len(ims) // c)))
for i, im in enumerate(ims): S.paste(im, (i % c * w, i // c * h))
S.save(out, quality=88); print(out, S.size)
