# -*- coding: utf-8 -*-
"""MP3 48kHz stéréo CBR 320k depuis maître, tags propres, -map_metadata -1.
Cover carrée APIC : en attente (limite 10 images/tour) — MP3 livré SANS APIC, déclaré non-conforme §8bis en attendant."""
import subprocess, os
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = "productions/joyeux-noel-au-benin"
MASTER = "Joyeux Noël au Bénin - Le Cœur en Or - Treblo.ogg"
OUT = f"{ROOT}/livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3"
os.makedirs(f"{ROOT}/livrables", exist_ok=True)
# Tags confirmés uniquement : titre, artiste. Pas de cover (pending).
cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
       "-i", MASTER,
       "-map_metadata", "-1",
       "-vn",
       "-c:a", "libmp3lame", "-b:a", "320k", "-ar", "48000", "-ac", "2",
       "-metadata", "title=Joyeux Noël au Bénin — Le Cœur en Or",
       "-metadata", "artist=Treblo",
       OUT]
print(" ".join(cmd))
subprocess.run(cmd, check=True)
print(f"MP3 écrit : {OUT}")
# Relit tags via ffmpeg -i
import subprocess as sp
out = sp.run([FF, "-hide_banner", "-i", OUT], capture_output=True, text=True).stderr
print(out)
