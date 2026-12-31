#!/usr/bin/env python3
"""Rendu clip 1100x1760 (208,12 s) et teaser 5:8 (refrain 11,00→36,00 s, « ENCRES VIVANTES »).

Usage: render_clip.py clip|teaser
Paroles : texte_affiche des vers ; crédits masqués (texte_affiche null) jamais affichés.
Pops : créneau A, vérifié contre la bbox des paroles + 12 px (assertion bloquante).
"""
import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import render_engine as R

PROD = R.PROD
MASTER = os.path.join(R.ROOT, 'Testosterone -Daïsky.mp3')
OUT_DIR = os.path.join(PROD, 'livrables')
FPS = 30
AUDIO_DUR = 208.12
MODE = sys.argv[1] if len(sys.argv) > 1 else 'clip'
T0, T1 = (0.0, AUDIO_DUR) if MODE == 'clip' else (11.0, 36.0)
DUR = T1 - T0
FFMPEG = __import__('imageio_ffmpeg').get_ffmpeg_exe()

vm = json.load(open(os.path.join(PROD, 'verses_map.json'), encoding='utf-8'))
verses = [v for v in vm['vers'] if v.get('texte_affiche')]
scene_files = sorted(f for f in os.listdir(R.SCN) if f.startswith('S') and f.endswith('.png'))
assert len(scene_files) == 24, scene_files
scenes = [R.normalize_scene(os.path.join(R.SCN, f)) for f in scene_files]
SCENE_DUR = AUDIO_DUR / 24.0
XF = 0.6

