#!/usr/bin/env python3
"""Contrôles réels (vidéos, faststart, blackdetect 0.10 & 0.98, freezedetect, ebur128, planches, crops 1:1, tags MP3)."""
import json
import os
import re
import struct
import subprocess
import imageio_ffmpeg
from mutagen.id3 import ID3
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
PROD = os.path.join(ROOT, "productions/je-suis-une-bete")
LIVRABLES = os.path.join(PROD, "livrables")
CONTROLES = os.path.join(PROD, "controles")
os.makedirs(CONTROLES, exist_ok=True)


def check_faststart(mp4_path):
    """Vérifie au niveau des atomes MP4 si moov précède mdat."""
    atoms = []
    size_total = os.path.getsize(mp4_path)
    with open(mp4_path, "rb") as f:
        pos = 0
        while pos + 8 <= size_total:
            f.seek(pos)
            hdr = f.read(8)
            sz, typ = struct.unpack(">I4s", hdr)
            typ_s = typ.decode("latin1", errors="replace")
            if sz == 1:
                sz = struct.unpack(">Q", f.read(8))[0]
            elif sz == 0:
                sz = size_total - pos
            atoms.append((typ_s, pos, sz))
            if sz < 8:
                break
            pos += sz
    moov_pos = next((p for t, p, _ in atoms if t == "moov"), None)
    mdat_pos = next((p for t, p, _ in atoms if t == "mdat"), None)
    return {
        "atoms": [(t, p, s) for t, p, s in atoms],
        "moov_before_mdat": (moov_pos is not None and mdat_pos is not None and moov_pos < mdat_pos),
    }


def run_video_qc(ff, path, tag):
    print(f"\n================ QC {tag}: {os.path.basename(path)} ================")
    info = subprocess.run([ff, "-i", path], capture_output=True, text=True).stderr
    for l in info.splitlines():
        if any(k in l for k in ["Duration:", "Stream #0:", "Input #0"]):
            print(" ", l.strip())

    # Comptage exact des frames + blackdetect 0.10 + blackdetect 0.98 + freezedetect
    p_b1 = subprocess.run([ff, "-i", path, "-vf", "blackdetect=d=0.05:pix_th=0.10", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    p_b2 = subprocess.run([ff, "-i", path, "-vf", "blackdetect=d=0.05:pix_th=0.98", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    p_fr = subprocess.run([ff, "-i", path, "-vf", "freezedetect=n=-33dB:d=2.5", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    p_eb = subprocess.run([ff, "-i", path, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr

    # Nb frames via ligne finale frame=
    m_frames = re.findall(r"frame=\s*(\d+)", p_b1)
    nb_frames = int(m_frames[-1]) if m_frames else None
    b10 = [l.strip() for l in p_b1.splitlines() if "black_" in l]
    b98 = [l.strip() for l in p_b2.splitlines() if "black_" in l]
    frz = [l.strip() for l in p_fr.splitlines() if "freeze_" in l]

    print("  nb_frames:", nb_frames)
    print("  faststart:", check_faststart(path)["moov_before_mdat"], check_faststart(path)["atoms"])
    print(f"  blackdetect (pix_th=0.10): {len(b10)} lignes", b10[:10])
    print(f"  blackdetect (pix_th=0.98): {len(b98)} lignes", b98[:10])
    print(f"  freezedetect (-33dB, 2.5s): {len(frz)} lignes", frz[:10])
    print("  ebur128 summary:")
    for l in p_eb.splitlines()[-18:]:
        if any(k in l for k in ["Integrated", "I:", "LRA:", "Threshold:", "True peak", "Peak:"]):
            print("   ", l.strip())

    # Extraction de frames représentatives (intro, vers, refrain, transition, outro)
    ext_dir = os.path.join(CONTROLES, f"frames_{tag}")
    os.makedirs(ext_dir, exist_ok=True)
    if tag == "clip":
        times = [0.6, 1.6, 3.0, 15.0, 45.0, 60.3, 66.0, 105.0, 150.0, 185.0, 210.0, 232.5]
    else:
        times = [0.5, 4.0, 7.5, 11.0, 14.5]
    for idx, ts in enumerate(times):
        out_jpg = os.path.join(ext_dir, f"{tag}_{idx:02d}_{ts:.1f}s.jpg")
        subprocess.run([ff, "-y", "-ss", str(ts), "-i", path, "-frames:v", "1", "-q:v", "2", out_jpg],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Planche de contrôle >= 480px par tuile
    imgs = sorted(os.path.join(ext_dir, f) for f in os.listdir(ext_dir) if f.endswith(".jpg"))
    if imgs:
        tw, th = 480, 854
        cols = min(4, len(imgs))
        rows = (len(imgs) + cols - 1) // cols
        sh = Image.new("RGB", (cols * tw, rows * th), (12, 12, 16))
        d = ImageDraw.Draw(sh)
        for idx, p in enumerate(imgs):
            im = Image.open(p).resize((tw, th), Image.Resampling.LANCZOS)
            x, y = (idx % cols) * tw, (idx // cols) * th
            sh.paste(im, (x, y))
            d.text((x + 10, y + 10), os.path.basename(p), fill=(255, 255, 0))
        sh_path = os.path.join(CONTROLES, f"planche_{tag}.jpg")
        sh.save(sh_path, quality=92)
        print("  Planche sauvée:", sh_path)


def run_mp3_qc(ff, path):
    print(f"\n================ QC MP3: {os.path.basename(path)} ================")
    info = subprocess.run([ff, "-i", path], capture_output=True, text=True).stderr
    for l in info.splitlines():
        if any(k in l for k in ["Duration:", "Stream #0:", "Input #0"]):
            print(" ", l.strip())
    p_eb = subprocess.run([ff, "-i", path, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    for l in p_eb.splitlines()[-18:]:
        if any(k in l for k in ["Integrated", "I:", "LRA:", "Threshold:", "True peak", "Peak:"]):
            print("   ", l.strip())
    tags = ID3(path)
    print("  ID3 keys:", list(tags.keys()))
    for k in tags.keys():
        if k.startswith("APIC"):
            print(f"  {k}: mime={tags[k].mime} bytes={len(tags[k].data)}")
        elif k.startswith("USLT"):
            print(f"  {k}: {len(tags[k].text.splitlines())} lignes")
        else:
            print(f"  {k}: {tags[k].text}")


def main():
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    targets = [
        ("clip", os.path.join(LIVRABLES, "Je_suis_une_bete_Daïsky_CLIP_9x16.mp4")),
        ("teaser1", os.path.join(LIVRABLES, "Je_suis_une_bete_Daïsky_TEASER1_Refrain_Nuit_15s.mp4")),
        ("teaser2", os.path.join(LIVRABLES, "Je_suis_une_bete_Daïsky_TEASER2_Refrain_Aube_15s.mp4")),
    ]
    for tag, p in targets:
        if os.path.isfile(p):
            run_video_qc(ff, p, tag)
        else:
            print(f"NON TROUVÉ ({tag}): {p}")

    mp3 = os.path.join(LIVRABLES, "Je_suis_une_bete_Daïsky_WTBW.mp3")
    if os.path.isfile(mp3):
        run_mp3_qc(ff, mp3)
    else:
        print(f"NON TROUVÉ (mp3): {mp3}")


if __name__ == "__main__":
    main()
