#!/usr/bin/env python3
"""Render the 9:16 clip/10 s teaser and clean tagged MP3 from the supplied master.

Scene stills are 4:5; Pillow performs only a uniform fit/crop. Lyric ends are
provisional because the source LRC supplies starts only and has not been heard.
A deterministic sparkle/wave layer animates behind the lyrics; the words stay sharp.
"""
from __future__ import annotations
import argparse
import json
import math
import random
import re
import shutil
import subprocess
import sys
import zlib
from pathlib import Path
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]
W, H, FPS = 1080, 1920, 30
INK_CREAM = (255, 243, 218)
INK_BLACK = (10, 8, 13)
INK_GOLD = (255, 197, 66)
HALO_DARK = (4, 4, 8)
HALO_LIGHT = (255, 250, 229)
FONT_PATH = PROD / "assets" / "fonts" / "PermanentMarker-Regular.woff"


def cfg_and_plan():
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    plan = json.loads((PROD / "scene_plan.json").read_text(encoding="utf-8"))
    verses = json.loads((PROD / "verses_map.json").read_text(encoding="utf-8"))
    return cfg, plan, verses


def only_match(pattern: str) -> Path:
    found = sorted(REPO.glob(pattern))
    if len(found) != 1:
        raise SystemExit(f"Expected one source matching configured motif; found {len(found)}")
    return found[0]


def ffmpeg_path() -> str:
    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def ogg_opus_duration(path: Path) -> float:
    data = path.read_bytes()
    pos, last_granule = 0, None
    while True:
        idx = data.find(b"OggS", pos)
        if idx < 0 or idx + 27 > len(data):
            break
        segments = data[idx + 26]
        table = data[idx + 27:idx + 27 + segments]
        end = idx + 27 + segments + sum(table)
        if end > len(data):
            break
        granule = int.from_bytes(data[idx + 6:idx + 14], "little")
        if granule != 0xFFFFFFFFFFFFFFFF:
            last_granule = granule
        pos = end
    head = data.find(b"OpusHead")
    if last_granule is None or head < 0:
        raise ValueError("Could not read Ogg Opus timing headers")
    preskip = int.from_bytes(data[head + 10:head + 12], "little")
    return (last_granule - preskip) / 48000.0


def qratio(fg, bg_luma: float) -> float:
    def luminance(rgb):
        vals = []
        for c in rgb:
            c = c / 255.0
            vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]
    bg = max(0.0, min(1.0, bg_luma / 255.0))
    a, b = sorted((luminance(fg), bg), reverse=True)
    return (a + 0.05) / (b + 0.05)


def wrap_words(text: str, font, tracking: float, limit: int = 740):
    """Greedy word wrap using the actual rotated-glyph mask width, not font advance."""
    words, lines, current = text.split(), [], ""
    def measured(value):
        return glyph_line(value, font, seed=0, tracking=int(tracking)).width
    for word in words:
        if measured(word) > limit - 8:
            return None
        candidate = word if not current else current + " " + word
        if measured(candidate) <= limit - 8:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines if len(lines) <= 2 else None


