#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""07_tags_mp3.py — tags ID3 propres + pochette carrée 100 % IA (aucun crédit technique)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import COVERS, RENDERS
from PIL import Image
from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC
from mutagen.id3 import ID3NoHeaderError
from mutagen.mp3 import MP3

mp3 = RENDERS / "wadjaya-gbetche-vivi.mp3"
tmp = Path("/tmp/apic.jpg")
Image.open(COVERS / "cover-03-carree-mp3.jpg").convert("RGB").resize((1000, 1000), Image.LANCZOS).save(tmp, quality=92)
try:
    tags = ID3(str(mp3))
except ID3NoHeaderError:
    tags = ID3()
tags.delete()                        # repart de zéro : aucun tag hérité
tags.add(TIT2(encoding=3, text="Gbètché Vivi"))
tags.add(TPE1(encoding=3, text="Wadjaya"))
tags.add(TALB(encoding=3, text="Gbètché Vivi"))
tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=tmp.read_bytes()))
tags.save(str(mp3), v2_version=3)
a = MP3(str(mp3))
print(f"MP3 {a.info.length:.2f} s | {a.info.bitrate//1000} kb/s | tags:")
for k, v in a.tags.items():
    print(f"  {k:12s} = {'<image %d o>' % len(v.data) if k.startswith('APIC') else v}")
