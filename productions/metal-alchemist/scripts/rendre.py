"""Rendu : rendre.py <5x8|teaser> <sortie.mp4>
H.264 yuv420p BT.709, 30 i/s, faststart ; aucune métadonnée, aucun nom d'encodeur dans le fichier.
Format unique 5:8 (1100x1760) — plus de 9:16 (règle artiste)."""
import json, pathlib, subprocess, sys, tempfile, time, wave
import numpy as np
from moteur import BASE, FF, FPS, SR, Film
from finaliser import finaliser
quoi, sortie = sys.argv[1:3]
TEASER = (37.77, 10.0)   # refrain « Boom boom boom dans le crâne » (d'après le LRC)
f = Film('5x8', *TEASER, teaser=True) if quoi == 'teaser' else Film(quoi)
W, H, n = f.F['W'], f.F['H'], f.n
ech = round(n * SR / FPS); a0 = round(f.t0 * SR); pcm = f.pcm[a0:a0 + ech].astype(np.float32)
pcm = np.pad(pcm, ((0, ech - len(pcm)), (0, 0)))
if quoi == 'teaser':
    e, s = int(.03 * SR), int(.18 * SR); pcm[:e] *= np.linspace(0, 1, e)[:, None]; pcm[-s:] *= np.linspace(1, 0, s)[:, None]
wav = tempfile.mktemp('.wav')
with wave.open(wav, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.astype(np.int16).tobytes())
cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
       '-map', '0:v', '-map', '1:a', '-map_metadata', '-1', '-map_chapters', '-1',
       '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1',
       '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '23' if quoi == 'teaser' else '27', '-maxrate', '4M', '-bufsize', '8M', '-profile:v', 'high', '-threads', '2',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
       '-bsf:v', 'filter_units=remove_types=6', '-c:a', 'aac', '-b:a', '256k', '-frames:v', str(n),
       '-fflags', '+bitexact', '-flags:v', '+bitexact', '-flags:a', '+bitexact',
       '-metadata:s:v', 'handler_name=', '-metadata:s:a', 'handler_name=', '-movflags', '+faststart', sortie]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE); t = time.time()
for i in range(n):
    p.stdin.write(f.image(i).tobytes())
    if i % 300 == 299: print(f'{i+1}/{n}  {(i+1)/(time.time()-t):.1f} i/s', flush=True)
p.stdin.close(); assert p.wait() == 0; pathlib.Path(wav).unlink(); finaliser(sortie)
json.dump(dict(format=quoi, images=n, duree=n / FPS, plans=len(f.plans), plans_substitues=f.S.substituts,
               medaille_touche_visage=[q['scene'] for q in f.plans if q.get('touche')], vers=f.rapport),
          open(BASE / f'qa/lisibilite-{quoi}.json', 'w'), ensure_ascii=False, indent=1)
print('fini', sortie, pathlib.Path(sortie).stat().st_size // 1024, 'Ko', round(time.time() - t), 's')