def glyph_line(text: str, font, seed: int, tracking: int = 2) -> Image.Image:
    size = font.size
    canvas = Image.new("L", (1400, size * 2 + 32), 0)
    rng = random.Random(seed)
    draw = ImageDraw.Draw(canvas)
    cursor = 0
    for idx, ch in enumerate(text):
        advance = font.getlength(ch)
        if ch == " ":
            cursor += int(max(advance, size * 0.24)) + tracking
            continue
        bbox = font.getbbox(ch)
        tw = max(1, bbox[2] - bbox[0] + 10)
        th = max(1, bbox[3] - bbox[1] + 10)
        tile = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(tile).text((5 - bbox[0], 5 - bbox[1]), ch, font=font, fill=255)
        bounds = tile.getbbox()
        if bounds:
            tile = tile.crop(bounds)
        angle = rng.uniform(-2.2, 2.2)
        rotated = tile.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        jitter_y = rng.randint(-3, 3)
        y = max(0, (canvas.height - rotated.height) // 2 + jitter_y)
        canvas.paste(rotated, (cursor, y), rotated)
        cursor += max(int(round(advance)), rotated.width) + tracking
    bounds = canvas.getbbox()
    return canvas.crop(bounds) if bounds else canvas.crop((0, 0, 1, 1))


@lru_cache(maxsize=256)
def text_layout(text: str):
    if not FONT_PATH.is_file():
        raise FileNotFoundError(f"Marker font missing: {FONT_PATH}")
    # 66 -> 56 -> 46 -> 40 px: two long source lines (verses 21 and 47) only fit at 40 px.
    for size in (66, 56, 46, 40):
        font = ImageFont.truetype(str(FONT_PATH), size)
        lines = wrap_words(text, font, tracking=2)
        if not lines:
            continue
        masks = [glyph_line(line, font, zlib.crc32(f"{text}|{i}|{size}".encode())) for i, line in enumerate(lines)]
        width = max(im.width for im in masks)
        if width <= 740 and all(im.width <= 740 for im in masks):
            return size, lines, masks, width
    raise ValueError(f"Lyric does not fit in two lines at 46 px / 740 px: {text!r}")


def make_full_mask(text: str, t: float, start: float, end: float, index: int):
    size, lines, line_masks, width = text_layout(text)
    pad_y = 8
    gap = max(2, int(size * 0.12))
    height = sum(m.height for m in line_masks) + gap * (len(line_masks) - 1) + 2 * pad_y
    mask = Image.new("L", (W, H), 0)
    total_y = height - 2 * pad_y
    sway_y = int(5 * math.sin((t - start) * 2 * math.pi / 3.4 + index))
    sway_x = int(8 * math.sin((t - start) * 2 * math.pi / 4.5 + index * 0.7))
    duration = max(0.01, end - start)
    progress = min(1.0, max(0.0, (t - start) / duration))
    scroll_px = int(240 * progress)
    base_y = int(1320 - total_y / 2 - scroll_px + sway_y)
    cursor_y = base_y
    for line_mask in line_masks:
        x = (W - line_mask.width) // 2 + sway_x
        mask.paste(line_mask, (x, cursor_y), line_mask)
        cursor_y += line_mask.height + gap
    fade_in = 0.12 * duration
    fade_out = 0.10 * duration
    opacity = min(1.0, max(0.0, (t - start) / max(0.01, fade_in)), max(0.0, (end - t) / max(0.01, fade_out)))
    if opacity < 1.0:
        mask = mask.point([int(v * opacity) for v in range(256)])
    return mask, {"font_px": size, "lines": lines, "width_px": width, "x_center": W // 2, "y_center": 1320 - scroll_px + sway_y, "scroll_px": scroll_px, "opacity": round(opacity, 4)}


def color_luminance(rgb):
    vals = []
    for c in rgb:
        c = c / 255.0
        vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]


def contrast_ratio_rgb(fg, bg):
    a, b = sorted((color_luminance(fg), color_luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def text_contrast_metrics(background: Image.Image, mask: Image.Image, ink, halo):
    gray = background.convert("L")
    hist = gray.histogram(mask=mask)
    total = sum(hist)
    if total <= 0:
        return None
    mean = sum(i * n for i, n in enumerate(hist)) / total
    cutoff = total * 0.25
    c = 0
    p25 = 0
    for p25, count in enumerate(hist):
        c += count
        if c >= cutoff:
            break
    return {
        "background_luminance_mean_under_glyphs": round(mean, 2),
        "background_luminance_p25_under_glyphs": int(p25),
        "ink": "cream" if ink == INK_CREAM else "black" if ink == INK_BLACK else "gold",
        "halo": "light" if halo == HALO_LIGHT else "dark",
        "ink_halo_contrast_ratio": round(contrast_ratio_rgb(ink, halo), 2),
        "glyph_background_contrast_p25": round(qratio(ink, p25), 2),
    }


def composite_text(frame: Image.Image, mask: Image.Image, metrics_sink: dict, verse_idx: int, layout_meta: dict):
    hist = frame.convert("L").histogram(mask=mask)
    total = sum(hist)
    mean = (sum(i * n for i, n in enumerate(hist)) / total) if total else 0
    ink = INK_CREAM if mean < 92 else INK_BLACK if mean > 150 else INK_GOLD
    halo = HALO_LIGHT if ink == INK_BLACK else HALO_DARK
    metrics = text_contrast_metrics(frame, mask, ink, halo) or {}
    metrics.update(layout_meta)
    metrics_sink.setdefault(str(verse_idx), metrics)
    halo_mask = mask.filter(ImageFilter.GaussianBlur(4))
    halo_layer = Image.new("RGBA", (W, H), (*halo, 0))
    halo_layer.putalpha(halo_mask)
    result = Image.alpha_composite(frame.convert("RGBA"), halo_layer)
    fill_layer = Image.new("RGBA", (W, H), (*ink, 0))
    fill_layer.putalpha(mask)
    result = Image.alpha_composite(result, fill_layer)
    return result.convert("RGB")


def credit_window(t: float, verses: list[dict], duration: float) -> bool:
    first_lyric = next((float(row["debut_source"]) for row in verses if not row.get("masque") and row.get("texte_affiche")), None)
    first_credit = next((float(row["debut_source"]) for row in verses if row.get("masque") == "credit_technique"), None)
    if first_credit is not None and first_lyric is not None and first_credit <= first_lyric and 0 <= t < first_lyric:
        return True
    for i, row in enumerate(verses):
        if row.get("masque") != "credit_technique":
            continue
        start = float(row["debut_source"])
        end = duration + 5.0
        for nxt in verses[i + 1:]:
            if nxt.get("masque") != "credit_technique":
                end = float(nxt["debut_source"])
                break
        if start <= t < end:
            return True
    return False


def active_lyric(t: float, verses: list[dict]):
    for i, row in enumerate(verses):
        text = row.get("texte_affiche")
        if not text or row.get("masque"):
            continue
        start = float(row["debut_source"])
        next_start = math.inf
        for nxt in verses[i + 1:]:
            next_start = float(nxt["debut_source"])
            break
        display_duration = max(2.2, 0.30 * len(text.split()))
        end = min(next_start, start + display_duration)
        if start <= t < end:
            return i, row, start, end
    return None


def render_background(scene, t: float, cache: dict) -> Image.Image:
    sid = int(scene["id"])
    image = cache[sid]
    start, end = float(scene["from"]), float(scene["to"])
    progress = min(1.0, max(0.0, (t - start) / max(0.01, end - start)))
    smooth = progress * progress * (3 - 2 * progress)
    trajectory = sid % 4
    if trajectory == 0:
        pan = 0.38 + 0.24 * smooth
    elif trajectory == 1:
        pan = 0.62 - 0.24 * smooth
    elif trajectory == 2:
        pan = 0.45 + 0.10 * smooth
    else:
        pan = 0.55 - 0.10 * smooth
    max_x = max(0, image.width - W)
    left = int(max_x * pan)
    return image.crop((left, 0, left + W, H))


def make_sparkle_variants():
    """Deterministic low-alpha ember/cyan sparkles for the lower two-thirds (never on the face)."""
    variants = []
    for k, alpha in enumerate((70, 110, 150, 110)):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        rng = random.Random(7001 + k)
        for _ in range(80):
            x = rng.randrange(30, W - 30)
            y = rng.randrange(640, H - 220)
            r = rng.choice((1, 1, 2, 2, 3))
            col = rng.choice(((255, 197, 66), (77, 210, 255), (255, 243, 218)))
            a = int(rng.uniform(0.45, 1.0) * alpha)
            draw.ellipse((x - r, y - r, x + r, y + r), fill=(*col, a))
        variants.append(layer)
    return variants


def make_wave_variants():
    """Two slow translucent wave bands low in the frame, behind the lyrics."""
    width = W + 120
    base = Image.new("RGBA", (width, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(base)
    for x in range(width):
        y_top = 1430 + int(16 * math.sin(x / 95.0))
        draw.line((x, y_top, x, H), fill=(77, 210, 255, 22))
        y_top2 = 1500 + int(20 * math.sin(x / 130.0 + 1.1))
        draw.line((x, y_top2, x, H), fill=(255, 197, 66, 18))
    variants = []
    for dx in (0, 30, 60, 30):
        variants.append(base.crop((dx, 0, dx + W, H)))
    return variants


def add_badge(frame: Image.Image, t: float, hidden: bool):
    # Artist attribution is intentionally omitted until confirmed; only the authorized WTBW signature remains.
    if hidden:
        return frame
    font = ImageFont.truetype(str(FONT_PATH), 32)
    label = "WTBW"
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    x = 88
    y = 158
    alpha = int(255 * 0.70)
    draw.text((x, y), label, font=font, fill=(255, 237, 204, alpha), stroke_width=1, stroke_fill=(4, 4, 8, alpha))
    return Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")


def add_progress(frame: Image.Image, progress: float):
    """A slim, text-free ember progress rule in the bottom safe zone."""
    progress = min(1.0, max(0.0, progress))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    x0, x1, y = 92, W - 92, H - 76
    draw.rounded_rectangle((x0 - 8, y - 10, x1 + 8, y + 10), radius=8, fill=(5, 4, 8, 150))
    draw.line((x0, y, x1, y), fill=(115, 76, 38, 220), width=4)
    x = x0 + int((x1 - x0) * progress)
    if x > x0:
        draw.line((x0, y, x, y), fill=(*INK_GOLD, 255), width=4)
    draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(*INK_CREAM, 255), outline=(*INK_GOLD, 255), width=2)
    return Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")


def final_card(frame: Image.Image, cfg: dict):
    # Artist attribution is omitted until confirmed. Keep the WTBW sign-off and exact title only.
    base = frame.convert("RGBA")
    scrim = Image.new("RGBA", (W, H), (4, 4, 8, 0))
    draw = ImageDraw.Draw(scrim)
    draw.rectangle((0, 0, W, H), fill=(4, 4, 8, 92))
    base = Image.alpha_composite(base, scrim)
    draw = ImageDraw.Draw(base)
    bell = (*INK_GOLD, 255)
    cx, top = W // 2, 922
    draw.arc((cx - 20, top, cx + 20, top + 40), 180, 360, fill=bell, width=4)
    draw.line((cx - 20, top + 20, cx - 27, top + 46, cx + 27, top + 46, cx + 20, top + 20), fill=bell, width=4, joint="curve")
    draw.line((cx - 27, top + 46, cx + 27, top + 46), fill=bell, width=4)
    draw.ellipse((cx - 5, top + 49, cx + 5, top + 59), fill=bell)
    title_font = ImageFont.truetype(str(FONT_PATH), 54)
    card_font = ImageFont.truetype(str(FONT_PATH), 58)
    for text, y, font in (("MERCI · WTBW", 1010, card_font), (cfg["title"], 1140, title_font)):
        box = draw.textbbox((0, 0), text, font=font, stroke_width=1)
        x = (W - (box[2] - box[0])) // 2
        draw.text((x, y), text, font=font, fill=(*INK_CREAM, 255), stroke_width=2, stroke_fill=(*HALO_DARK, 255))
    return base.convert("RGB")


def source_scene(t: float, scenes: list[dict]):
    for scene in scenes:
        if float(scene["from"]) <= t < float(scene["to"]):
            return scene
    return scenes[-1]


def mux_audio(video_path: Path, audio_path: Path, output: Path, duration: float | None = None):
    cmd = [ffmpeg_path(), "-y", "-hide_banner", "-i", str(video_path), "-i", str(audio_path),
           "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy",
           "-map_metadata", "-1", "-movflags", "+faststart",
           "-metadata", "title=", "-metadata", "artist=", "-metadata", "album=",
           "-metadata", "comment=", "-metadata", "encoder=",
           "-metadata:s:v:0", "handler_name=", "-metadata:s:a:0", "handler_name="]
    if duration is not None:
        cmd += ["-t", f"{duration:.6f}"]
    cmd.append(str(output))
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def export_mp3(cfg: dict, source: Path):
    cover = PROD / "covers" / "cover-square.jpg"
    out = PROD / "livrables" / "nes-pour-briller.mp3"
    if not cover.is_file():
        raise SystemExit("Square AI cover not present; MP3 export is waiting for it")
    with Image.open(cover) as im:
        if im.width != im.height:
            raise SystemExit("Square cover is not 1:1; regenerate it, do not patch it")
    out.parent.mkdir(parents=True, exist_ok=True)
    temp = PROD / "work" / "audio-clean.mp3"
    temp.parent.mkdir(parents=True, exist_ok=True)
    cmd = [ffmpeg_path(), "-y", "-hide_banner", "-i", str(source), "-map", "0:a:0", "-map_metadata", "-1", "-vn",
           "-ar", "48000", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "320k", "-id3v2_version", "4", "-write_id3v1", "0", str(temp)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    from mutagen.mp3 import MP3
    from mutagen.id3 import ID3, TIT2, TALB, APIC
    MP3(temp).delete()
    tags = ID3()
    tags.add(TIT2(encoding=3, text=[cfg["title"]]))
    if cfg.get("artist") and cfg.get("artist_status") == "confirmed":
        from mutagen.id3 import TPE1
        tags.add(TPE1(encoding=3, text=[cfg["artist"]]))
    tags.add(TALB(encoding=3, text=[cfg["title"]]))
    tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=cover.read_bytes()))
    tags.save(temp, v2_version=4)
    temp.replace(out)
    return out


def render(mode: str, output: Path | None):
    cfg, plan, verses = cfg_and_plan()
    source = only_match(cfg["source_audio_pattern"])
    duration = ogg_opus_duration(source)
    if mode == "mp3":
        print(f"MP3: {export_mp3(cfg, source)}")
        return
    teaser_start = float(cfg["teaser"]["source_start"])
    local_duration = 10.0 if mode == "teaser" else duration + 5.0
    frame_count = 300 if mode == "teaser" else math.ceil(local_duration * FPS)
    scene_list = plan["scenes"]
    time_offset = teaser_start if mode == "teaser" else 0.0
    if mode == "teaser":
        scene_list = [s for s in scene_list if float(s["from"]) < teaser_start + 10 and float(s["to"]) > teaser_start]
    cache = {}
    for scene in scene_list:
        p = PROD / scene["image"]
        if not p.is_file():
            raise SystemExit(f"Missing requested scene: {scene['image']}")
        with Image.open(p) as im:
            if im.width * 5 != im.height * 4:
                raise SystemExit(f"Scene is not exact 4:5: {scene['image']} ({im.width}x{im.height})")
            cache[int(scene["id"])] = ImageOps.fit(im.convert("RGB"), (1536, 1920), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    sparkles = make_sparkle_variants()
    waves = make_wave_variants()
    work = PROD / "work"
    work.mkdir(parents=True, exist_ok=True)
    temp_video = work / f"{mode}-video-only.mp4"
    temp_audio = work / f"{mode}-audio.m4a"
    output = output or (PROD / "livrables" / ("clip-nes-pour-briller.mp4" if mode == "clip" else "teaser-nes-pour-briller.mp4"))
    output.parent.mkdir(parents=True, exist_ok=True)

    cmd_video = [ffmpeg_path(), "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:0", "-an", "-c:v", "libx264", "-preset", "veryfast",
                 "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), "-color_primaries", "bt709", "-color_trc", "bt709",
                 "-colorspace", "bt709", "-movflags", "+faststart", "-map_metadata", "-1", str(temp_video)]
    proc = subprocess.Popen(cmd_video, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    metrics: dict[str, dict] = {}
    prev_scene = None
    for frame_no in range(frame_count):
        local_t = frame_no / FPS
        src_t = local_t + time_offset
        phase = int((src_t * 2.0) % 4)
        if mode == "clip" and src_t >= duration:
            scene = dict(plan["scenes"][-1])
            scene["from"] = duration
            scene["to"] = duration + 5.0
            frame = render_background(scene, src_t, cache)
            frame = Image.alpha_composite(frame.convert("RGBA"), waves[phase]).convert("RGB")
            frame = final_card(frame, cfg)
        else:
            scene = source_scene(src_t, scene_list)
            frame = render_background(scene, src_t, cache)
            frame = Image.alpha_composite(frame.convert("RGBA"), sparkles[phase]).convert("RGB")
            frame = Image.alpha_composite(frame.convert("RGBA"), waves[phase]).convert("RGB")
            if prev_scene is not None and scene["id"] != prev_scene["id"] and local_t - (float(scene["from"]) - time_offset) < 0.35:
                old = render_background(prev_scene, float(prev_scene["to"]) - 0.01, cache)
                alpha = min(1.0, max(0.0, (local_t - (float(scene["from"]) - time_offset)) / 0.35))
                frame = Image.blend(old, frame, alpha)
            hidden = credit_window(src_t, verses, duration)
            frame = add_badge(frame, src_t, hidden)
            active = active_lyric(src_t, verses)
            if active and not hidden:
                idx, row, start, end = active
                mask, layout_meta = make_full_mask(row["texte_affiche"], src_t, start, end, idx)
                frame = composite_text(frame, mask, metrics, idx + 1, layout_meta)
            prev_scene = scene
        frame = add_progress(frame, local_t / local_duration)
        if proc.stdin is None:
            raise RuntimeError("FFmpeg stdin was not created")
        proc.stdin.write(frame.convert("RGB").tobytes())
        if frame_no % 300 == 0:
            print(f"{mode}: {frame_no}/{frame_count} frames", flush=True)
    if proc.stdin:
        proc.stdin.close()
    stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    code = proc.wait()
    if code:
        raise RuntimeError(f"Video encoder failed ({code}): {stderr[-4000:]}")

    if mode == "teaser":
        cmd_audio = [ffmpeg_path(), "-y", "-hide_banner", "-ss", f"{teaser_start:.3f}", "-i", str(source), "-map", "0:a:0", "-map_metadata", "-1", "-t", "10.000",
                     "-vn", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(temp_audio)]
    else:
        cmd_audio = [ffmpeg_path(), "-y", "-hide_banner", "-i", str(source), "-map", "0:a:0", "-map_metadata", "-1", "-vn", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(temp_audio)]
    subprocess.run(cmd_audio, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    mux_audio(temp_video, temp_audio, output, 10.0 if mode == "teaser" else None)

    typo_path = PROD / "livrables" / "typography-contrast.json"
    typo_path.write_text(json.dumps({
        "timing_status": "provisional; source ends not listened to",
        "entries": metrics,
        "max_width_px": max((m.get("width_px", 0) for m in metrics.values()), default=0),
        "width_limit_px": 740,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"rendered={output} frames={frame_count} duration_video={frame_count/FPS:.6f}s audio_source={duration:.6f}s")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("clip", "teaser", "mp3"), required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    render(args.mode, args.output)


if __name__ == "__main__":
    main()
