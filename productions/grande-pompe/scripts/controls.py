#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôles §11 sur les livrables : durée, images, cadence, codecs, noir, gel,
faststart, ebur128, teaser = 300 frames. Distingue non_mesuré / defaut / conforme.
Sortie : reports/controles.json (+ résumé console). Code 1 si défaut.
"""
import json, os, re, subprocess, sys, struct

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIV = os.path.join(ROOT, "livrables")
REPORTS = os.path.join(ROOT, "reports")


def sh(args):
    return subprocess.run(args, capture_output=True, text=True)


def info_video(path):
    r = sh([FF, "-hide_banner", "-i", path])
    txt = r.stderr
    out = {}
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", txt)
    if m:
        out["duree_s"] = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    for m in re.finditer(r"(\d{2,5})x(\d{2,5})", txt.split("Video:")[1].split("\n")[0] if "Video:" in txt else ""):
        w, h = int(m.group(1)), int(m.group(2))
        if 16 <= w <= 8000 and 16 <= h <= 8000:
            out["dimensions"] = [w, h]
            break
    m = re.search(r"Video: .*?, (\d+) fps", txt)
    if m:
        out["fps"] = int(m.group(1))
    m = re.search(r"Audio: (\w+)", txt)
    if m:
        out["audio_codec"] = m.group(1)
    # décompte réel des frames (décodage complet)
    r2 = sh([FF, "-hide_banner", "-i", path, "-f", "null", "-"])
    frames = None
    for line in r2.stderr.splitlines():
        if "frame=" in line:
            m = re.search(r"frame=\s*(\d+)", line)
            if m:
                frames = int(m.group(1))
    out["frames_decodees"] = frames
    return out


def faststart(path):
    """moov avant mdat ?"""
    data = open(path, "rb").read(8 * 1024 * 1024)
    i_moov = data.find(b"moov")
    i_mdat = data.find(b"mdat")
    if i_moov < 0 or i_mdat < 0:
        return None
    return i_moov < i_mdat


def blackdetect(path, pix_th):
    r = sh([FF, "-hide_banner", "-i", path,
            "-vf", "blackdetect=d=0.05:pix_th=%s" % pix_th, "-f", "null", "-"])
    hits = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)
    return hits


def freezedetect(path, n):
    r = sh([FF, "-hide_banner", "-i", path,
            "-vf", "freezedetect=n=%s:d=2" % n, "-f", "null", "-"])
    return re.findall(r"freeze_start:([\d.]+)", r.stderr)


def diff_max_frames(path, step=30):
    """Différence max entre deux frames consécutives (échantillonnée), gris 64x112."""
    cmd = [FF, "-hide_banner", "-i", path, "-vf",
           "select='not(mod(n\\,%d))',scale=64:112,format=gray" % step,
           "-fps_mode", "passthrough", "-f", "rawvideo", "-"]
    r = subprocess.run(cmd, capture_output=True)
    w, h = 64, 112
    sz = w * h
    data = r.stdout
    n = len(data) // sz
    mx, arg = 0.0, -1
    prev = None
    for i in range(n):
        fr = data[i * sz:(i + 1) * sz]
        if prev is not None:
            d = sum(abs(a - b) for a, b in zip(fr[::7], prev[::7])) / len(fr[::7])
            if d > mx:
                mx, arg = d, i * step
        prev = fr
    return round(mx, 3), arg, n


def ebur128(path):
    r = sh([FF, "-hide_banner", "-i", path, "-map", "0:a",
            "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
    txt = r.stderr
    out = {}
    m = re.findall(r"I:\s*(-?[\d.]+) LUFS", txt)
    if m:
        out["lufs_integre"] = float(m[-1])
    m = re.findall(r"LRA:\s*(-?[\d.]+) LU", txt)
    if m:
        out["lra"] = float(m[-1])
    m = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", txt)
    if m:
        out["peak_dbfs"] = float(m[-1])
    return out


def main():
    res = {"fichiers": {}, "defauts": 0}
    clip = os.path.join(LIV, "clip-grande-pompe.mp4")
    teaser = os.path.join(LIV, "teaser-grande-pompe.mp4")
    mp3 = os.path.join(LIV, "mp3-grande-pompe.mp3")

    if os.path.exists(clip):
        v = info_video(clip)
        v["faststart_moov_avant_mdat"] = faststart(clip)
        v["blackdetect_pix_th_0.10"] = blackdetect(clip, "0.10")
        v["blackdetect_pix_th_0.98"] = blackdetect(clip, "0.98")
        v["freezedetect_defaut"] = freezedetect(clip, "-60dB")
        v["freezedetect_-70dB"] = freezedetect(clip, "-70dB")
        v["diff_max_consecutives"] = diff_max_frames(clip)
        v["ebur128"] = ebur128(clip)
        v["conforme_dimensions"] = v.get("dimensions") == [1080, 1920]
        v["conforme_fps"] = v.get("fps") == 30
        res["fichiers"]["clip"] = v
        if not v["conforme_dimensions"] or not v["conforme_fps"]:
            res["defauts"] += 1

    if os.path.exists(teaser):
        v = info_video(teaser)
        v["faststart_moov_avant_mdat"] = faststart(teaser)
        v["frames_300_attendues"] = 300
        v["conforme_300_frames"] = v.get("frames_decodees") == 300
        v["blackdetect_pix_th_0.10"] = blackdetect(teaser, "0.10")
        v["ebur128"] = ebur128(teaser)
        res["fichiers"]["teaser"] = v
        if not v["conforme_300_frames"]:
            res["defauts"] += 1

    if os.path.exists(mp3):
        from mutagen.mp3 import MP3
        from mutagen.id3 import ID3
        a = MP3(mp3)
        t = ID3(mp3)
        v = {"duree_s": round(a.info.length, 3), "bitrate": a.info.bitrate,
             "sample_rate": a.info.sample_rate, "channels": a.info.channels,
             "frames_id3": sorted(getattr(f, "FrameID", "?") for f in t.values()),
             "ebur128": ebur128(mp3)}
        v["conforme_tags"] = v["frames_id3"] == sorted(
            ["APIC", "TALB", "TIT2", "TPE1"])
        res["fichiers"]["mp3"] = v
        if not v["conforme_tags"]:
            res["defauts"] += 1

    json.dump(res, open(os.path.join(REPORTS, "controles.json"), "w"),
              ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if res["defauts"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
