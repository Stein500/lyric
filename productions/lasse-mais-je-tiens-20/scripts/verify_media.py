#!/usr/bin/env python3
"""Decode and measure final media deliverables; write an auditable JSON QA report."""
from __future__ import annotations
import json
import math
import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image
from mutagen.mp3 import MP3
from mutagen.id3 import ID3
import imageio_ffmpeg

PROD = Path(__file__).resolve().parents[1]


def ffmpeg() -> str:
    return shutil.which("ffmpeg") or imageio_ffmpeg.get_ffmpeg_exe()


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([ffmpeg(), "-hide_banner", *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False)


def duration_from(text: str) -> float | None:
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", text)
    if not m:
        return None
    h, minute, sec = m.groups()
    return int(h) * 3600 + int(minute) * 60 + float(sec)


def video_decode(path: Path) -> dict:
    proc = run(["-i", str(path), "-map", "0:v:0", "-f", "null", "-"])
    text = proc.stderr
    frame_values = re.findall(r"frame=\s*(\d+)", text)
    stream = next((line.strip() for line in text.splitlines() if "Video:" in line), "")
    resolution = re.search(r"(\d{3,5})x(\d{3,5})", stream)
    fps = re.search(r"(\d+(?:\.\d+)?)\s*fps", stream)
    return {
        "decode_exit_code": proc.returncode,
        "decoded_frames": int(frame_values[-1]) if frame_values else None,
        "container_duration_seconds": duration_from(text),
        "video_stream_summary": stream,
        "resolution_px": [int(resolution.group(1)), int(resolution.group(2))] if resolution else None,
        "fps": float(fps.group(1)) if fps else None,
    }


def audio_metrics(path: Path) -> dict:
    proc = run(["-nostats", "-i", str(path), "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"])
    text = proc.stderr
    summary = text.split("Summary:", 1)[-1] if "Summary:" in text else ""
    def value(pattern: str) -> float | None:
        m = re.search(pattern, summary)
        return float(m.group(1)) if m else None
    stream = next((line.strip() for line in text.splitlines() if "Audio:" in line), "")
    return {
        "decode_exit_code": proc.returncode,
        "audio_stream_summary": stream,
        "integrated_lufs": value(r"\bI:\s*(-?\d+(?:\.\d+)?)\s*LUFS"),
        "lra_lu": value(r"\bLRA:\s*(-?\d+(?:\.\d+)?)\s*LU"),
        "true_peak_dbfs": value(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS"),
    }


def artifact_checks(path: Path) -> dict:
    black = run(["-i", str(path), "-vf", "blackdetect=d=0.05:pix_th=0.10", "-an", "-f", "null", "-"])
    # NOTE: in FFmpeg, `pix_th` is the per-pixel blackness threshold (default 0.1), while
    # `pic_th` is the picture black-ratio threshold (default 0.98). `pix_th=0.98` therefore
    # flags almost every pixel and reports the whole video; it is kept only because the brief
    # asks for it, and the meaningful ratio test is `pic_th=0.98` below.
    black98 = run(["-i", str(path), "-vf", "blackdetect=d=0.05:pix_th=0.98", "-an", "-f", "null", "-"])
    blackratio = run(["-i", str(path), "-vf", "blackdetect=d=0.05:pic_th=0.98", "-an", "-f", "null", "-"])
    freeze = run(["-i", str(path), "-vf", "freezedetect=n=-70dB", "-an", "-f", "null", "-"])
    return {
        "blackdetect_pix_th_0.10": {
            "filter": "blackdetect=d=0.05:pix_th=0.10",
            "exit_code": black.returncode,
            "events": re.findall(r"black_start:[^\s]+\s+black_end:[^\s]+\s+black_duration:[^\s]+", black.stderr),
        },
        "blackdetect_pix_th_0.98": {
            "filter": "blackdetect=d=0.05:pix_th=0.98",
            "exit_code": black98.returncode,
            "events": re.findall(r"black_start:[^\s]+\s+black_end:[^\s]+\s+black_duration:[^\s]+", black98.stderr),
            "interpretation": "false_positive: pix_th is the per-pixel blackness threshold, so 0.98 counts nearly every pixel as black",
        },
        "blackdetect_pic_th_0.98": {
            "filter": "blackdetect=d=0.05:pic_th=0.98",
            "exit_code": blackratio.returncode,
            "events": re.findall(r"black_start:[^\s]+\s+black_end:[^\s]+\s+black_duration:[^\s]+", blackratio.stderr),
        },
        "freezedetect": {
            "filter": "freezedetect=n=-70dB",
            "exit_code": freeze.returncode,
            "events": re.findall(r"lavfi\.freezedetect\.[^:\s]+:\s*[^\s]+", freeze.stderr),
        },
    }


def mp4_atoms(path: Path) -> dict:
    data = path.read_bytes()
    pos = 0
    offsets = {}
    while pos + 8 <= len(data):
        size = int.from_bytes(data[pos:pos + 4], "big")
        kind = data[pos + 4:pos + 8].decode("ascii", "replace")
        header = 8
        if size == 1:
            if pos + 16 > len(data):
                break
            size = int.from_bytes(data[pos + 8:pos + 16], "big")
            header = 16
        offsets.setdefault(kind, pos)
        if size == 0 or size < header:
            break
        pos += size
    return {"top_level_atom_offsets": offsets, "moov_before_mdat": offsets.get("moov", 10**30) < offsets.get("mdat", -1)}


def main() -> int:
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    audio_matches = sorted(PROD.parents[1].glob(cfg["source_audio_pattern"]))
    if len(audio_matches) != 1:
        raise SystemExit("Source audio was not uniquely located from its configured motif")
    from render_video import ogg_opus_duration
    source_duration = ogg_opus_duration(audio_matches[0])

    clip = PROD / "livrables/clip-lasse-mais-je-tiens.mp4"
    teaser = PROD / "livrables/teaser-lasse-mais-je-tiens.mp4"
    mp3_path = PROD / "livrables/lasse-mais-je-tiens.mp3"
    videos = {}
    for key, path, expected in (("clip", clip, math.ceil((source_duration + 5.0) * 30)), ("teaser", teaser, 300)):
        if not path.is_file():
            raise SystemExit(f"Missing media deliverable: {path.name}")
        video = video_decode(path)
        video["audio_measurements"] = audio_metrics(path)
        video["visual_artifact_checks"] = artifact_checks(path)
        video["faststart"] = mp4_atoms(path)
        video["expected_frames"] = expected
        video["frame_count_matches"] = video["decoded_frames"] == expected
        videos[key] = video

    mp3 = MP3(mp3_path)
    tags = ID3(mp3_path)
    frames = sorted(tags.keys()) if tags else []
    mp3_qa = {
        "duration_seconds": round(float(mp3.info.length), 6),
        "bitrate_bps": int(mp3.info.bitrate),
        "sample_rate_hz": int(mp3.info.sample_rate),
        "channels": int(mp3.info.channels),
        "id3_frames": frames,
        "title": str(tags.get("TIT2", "")) if tags else "",
        "album": str(tags.get("TALB", "")) if tags else "",
        "artist_or_technical_credit_frames_present": any(k.startswith(("TPE1", "TPE2", "TPE3", "TPE4", "TCOM", "TEXT", "TSSE", "COMM")) for k in frames),
        "audio_measurements": audio_metrics(mp3_path),
    }

    covers = {}
    for key in ("cover-vertical.jpg", "cover-square.jpg"):
        path = PROD / "covers" / key
        with Image.open(path) as im:
            covers[key] = {"dimensions_px": list(im.size), "metadata_keys": sorted(im.info.keys()), "exif_entries": len(im.getexif())}

    report = {
        "source_audio_duration_seconds": round(source_duration, 9),
        "target_clip_duration_seconds": round(source_duration + 5.0, 9),
        "reencoding_declaration": "Source OGG/Opus was retained; video deliverables encode picture as H.264 and audio as AAC; MP3 is a 320 kb/s re-encode. No new audio was generated.",
        "videos": videos,
        "mp3": mp3_qa,
        "covers": covers,
        "passed": all(
            v["decode_exit_code"] == 0 and v["frame_count_matches"] and v["resolution_px"] == [1080, 1920] and v["fps"] == 30.0
            and v["audio_measurements"]["decode_exit_code"] == 0
            and all(v["audio_measurements"][key] is not None for key in ("integrated_lufs", "lra_lu", "true_peak_dbfs"))
            and not v["visual_artifact_checks"]["blackdetect_pix_th_0.10"]["events"]
            and not v["visual_artifact_checks"]["blackdetect_pic_th_0.98"]["events"]
            and not v["visual_artifact_checks"]["freezedetect"]["events"]
            and v["faststart"]["moov_before_mdat"]
            for v in videos.values()
        ) and all(mp3_qa["audio_measurements"][key] is not None for key in ("integrated_lufs", "lra_lu", "true_peak_dbfs"))
        and not mp3_qa["artist_or_technical_credit_frames_present"]
        and covers["cover-square.jpg"]["dimensions_px"] == [1080, 1080]
        and covers["cover-vertical.jpg"]["dimensions_px"] == [1080, 1350],
    }
    out = PROD / "livrables/media-qa.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"report": str(out.relative_to(PROD)), "passed": report["passed"], "clip_frames": videos["clip"]["decoded_frames"], "teaser_frames": videos["teaser"]["decoded_frames"], "mp3_duration_seconds": mp3_qa["duration_seconds"], "mp3_frames": frames}, ensure_ascii=False))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
