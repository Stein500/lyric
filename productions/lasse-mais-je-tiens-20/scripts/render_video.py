#!/usr/bin/env python3
"""Render the 9:16 clip/10 s teaser and clean tagged MP3 from the supplied master.

Child scenes are 4:5; Pillow performs only a uniform fit/crop. Lyric ends are
provisional because the source LRC supplies starts only and has not been heard.
Lyrics are about 2x the usual size (Caveat 700, base ~132 px) with a thick opaque
halo so the words never blend into the background colours.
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
FONT_PATH = PROD / "assets" / "fonts" / "Caveat-700.ttf"
SIZE_GAIN = 2.0
BASE_SIZE = int(66 * SIZE_GAIN)          # 132 px
SIZE_LADDER = (132, 116, 100, 86, 74, 64, 56, 48)
MAX_LINES = 5
WIDTH_LIMIT = 740
BLOCK_CENTER_Y = 1120
BLOCK_MAX_HEIGHT = 760


def cfg_and_plan():
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    plan = json.loads((PROD / "scene_plan.json").read_text(encoding="utf-8"))
    raw = json.loads((PROD / "verses_map.json").read_text(encoding="utf-8"))
    verses = raw["rows"] if isinstance(raw, dict) else raw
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


def luminance(rgb):
    vals = []
    for c in rgb:
        c = c / 255.0
        vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]


def contrast_rgb(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def qratio(fg, bg_luma: float) -> float:
    bg = max(0.0, min(1.0, bg_luma / 255.0))
    a, b = sorted((luminance(fg), bg), reverse=True)
    return (a + 0.05) / (b + 0.05)


def wrap_vers(text: str, font, limit: int, max_lines: int = MAX_LINES):
    """Greedy wrap on the real rotated-glyph width, natural advances, no holes."""
    words, lines, current = text.split(), [], ""
    def measured(value):
        return glyph_line(value, font, seed=0).width
    for word in words:
        if measured(word) > limit:
            return None
        candidate = word if not current else current + " " + word
        if measured(candidate) <= limit:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
            if len(lines) >= max_lines:
                return None
    if current:
        lines.append(current)
    return lines if 1 <= len(lines) <= max_lines else None


def glyph_line(text: str, font, seed: int) -> Image.Image:
    """Deterministic gestural line: rotation +-6 deg (capitals x0.45), scale 0.94-1.06,
    bounded jitter, natural font advances (never a hole inside a word)."""
    size = font.size
    canvas = Image.new("L", (2200, size * 2 + 80), 0)
    rng = random.Random(seed)
    draw = ImageDraw.Draw(canvas)
    cursor = 0
    for ch in text:
        advance = font.getlength(ch)
        if ch == " ":
            cursor += int(max(advance, size * 0.22))
            continue
        bbox = font.getbbox(ch)
        tw = max(1, bbox[2] - bbox[0] + 12)
        th = max(1, bbox[3] - bbox[1] + 12)
        tile = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(tile).text((6 - bbox[0], 6 - bbox[1]), ch, font=font, fill=255)
        bounds = tile.getbbox()
        if bounds:
            tile = tile.crop(bounds)
        scale = rng.uniform(0.94, 1.06)
        angle = rng.uniform(-6.0, 6.0)
        if ch.isupper():
            angle *= 0.45
        rotated = tile.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        if scale != 1.0:
            rotated = rotated.resize((max(1, int(rotated.width * scale)), max(1, int(rotated.height * scale))), Image.Resampling.BICUBIC)
        jitter_y = rng.randint(-max(2, int(size * 0.04)), max(2, int(size * 0.04)))
        y = max(0, (canvas.height - rotated.height) // 2 + jitter_y)
        canvas.paste(rotated, (cursor, y), rotated)
        cursor += max(int(round(advance)), rotated.width)
    bounds = canvas.getbbox()
    return canvas.crop(bounds) if bounds else canvas.crop((0, 0, 1, 1))


@lru_cache(maxsize=256)
def text_layout(text: str):
    if not FONT_PATH.is_file():
        raise FileNotFoundError(f"Font missing: {FONT_PATH}")
    for size in SIZE_LADDER:
        font = ImageFont.truetype(str(FONT_PATH), size)
        lim = (WIDTH_LIMIT - 28 * size / 66.0) / 1.06
        lines = wrap_vers(text, font, lim)
        if not lines:
            continue
        masks = [glyph_line(line, font, zlib.crc32(f"{text}|{i}|{size}".encode())) for i, line in enumerate(lines)]
        width = max(im.width for im in masks)
        gap = max(3, int(size * 0.14))
        height = sum(m.height for m in masks) + gap * (len(masks) - 1)
        if width <= WIDTH_LIMIT and height <= BLOCK_MAX_HEIGHT:
            return size, lines, masks, width, height
    raise ValueError(f"Lyric does not fit: {text!r}")


def make_full_mask(text: str, t: float, start: float, end: float, index: int):
    size, lines, line_masks, width, height = text_layout(text)
    pad_y = max(6, int(size * 0.10))
    gap = max(3, int(size * 0.14))
    mask = Image.new("L", (W, H), 0)
    sway_y = int(6 * math.sin((t - start) * 2 * math.pi / 3.4 + index))
    sway_x = int(9 * math.sin((t - start) * 2 * math.pi / 4.5 + index * 0.7))
    duration = max(0.01, end - start)
    progress = min(1.0, max(0.0, (t - start) / duration))
    scroll_px = int(110 * progress)
    base_y = int(BLOCK_CENTER_Y - height / 2 - scroll_px + sway_y)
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
    return mask, {"font_px": size, "lines": lines, "width_px": width, "height_px": height,
                  "x_center": W // 2, "y_center": BLOCK_CENTER_Y - scroll_px + sway_y,
                  "scroll_px": scroll_px, "opacity": round(opacity, 4)}


def background_stats(frame: Image.Image, mask: Image.Image):
    gray = frame.convert("L")
    hist = gray.histogram(mask=mask)
    total = sum(hist)
    if total <= 0:
        return None
    def percentile(p: float) -> int:
        cutoff = total * p
        c = 0
        for value, count in enumerate(hist):
            c += count
            if c >= cutoff:
                return value
        return 255
    mean = sum(i * n for i, n in enumerate(hist)) / total
    return {"mean": round(mean, 2), "p10": percentile(0.10), "p25": percentile(0.25),
            "p50": percentile(0.50), "p75": percentile(0.75), "p90": percentile(0.90)}


def choose_ink_halo(stats: dict):
    """Pick the ink/halo pair whose halo contrasts best with the background extremes."""
    candidates = [
        ("cream", INK_CREAM, HALO_DARK),
        ("black", INK_BLACK, HALO_LIGHT),
        ("gold", INK_GOLD, HALO_DARK),
    ]
    lo, hi = stats["p10"], stats["p90"]
    best = None
    for name, ink, halo in candidates:
        halo_lo = contrast_rgb(halo, (lo, lo, lo))
        halo_hi = contrast_rgb(halo, (hi, hi, hi))
        ink_bg_lo = contrast_rgb(ink, (lo, lo, lo))
        ink_bg_hi = contrast_rgb(ink, (hi, hi, hi))
        ink_halo = contrast_rgb(ink, halo)
        # The halo is the opposite of the ink, so at every background extreme at least
        # one of the two separates: the usable separation is max(ink, halo) vs background.
        sep_lo = max(ink_bg_lo, halo_lo)
        sep_hi = max(ink_bg_hi, halo_hi)
        sep_min = min(sep_lo, sep_hi)
        score = sep_min + 0.2 * ink_halo
        if best is None or score > best[0]:
            best = (score, name, ink, halo, sep_min, sep_lo, sep_hi, ink_halo, halo_lo, halo_hi, ink_bg_lo, ink_bg_hi)
    return {"score": round(best[0], 2), "ink_name": best[1], "ink": best[2], "halo": best[3],
            "separation_contrast_min": round(best[4], 2),
            "separation_contrast_lo": round(best[5], 2), "separation_contrast_hi": round(best[6], 2),
            "ink_halo_contrast": round(best[7], 2),
            "halo_bg_contrast_lo": round(best[8], 2), "halo_bg_contrast_hi": round(best[9], 2),
            "ink_bg_contrast_lo": round(best[10], 2), "ink_bg_contrast_hi": round(best[11], 2)}


def composite_text(frame: Image.Image, mask: Image.Image, metrics_sink: dict, verse_idx: int, layout_meta: dict):
    stats = background_stats(frame, mask)
    if stats is None:
        return frame
    choice = choose_ink_halo(stats)
    ink, halo = choice["ink"], choice["halo"]
    size = layout_meta["font_px"]
    metrics = {
        "background_luminance_mean_under_glyphs": stats["mean"],
        "background_luminance_p10_under_glyphs": stats["p10"],
        "background_luminance_p25_under_glyphs": stats["p25"],
        "background_luminance_p90_under_glyphs": stats["p90"],
        "ink": choice["ink_name"],
        "halo": "light" if halo == HALO_LIGHT else "dark",
        "ink_halo_contrast_ratio": choice["ink_halo_contrast"],
        "separation_contrast_min": choice["separation_contrast_min"],
        "separation_contrast_lo": choice["separation_contrast_lo"],
        "separation_contrast_hi": choice["separation_contrast_hi"],
        "halo_background_contrast_lo": choice["halo_bg_contrast_lo"],
        "halo_background_contrast_hi": choice["halo_bg_contrast_hi"],
        "ink_background_contrast_lo": choice["ink_bg_contrast_lo"],
        "ink_background_contrast_hi": choice["ink_bg_contrast_hi"],
        "glyph_background_contrast_p25": round(qratio(ink, stats["p25"]), 2),
    }
    metrics.update(layout_meta)
    metrics_sink.setdefault(str(verse_idx), metrics)
    # Thick, nearly opaque halo: dilate + heavy blur, then a hard threshold. The outline is
    # solid so the words never blend into similarly coloured background areas. The filter
    # runs on the tight glyph bbox (not the full frame) to keep the render fast.
    radius = max(14, int(size * 0.24))
    box = mask.getbbox()
    if box is None:
        return frame
    pad = radius + 20
    x0, y0 = max(0, box[0] - pad), max(0, box[1] - pad)
    x1, y1 = min(W, box[2] + pad), min(H, box[3] + pad)
    crop = mask.crop((x0, y0, x1, y1))
    crop = crop.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(radius))
    crop = crop.point(lambda v: 255 if v > 12 else 0)
    halo_mask = Image.new("L", (W, H), 0)
    halo_mask.paste(crop, (x0, y0))
    halo_layer = Image.new("RGBA", (W, H), (*halo, 255))
    halo_layer.putalpha(halo_mask)
    result = Image.alpha_composite(frame.convert("RGBA"), halo_layer)
    fill_layer = Image.new("RGBA", (W, H), (*ink, 255))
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
        display_duration = max(2.4, 0.34 * len(text.split()))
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
    variants = []
    for k, alpha in enumerate((60, 95, 130, 95)):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        rng = random.Random(8101 + k)
        for _ in range(70):
            x = rng.randrange(30, W - 30)
            y = rng.randrange(600, H - 200)
            r = rng.choice((1, 1, 2, 2, 3))
            col = rng.choice(((255, 197, 66), (120, 200, 255), (255, 243, 218)))
            a = int(rng.uniform(0.4, 1.0) * alpha)
            draw.ellipse((x - r, y - r, x + r, y + r), fill=(*col, a))
        variants.append(layer)
    return variants


def make_wave_variants():
    width = W + 120
    base = Image.new("RGBA", (width, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(base)
    for x in range(width):
        y_top = 1470 + int(16 * math.sin(x / 95.0))
        draw.line((x, y_top, x, H), fill=(120, 200, 255, 20))
        y_top2 = 1530 + int(20 * math.sin(x / 130.0 + 1.1))
        draw.line((x, y_top2, x, H), fill=(255, 197, 66, 16))
    return [base.crop((dx, 0, dx + W, H)) for dx in (0, 30, 60, 30)]


def make_badge_masks(cfg: dict, size: int = 48):
    """Badge labels drawn with the SAME gestural writer as the lyrics."""
    labels = ["WTBW"]
    if cfg.get("artist") and cfg.get("artist_status") == "confirmed":
        labels.append(cfg["artist"])
    else:
        labels.append(cfg["title"])
    masks = []
    for label in labels:
        font = ImageFont.truetype(str(FONT_PATH), size)
        masks.append(glyph_line(label, font, zlib.crc32(f"badge|{label}|{size}".encode())))
    return masks


def add_badge(frame: Image.Image, t: float, hidden: bool, badge_masks):
    """Animated badge: same Caveat writer, same bounded chaos, crossfading alternation."""
    if hidden or not badge_masks:
        return frame
    count = len(badge_masks)
    period, fade_s = 4.0, 0.7
    local = t % (period * count)
    idx = int(local // period)
    frac = (local % period) / period
    nxt = (idx + 1) % count
    fade_frac = fade_s / period
    alpha_a, alpha_b = 1.0, 0.0
    if frac > 1 - fade_frac:
        k = (frac - (1 - fade_frac)) / fade_frac
        alpha_a, alpha_b = 1 - k, k
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for mask, alpha in ((badge_masks[idx], alpha_a), (badge_masks[nxt], alpha_b)):
        if alpha <= 0.02:
            continue
        m = mask
        angle = 2.6 * math.sin(t * 2 * math.pi / 5.0)
        scale = 1.0 + 0.035 * math.sin(t * 2 * math.pi / 3.6 + 0.8)
        if abs(angle) > 0.05:
            m = m.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        if abs(scale - 1.0) > 0.001:
            m = m.resize((max(1, int(m.width * scale)), max(1, int(m.height * scale))), Image.Resampling.BICUBIC)
        x = 84 + int(4 * math.sin(t * 2 * math.pi / 6.3))
        y = 156 + int(3 * math.sin(t * 2 * math.pi / 4.1))
        op = int(255 * 0.78 * alpha)
        if op <= 0:
            continue
        halo = m.filter(ImageFilter.MaxFilter(5)).point(lambda v: op if v > 40 else 0)
        layer.paste(HALO_DARK, (x, y), halo)
        layer.paste((255, 237, 204), (x, y), m.point(lambda v: op if v > 60 else 0))
    return Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")


def add_progress(frame: Image.Image, progress: float):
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
    base = frame.convert("RGBA")
    scrim = Image.new("RGBA", (W, H), (4, 4, 8, 0))
    draw = ImageDraw.Draw(scrim)
    draw.rectangle((0, 0, W, H), fill=(4, 4, 8, 100))
    base = Image.alpha_composite(base, scrim)
    draw = ImageDraw.Draw(base)
    bell = (*INK_GOLD, 255)
    cx, top = W // 2, 880
    draw.arc((cx - 22, top, cx + 22, top + 44), 180, 360, fill=bell, width=5)
    draw.line((cx - 22, top + 22, cx - 30, top + 50, cx + 30, top + 50, cx + 22, top + 22), fill=bell, width=5, joint="curve")
    draw.line((cx - 30, top + 50, cx + 30, top + 50), fill=bell, width=5)
    draw.ellipse((cx - 6, top + 53, cx + 6, top + 65), fill=bell)
    title_font = ImageFont.truetype(str(FONT_PATH), 68)
    card_font = ImageFont.truetype(str(FONT_PATH), 72)
    for text, y, font in (("MERCI · WTBW", 990, card_font), (cfg["title"], 1140, title_font)):
        box = draw.textbbox((0, 0), text, font=font, stroke_width=1)
        x = (W - (box[2] - box[0])) // 2
        draw.text((x, y), text, font=font, fill=(*INK_CREAM, 255), stroke_width=3, stroke_fill=(*HALO_DARK, 255))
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
    out = PROD / "livrables" / "lasse-mais-je-tiens.mp3"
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
    badge_masks = make_badge_masks(cfg)
    work = PROD / "work"
    work.mkdir(parents=True, exist_ok=True)
    temp_video = work / f"{mode}-video-only.mp4"
    temp_audio = work / f"{mode}-audio.m4a"
    output = output or (PROD / "livrables" / ("clip-lasse-mais-je-tiens.mp4" if mode == "clip" else "teaser-lasse-mais-je-tiens.mp4"))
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
            frame = add_badge(frame, src_t, hidden, badge_masks)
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
        "width_limit_px": WIDTH_LIMIT,
        "max_lines": MAX_LINES,
        "size_gain": SIZE_GAIN,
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
