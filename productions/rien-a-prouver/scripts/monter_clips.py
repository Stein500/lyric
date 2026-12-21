#!/usr/bin/env python3
"""Monte les deux formats avec déplacements et fondus entre scènes.

Dépendances : Pillow, numpy, imageio-ffmpeg. L'audio source est préservé.
"""
import argparse
import json
import math
import subprocess
import tempfile
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
PROD = ROOT / 'productions' / 'rien-a-prouver'
WORK = PROD / 'travail'
FONT = PROD / 'fonts' / 'Caveat.ttf'
source = list(ROOT.glob('Rien à Prouver - En Paix*.ogg'))
if len(source) != 1:
    raise SystemExit('Une unique source audio est nécessaire.')
verses = json.loads((PROD / 'verses_map.json').read_text(encoding='utf-8'))['verses']
scenes = sorted((PROD / 'fonds').glob('scene-*.jpg'))
if len(scenes) != 20:
    raise SystemExit('Les vingt scènes sont nécessaires.')


def stamp(t):
    cs = max(0, round(t * 100))
    return f'{cs // 360000}:{(cs // 6000) % 60:02}:{(cs // 100) % 60:02}.{cs % 100:02}'


def escape(s):
    return s.replace('\\', ' ').replace('{', '(').replace('}', ')')


def wrap(s, font, max_width=690):
    lines, line = [], ''
    for word in escape(s).split():
        candidate = f'{line} {word}'.strip()
        if line and font.getlength(candidate) > max_width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return r'\N'.join(lines)