def scene_at(t):
    """Retourne (image_courante, image_suivante, alpha) pour le fondu enchaîné."""
    i = min(23, int(t // SCENE_DUR))
    local = t - i * SCENE_DUR
    a_img = R.scene_to_frame(scenes[i], local, SCENE_DUR)
    if local > SCENE_DUR - XF and i < 23:
        b_img = R.scene_to_frame(scenes[i + 1], 0.0, SCENE_DUR)
        alpha = (local - (SCENE_DUR - XF)) / XF
        return a_img, b_img, alpha
    return a_img, None, 0.0

# --- pré-calcul des paroles : couche RGBA par vers (encre/halo choisis sur le fond du milieu) ---
lyr = []
for v in verses:
    mid = (v['debut_s'] + v['fin_s']) / 2
    bg, _, _ = scene_at(mid)
    txt = v['texte_affiche']
    sz = R.choose_size(txt, 0.6)
    if sz is None:
        raise SystemExit(f"ERREUR taille : {v['id']} « {txt} »")
    res = R.paint_text_on_bg(bg, txt, sz, 0.6, 550, 560, return_layer=True)
    if res is None:
        raise SystemExit(f"ERREUR rendu : {v['id']}")
    layer, origin, bbox, meta = res
    lyr.append({'v': v, 'layer': layer, 'origin': origin, 'bbox': bbox, 'meta': meta})

# --- badge alterné WTBW ↔ TESTOSTÉRONE (centre de l'ensō) ---
badges = {}
for name, sz in (('WTBW', 56), ('TESTOSTÉRONE', 40)):
    res = R.paint_text_on_bg(Image.new('RGB', (R.W, R.H), (20, 16, 18)), name, sz, 0.2,
                             R.ENSŌ_CENTER[0], R.ENSŌ_CENTER[1] - 30,
                             forced_ink=(255, 243, 218), forced_halo=(4, 4, 8),
                             return_layer=True)
    badges[name] = res[0], res[1]

BELL = R.bell_vector(76)
# pops : créneau A, durée courte, jamais pendant un crédit masqué (verses sans texte)
pop_times = []
for v in vm['vers']:
    if v.get('texte_affiche') and v['section'] in ('refrain',) and (v['debut_s'] - T0) > 0:
        pop_times.append(v['debut_s'] + 0.15)
rng = random.Random(42)
pops = []
for k, t in enumerate(pop_times):
    if not (T0 <= t <= T1 - 0.7):
        continue
    x = rng.randint(330, 650 - 76); y = rng.randint(120, 480 - 76)
    pops.append((t, x, y))
    # contrôle de collision : la boîte du pop ne doit pas toucher les paroles de ce moment (+12 px)
    px0, py0, px1, py1 = x, y, x + 76, y + 76
    for L in lyr:
        if L['v']['debut_s'] - 0.6 <= t <= L['v']['fin_s'] + 0.6:
            bx0, by0, bx1, by1 = L['bbox']
            assert not (px0 < bx1 + 12 and px1 > bx0 - 12 and py0 < by1 + 12 and py1 > by0 - 12), \
                f"collision pop {t:.2f}s / {L['v']['id']}"

def alpha_paste(canvas, layer, pos, a=1.0):
    if a <= 0:
        return
    if a < 1.0:
        arr = np.asarray(layer).copy()
        arr[..., 3] = (arr[..., 3].astype(np.float32) * a).astype(np.uint8)
        layer = Image.fromarray(arr, 'RGBA')
    x, y = pos
    canvas.alpha_composite(layer, (int(x), int(y)))

def frame_at(t_abs):
    t = t_abs
    a_img, b_img, alpha = scene_at(t)
    base = a_img if b_img is None else Image.blend(a_img, b_img, alpha)
    canvas = base.convert('RGBA')
    if MODE == 'teaser':
        prog = (t - 11.0) / 25.0
        canvas = R.draw_enso(canvas, prog, t, rms=0.6)
    else:
        canvas = R.draw_enso(canvas, 1.0, t, rms=0.25)
    # badge alterné toutes les 4 s, fondu 0,4 s
    k = int(t // 4) % 2
    name = 'WTBW' if k == 0 else 'TESTOSTÉRONE'
    local = t % 4
    ba = min(1.0, local / 0.4, (4 - local) / 0.4)
    layer, org = badges[name]
    w, h = layer.size
    alpha_paste(canvas, layer, (R.ENSŌ_CENTER[0] - w // 2, R.ENSŌ_CENTER[1] - 30 - h // 2), max(0.0, ba))
    # pops (clochette vectorielle, court fondu)
    for (pt, x, y) in pops:
        d = t - pt
        if 0 <= d < 0.7:
            e = min(1.0, d / 0.1, (0.7 - d) / 0.2)
            alpha_paste(canvas, BELL, (x, y), e)
    # paroles animées : ondulation ±3 px, fondu entrée 12 %, sortie 10 % de la durée du vers
    for L in lyr:
        v = L['v']
        if not (v['debut_s'] <= t <= v['fin_s']):
            continue
        dur = v['fin_s'] - v['debut_s']
        p = (t - v['debut_s']) / dur
        ain = min(1.0, p / 0.12) if p < 0.12 else 1.0
        aout = min(1.0, (1 - p) / 0.10) if p > 0.90 else 1.0
        a = max(0.0, min(ain, aout))
        dx = 3.0 * math.sin(2 * math.pi * t / 2.4 + v['debut_s'])
        dy = 2.0 * math.sin(2 * math.pi * t / 3.1 + 1.3)
        ox, oy = L['origin']
        alpha_paste(canvas, L['layer'], (ox + dx, oy + dy), a)
    return canvas.convert('RGB')

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    name = 'clip-1100x1760.mp4' if MODE == 'clip' else 'teaser-1100x1760.mp4'
    out = os.path.join(OUT_DIR, name)
    n = int(round(DUR * FPS))
    cmd = [FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{R.W}x{R.H}', '-r', str(FPS), '-i', '-',
           '-ss', f'{T0:.3f}', '-t', f'{DUR:.3f}', '-i', MASTER,
           '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-af', f'afade=t=in:d=0.5,afade=t=out:st={DUR-1.5:.3f}:d=1.5',
           '-map_metadata', '-1', '-movflags', '+faststart', out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        t = T0 + i / FPS
        proc.stdin.write(np.asarray(frame_at(t), dtype=np.uint8).tobytes())
        if i % 300 == 0:
            print('frame', i, '/', n, flush=True)
    proc.stdin.close(); proc.wait()
    print('OK', out, flush=True)

if __name__ == '__main__':
    print('pops', len(pops), 'lyr', len(lyr), 'mode', MODE, flush=True)
    main()
