#!/usr/bin/env python3
"""Maquette technique NON VALIDÉE du teaser. Ne constitue pas un rendu final."""
import json
import subprocess
import textwrap
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[3]
PROD = ROOT / 'productions' / 'rien-a-prouver'
WORK = PROD / 'travail'
WORK.mkdir(exist_ok=True)
source = list(ROOT.glob('Rien à Prouver - En Paix*.ogg'))
if len(source) != 1:
    raise SystemExit('Une unique source audio est nécessaire.')
verses = json.loads((PROD / 'verses_map.json').read_text(encoding='utf-8'))['verses']
start, duration = 41.41, 10.0

def stamp(t):
    cs = max(0, round(t * 100))
    return f'{cs // 360000}:{(cs // 6000) % 60:02}:{(cs // 100) % 60:02}.{cs % 100:02}'

def escape(s):
    return s.replace('\\', ' ').replace('{', '(').replace('}', ')')

header = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Paroles,Caveat,132,&H00FFFFFF,&H00FFFFFF,&H00151525,&H00000000,-1,0,0,0,100,100,0,0,1,5,0,5,170,170,0,1
Style: Badge,Caveat,56,&H20FFFFFF,&H20FFFFFF,&H00151525,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,8,170,170,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
events = ['Dialogue: 1,0:00:00.00,0:00:10.00,Badge,,0,0,0,,{\\fad(400,400)}WTBW']
for v in verses:
    if v['texte_affiche'] is None:
        continue
    a = max(0, v['debut'] - start)
    b = min(duration, v['fin_transition_estimee'] - start)
    if a >= b:
        continue
    lines = textwrap.wrap(escape(v['texte_affiche']), width=20, break_long_words=False)
    text = r'\N'.join(lines)
    # Transition de maquette : pas un calage mot à mot.
    effect = r'{\move(540,1040,540,960,0,350)\fad(180,150)}'
    events.append(f'Dialogue: 0,{stamp(a)},{stamp(b)},Paroles,,0,0,0,,{effect}{text}')
ass = WORK / 'teaser-maquette.ass'
ass.write_text(header + '\n'.join(events) + '\n', encoding='utf-8')
out = WORK / 'teaser-maquette.mp4'
background = PROD / 'fonds' / 'scene-06.jpg'
# Paths are generated under a controlled directory, with no filter-special characters.
filters = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,ass=filename='{ass}':fontsdir='{PROD / 'fonts'}'"
cmd = [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-hide_banner', '-loop', '1', '-framerate', '30', '-i', str(background), '-ss', str(start), '-i', str(source[0]), '-t', str(duration), '-map', '0:v:0', '-map', '1:a:0', '-vf', filters, '-r', '30', '-frames:v', '300', '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-map_metadata', '-1', '-movflags', '+faststart', str(out)]
subprocess.run(cmd, check=True)
from mutagen.mp4 import MP4
tags = MP4(out)
tags.delete()
tags.save()
print(f'Maquette créée : {out}')
