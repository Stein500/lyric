# -*- coding: utf-8 -*-
"""MP3 48 kHz stéréo CBR 320k depuis le maître conservé.
Tags propres, héritage de métadonnées supprimé et cover anime carrée intégrée en APIC.
Aucun son n'est généré : il s'agit uniquement d'un réencodage déclaré du maître.
"""
import subprocess
import os
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = "productions/joyeux-noel-au-benin"
MASTER = "Joyeux Noël au Bénin - Le Cœur en Or - Treblo.ogg"
COVER = f"{ROOT}/covers/cover-carree-anime.jpg"
OUT = f"{ROOT}/livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3"
os.makedirs(f"{ROOT}/livrables", exist_ok=True)

# -map_metadata -1 empêche toute métadonnée héritée du maître ; l'image est attachée APIC.
cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
       "-i", MASTER, "-i", COVER,
       "-map", "0:a:0", "-map", "1:v:0", "-map_metadata", "-1",
       "-c:a", "libmp3lame", "-b:a", "320k", "-ar", "48000", "-ac", "2",
       "-c:v", "mjpeg", "-disposition:v:0", "attached_pic", "-id3v2_version", "3",
       "-metadata", "title=Joyeux Noël au Bénin — Le Cœur en Or",
       "-metadata", "artist=Treblo",
       "-metadata:s:v:0", "title=Front cover",
       "-metadata:s:v:0", "comment=Cover (front)", OUT]
print(" ".join(cmd))
subprocess.run(cmd, check=True)
print(f"MP3 écrit avec APIC : {OUT}")