def build(fmt):
    w, h = (1080, 1920) if fmt == '9x16' else (1080, 1350)
    # 5247 frames / 30 = 174.90 s. Dernière partie : carte de fin, audio prolongé au silence.
    music_duration, full_duration = 169.88, 174.9
    outdir = Path(tempfile.mkdtemp(prefix='lyric-' + fmt + '-'))
    font = ImageFont.truetype(str(FONT), 132)
    try:
        font.set_variation_by_name('Bold')
    except (OSError, ValueError):
        pass
    # Des images préparées à la bonne taille servent au décodeur concat.
    # Le recadrage central 9:16 n'est pas validé automatiquement sur les visages.
    backgrounds = []
    for i, path in enumerate(scenes):
        target = outdir / f'fond-{i + 1:02}.jpg'
        im = Image.open(path).convert('RGB')
        im = ImageOps.fit(im, (round(w*1.06/2)*2, round(h*1.06/2)*2), method=Image.Resampling.LANCZOS, centering=(0.5, 0.38))
        im.save(target, quality=91, subsampling=0)
        backgrounds.append(target)
    # Fondu de 12 images (0,4 s) en six étapes entre chaque paire de scènes.
    concat = outdir / 'scenes.ffconcat'
    with concat.open('w', encoding='utf-8') as f:
        f.write('ffconcat version 1.0\n')
        def entry(path, duration):
            f.write(f"file '{path}'\noption framerate 30\nduration {duration:.9f}\n")
        for i, p in enumerate(backgrounds):
            duration = 8.5 if i < 19 else full_duration - 19 * 8.5
            entry(p, duration - (0.4 if i < 19 else 0))
            if i < 19:
                left = Image.open(p).convert('RGB')
                right = Image.open(backgrounds[i+1]).convert('RGB')
                for step in range(1, 7):
                    blend = outdir / f'transition-{i:02}-{step:02}.jpg'
                    Image.blend(left, right, step / 7).save(blend, quality=88, subsampling=0)
                    entry(blend, 2 / 30)
        f.write(f"file '{backgrounds[-1]}'\noption framerate 30\n")
    # Calcul P10/P90 sur la zone de paroles, avec contour opaque opposé.
    y = 970 if fmt == '9x16' else 770
    stats = []
    for p in backgrounds:
        im = Image.open(p).convert('RGB').crop((170, y - 250, 910, y + 250)).resize((148, 100))
        a = np.asarray(im, dtype=np.float32)
        lum = .2126*a[:,:,0] + .7152*a[:,:,1] + .0722*a[:,:,2]
        stats.append([round(float(np.percentile(lum, 10)), 1), round(float(np.percentile(lum, 90)), 1)])
    (outdir / 'luminosite.json').write_text(json.dumps(stats, indent=2) + '\n', encoding='utf-8')
    head = f'''[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Paroles,Caveat,132,&H00FFFFFF,&H00FFFFFF,&H00151525,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,5,170,170,0,1
Style: Badge,Caveat,55,&H30FFFFFF,&H30FFFFFF,&H00151525,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,8,170,170,160,1
Style: Fin,Caveat,110,&H00FFFFFF,&H00FFFFFF,&H00151525,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,5,170,170,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    events = []
    events.append(f'Dialogue: 2,0:00:00.00,0:00:04.30,Fin,,0,0,0,,{{\\pos(540,{h//2})\\fad(500,450)}}RIEN À PROUVER')
    for i in range(math.ceil(music_duration / 2.4)):
        a, b = i * 2.4, min((i + 1) * 2.4, music_duration)
        badge = 'WTBW' if i % 2 == 0 else 'RIEN À PROUVER'
        badge_y = 150 if fmt == '9x16' else 104
        events.append(f'Dialogue: 1,{stamp(a)},{stamp(b)},Badge,,0,0,0,,{{\\an9\\pos(895,{badge_y})\\fad(300,300)}}{badge}')
    # Filet de progression discret, une étape par seconde, hors bande des paroles.
    progress_y = 1540 if fmt == '9x16' else 1220
    for second in range(math.ceil(music_duration)):
        end = min(second + 1, music_duration)
        right = round(170 + 740 * min(end / music_duration, 1))
        shape = f'm 170 {progress_y} l {right} {progress_y} {right} {progress_y + 3} 170 {progress_y + 3}'
        events.append(f'Dialogue: 1,{stamp(second)},{stamp(end)},Paroles,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H00FFFFFF&\\p1}}{shape}{{\\p0}}')
    for v in verses:
        if not v['texte_affiche']:
            continue
        a = v['debut']
        # Cap à cinq secondes pour éviter une ligne figée durant un silence long.
        # C'est une estimation : les fins vocales n'ont pas été écoutées.
        b = min(v['fin_transition_estimee'], a + 5.0, music_duration)
        if b <= a:
            continue
        scene_index = min(int(a // 8.5), 19)
        p10, p90 = stats[scene_index]
        # Encre noire sur scènes globalement claires, sinon blanche ; halo solide opposé.
        color = r'\1c&H00151525&\3c&H00FFFFFF&' if p10 > 150 and p90 > 200 else r'\1c&H00FFFFFF&\3c&H00151525&'
        # Arrivée verticale puis maintien lisible, sans estimation mot à mot.
        tags = f'{{{color}\\move(540,{y+65},540,{y},0,350)\\fad(120,120)}}'
        events.append(f'Dialogue: 0,{stamp(a)},{stamp(b)},Paroles,,0,0,0,,{tags}{wrap(v["texte_affiche"],font)}')
    events.append(f'Dialogue: 2,{stamp(music_duration)},{stamp(full_duration)},Fin,,0,0,0,,{{\\pos(540,{h//2})\\fad(400,400)}}MERCI · WTBW')
    ass = outdir / 'paroles.ass'
    ass.write_text(head + '\n'.join(events) + '\n', encoding='utf-8')
    output = PROD / 'livrables' / f'clip-{fmt}.mp4'
    motion = f"crop={w}:{h}:x='(in_w-out_w)*(0.5+0.45*sin(t*0.20))':y='(in_h-out_h)*(0.5+0.45*cos(t*0.17))'"
    vf = f"fps=30,{motion},setsar=1,ass=filename='{ass}':fontsdir='{PROD / 'fonts'}'"
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-hide_banner', '-f', 'concat', '-safe', '0', '-i', str(concat), '-i', str(source[0]), '-map', '0:v:0', '-map', '1:a:0', '-vf', vf, '-af', 'apad', '-frames:v', '5247', '-t', str(full_duration), '-r', '30', '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-map_metadata', '-1', '-movflags', '+faststart', str(output)]
    subprocess.run(cmd, check=True)
    # Effacer les tags globaux recréés par le multiplexeur (les en-têtes de codec restent).
    from mutagen.mp4 import MP4
    tags = MP4(output)
    tags.delete()
    tags.save()
    print('Clip créé :', output, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('format', choices=['9x16', '4x5'])
    build(parser.parse_args().format)
