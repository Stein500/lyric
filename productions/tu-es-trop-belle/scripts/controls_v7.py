#!/usr/bin/env python3
"""controls_v7.py — §11 : contrôles réels sur clip, teaser et MP3.

- Durée, dimensions, frames, cadence, codecs (ffmpeg -i / comptage décodé).
- blackdetect pix_th=0.10 ET 0.98 ; freezedetect seuil par défaut ET -70 dB +
  différence entre frames consécutives (§8 : ne pas conclure sans mesurer).
- ebur128 : LUFS, LRA, crête vraie pour chaque fichier audio/vidéo.
- Faststart : ordre des atomes du MP4.
- Rapport JSON CONTROLES.json ; distinction non mesuré / défaut / conforme.
"""
import json, os, re, struct, subprocess, sys
import numpy as np
from PIL import Image
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
FF = imageio_ffmpeg.get_ffmpeg_exe()

def run(args):
    return subprocess.run([FF] + args, capture_output=True, text=True).stderr

def parsed(path):
    info = run(["-hide_banner", "-i", path])
    dur = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", info)
    d = (int(dur.group(1)) * 3600 + int(dur.group(2)) * 60 + float(dur.group(3))) if dur else None
    fps = re.search(r"(\d+(?:\.\d+)?) fps", info)
    res = re.search(r"(\d{3,4})x(\d{3,4})", info)
    vcodec = re.search(r"Video: (\w+)", info)
    acodec = re.search(r"Audio: (\w+)", info)
    return {"duree": d, "fps": float(fps.group(1)) if fps else None,
            "dims": [int(res.group(1)), int(res.group(2))] if res else None,
            "video": vcodec.group(1) if vcodec else None,
            "audio": acodec.group(1) if acodec else None}

def frame_count(path):
    err = run(["-i", path, "-map", "0:v:0", "-f", "null", "-"])
    ms = re.findall(r"frame=\s*(\d+)", err)
    return int(ms[-1]) if ms else None

def blackdetect(path, th):
    err = run(["-i", path, "-vf", f"blackdetect=d=0.05:pic_th={th}", "-an", "-f", "null", "-"])
    return re.findall(r"black_start:\S+ black_end:\S+", err)

def freezedetect(path, n):
    err = run(["-i", path, "-vf", f"freezedetect=n={n}:d=2.5", "-an", "-f", "null", "-"])
    return re.findall(r"freeze_(?:start|duration):\S+", err)

def ebur128(path):
    err = run(["-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"])
    def last(pat):
        m = re.findall(pat, err)
        return float(m[-1]) if m else None
    out = {"lufs": last(r"I:\s*(-?\d+\.\d+)\s*LUFS"),
           "lra": last(r"LRA:\s*(-?\d+\.\d+)\s*LU"),
           "peak_dbfs": last(r"Peak:\s*(-?\d+\.\d+)")}
    err2 = run(["-hide_banner", "-i", path,
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    for k, pat in (("lufs_loudnorm", r'"input_i"\s*:\s*"(-?\d+\.\d+)"'),
                   ("true_peak_dbtp", r'"input_tp"\s*:\s*"(-?\d+\.\d+)"'),
                   ("lra_loudnorm", r'"input_lra"\s*:\s*"(-?\d+\.\d+)"')):
        m = re.search(pat, err2)
        out[k] = float(m.group(1)) if m else None
    return out

def atom_order(path):
    order, off = [], 0
    with open(path, "rb") as f:
        for _ in range(5):
            f.seek(off)
            hdr = f.read(8)
            if len(hdr) < 8:
                break
            sz = struct.unpack(">I", hdr[:4])[0]
            order.append(hdr[4:8].decode(errors="replace"))
            if sz <= 8:
                break
            off += sz
    return order

def frame_diff(path, t0, n=30):
    """Différence entre frames consécutives (échantillon) — §8 avant de conclure « gel »."""
    cmd = [FF, "-v", "error", "-ss", str(t0), "-i", path, "-frames:v", str(n),
           "-vf", "scale=96:54", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    p = subprocess.run(cmd, capture_output=True)
    buf = np.frombuffer(p.stdout, dtype=np.uint8)
    k = 96 * 54
    frames = [buf[i * k:(i + 1) * k].astype(np.float32) for i in range(len(buf) // k)]
    diffs = [float(np.abs(frames[i + 1] - frames[i]).mean()) for i in range(len(frames) - 1)]
    return {"frames": len(frames), "diff_min": min(diffs) if diffs else None,
            "diff_moy": round(float(np.mean(diffs)), 3) if diffs else None}

def control_video(path, label):
    r = {"label": label, "parse": parsed(path), "frames_decodees": frame_count(path)}
    r["blackdetect_010"] = blackdetect(path, 0.10)
    r["blackdetect_098"] = blackdetect(path, 0.98)
    r["freezedetect_defaut"] = freezedetect(path, -60)
    r["freezedetect_70dB"] = freezedetect(path, -70)
    r["diff_frames_extrait"] = frame_diff(path, 2.0, 30)
    r["diff_frames_fin"] = frame_diff(path, max(0, (r["parse"]["duree"] or 10) - 4), 30)
    r["ebur128"] = ebur128(path)
    r["atomes"] = atom_order(path)
    r["faststart"] = r["atomes"][:2] == ["ftyp", "moov"]
    return r

def control_mp3(path, label):
    return {"label": label, "parse": parsed(path), "ebur128": ebur128(path)}

def main():
    out = os.path.join(PROD, "CONTROLES.json")
    rep = {}
    args = sys.argv[1:]
    for a in args:
        name = os.path.basename(a)
        if name.endswith(".mp3"):
            rep[name] = control_mp3(a, name)
        else:
            rep[name] = control_video(a, name)
        print("==", name, "==")
        for k, v in rep[name].items():
            if k != "label":
                print("  ", k, ":", v)
    json.dump(rep, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("rapport:", out)

if __name__ == "__main__":
    main()
