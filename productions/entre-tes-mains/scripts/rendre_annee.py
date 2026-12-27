#!/usr/bin/env python3
"""Rend les deux vidéos « Bonne et heureuse année 2027 » en 5.5:7, décor « oufff ».

Usage : rendre_annee.py <v1|v2> <sortie.mp4>
Paroles variées (verses_map_annee_v1/v2.json), effets « oufff » (étincelles + éclats synchronisés),
badge TechStein <-> WTBW, cartes titre intro/finale « Bonne et heureuse année 2027 ».
"""
import json, pathlib, subprocess, sys, tempfile, time, wave
import numpy as np
from moteur import BASE, FF, FPS, SR, Film

quoi, sortie = sys.argv[1:3]
TITRE_INTRO = [('Bonne', 230, 0), ('et heureuse', 200, 0), ('année 2027', 230, 0), ('TechStein', 118, 1)]
TITRE_OUTRO = 'Bonne et heureuse année 2027'
f = Film('5x7', verses_fichier=BASE / f'verses_map_annee_{quoi}.json', decor='oufff',
         titre_intro=TITRE_INTRO, titre_outro=TITRE_OUTRO, muet=0.0)
W, H, n = f.F['W'], f.F['H'], f.n
ech = round(n * SR / FPS); a0 = 0; pcm = f.pcm[a0:a0 + ech].astype(np.float32)
pcm = np.pad(pcm, ((0, ech - len(pcm)), (0, 0)))
wav = tempfile.mktemp('.wav')
with wave.open(wav, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.astype(np.int16).tobytes())
cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
       '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-map_chapters', '-1',
       '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1',
       '-c:v', 'libx264', '-preset', 'fast', '-crf', '26', '-maxrate', '5M', '-bufsize', '10M', '-profile:v', 'high', '-threads', '2',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
       '-bsf:v', 'filter_units=remove_types=6', '-c:a', 'aac', '-b:a', '256k', '-frames:v', str(n),
       '-fflags', '+bitexact', '-flags:v', '+bitexact', '-flags:a', '+bitexact',
       '-metadata:s:v', 'handler_name=', '-metadata:s:a', 'handler_name=', '-movflags', '+faststart', sortie]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE); t = time.time()
for i in range(n):
    p.stdin.write(f.image(i).tobytes())
    if i % 300 == 299: print(f'{i+1}/{n}  {(i+1)/(time.time()-t):.1f} i/s', flush=True)
p.stdin.close(); assert p.wait() == 0; pathlib.Path(wav).unlink()
json.dump(dict(version=quoi, format='5x7', images=n, duree=n / FPS, plans=len(f.plans), vers=f.rapport),
          open(BASE / f'qa/lisibilite-annee-{quoi}.json', 'w'), ensure_ascii=False, indent=1)
print('fini', sortie, pathlib.Path(sortie).stat().st_size // 1024, 'Ko', round(time.time() - t), 's')
