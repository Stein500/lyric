import os, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1080, 1920, 30
AUDIO_SRC = "Désire moi.mp3"
SONG_DUR = 187.60
OUTRO_DUR = 5.00
TOTAL_DUR = SONG_DUR + OUTRO_DUR
TOTAL_FRAMES = int(round(TOTAL_DUR * FPS))

with open("productions/desire-moi/verses_map.json", "r", encoding="utf-8") as f:
    VERSES = json.load(f)

def load_font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

F_LYRIC = load_font(44, bold=True)
F_LYRIC_CHORUS = load_font(48, bold=True)
F_TITLE = load_font(76, bold=True)
F_SUB = load_font(36, bold=True)
F_BADGE = load_font(30, bold=True)
F_STICKER = load_font(26, bold=True)

# Preload 16 scenes upscaled to 1166x2072 (8% margin for smooth pan)
SCENES = {}
for v in VERSES:
    name = v["image"]
    if name not in SCENES:
        im = Image.open(f"productions/desire-moi/scenes/{name}").convert("RGB")
        # 768x1376 -> scale to 1166x2089, crop top-anchored to 1166x2072
        im = im.resize((1166, int(round(im.height * 1166 / im.width))), Image.Resampling.LANCZOS)
        SCENES[name] = np.array(im.crop((0, 0, 1166, 2072)), dtype=np.uint8)

INTRO_BG = Image.fromarray(SCENES["scene_01_anchor.png"]).crop((43, 76, 43 + W, 76 + H)).filter(ImageFilter.GaussianBlur(18))
INTRO_BG = np.array(INTRO_BG, dtype=np.uint8)
OUTRO_BG = Image.fromarray(SCENES["scene_16.png"]).crop((43, 76, 43 + W, 76 + H)).filter(ImageFilter.GaussianBlur(18))
OUTRO_BG = np.array(OUTRO_BG, dtype=np.uint8)

# Compute verse windows
for i, v in enumerate(VERSES):
    t0 = v["debut_source"]
    t1 = VERSES[i + 1]["debut_source"] if i + 1 < len(VERSES) else SONG_DUR - 1.5
    v["t0"] = t0
    v["t1"] = min(t1, t0 + 7.5)

def wrap_text(draw, text, font, max_w=720):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def get_bg_frame(t, scene_name, idx):
    arr = SCENES[scene_name]
    # 4 smooth trajectories
    mode = idx % 4
    p = (t % 8.0) / 8.0
    s = 0.5 - 0.5 * math.cos(math.pi * p)
    if mode == 0:
        dx, dy = int(43 + 30 * (s - 0.5)), int(76 + 20 * (s - 0.5))
    elif mode == 1:
        dx, dy = int(43 - 30 * (s - 0.5)), int(76 + 20 * (s - 0.5))
    elif mode == 2:
        dx, dy = int(43 + 25 * math.sin(2 * math.pi * p)), int(76 - 25 * (s - 0.5))
    else:
        dx, dy = int(43 - 25 * math.sin(2 * math.pi * p)), int(76 + 25 * (s - 0.5))
    dx = max(0, min(86, dx))
    dy = max(0, min(152, dy))
    return arr[dy:dy + H, dx:dx + W]

def draw_waves_and_sparkles(draw, t, intensity=1.0):
    # Dedicated band y = 1380..1450 (outside face y<560 and lyrics y=620..1340)
    cy = 1415
    pts = []
    for x in range(140, 941, 16):
        y = cy + math.sin(x * 0.018 + t * 3.2) * (14 * intensity) + math.cos(x * 0.031 - t * 2.1) * (8 * intensity)
        pts.append((x, y))
    draw.line(pts, fill=(245, 200, 105, int(140 * min(1.0, intensity))), width=3)
    # Sparkles
    for k in range(8):
        sx = 170 + ((k * 103 + int(t * 28)) % 740)
        sy = 1385 + int(25 * math.sin(t * 2.0 + k))
        r = 2 + (k % 2)
        alpha = int(120 + 90 * math.sin(t * 4.0 + k * 1.3))
        draw.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 230, 160, max(30, min(230, alpha))))

def draw_bell(draw, cx, cy, alpha=220):
    # Simple vector bell in outro
    col = (255, 225, 145, alpha)
    draw.arc((cx - 22, cy - 26, cx + 22, cy + 18), 180, 360, fill=col, width=4)
    draw.line([(cx - 22, cy - 4), (cx - 28, cy + 14), (cx + 28, cy + 14), (cx + 22, cy - 4)], fill=col, width=4)
    draw.ellipse((cx - 5, cy + 16, cx + 5, cy + 26), fill=col)

def render_frame(t):
    if t < VERSES[0]["t0"]:
        # Intro
        base = INTRO_BG.copy()
        im = Image.fromarray(base).convert("RGBA")
        draw = ImageDraw.Draw(im)
        fade = min(1.0, t / 1.0)
        a = int(245 * fade)
        for text, font, y, col in [
            ("Désire-moi", F_TITLE, 720, (255, 232, 180, a)),
            ("WTBW", F_SUB, 825, (235, 195, 110, a)),
            ("SALUT · WTBW", F_BADGE, 910, (240, 240, 245, int(a * 0.9))),
            ("BIENVENUE SUR WTBW", F_BADGE, 960, (240, 240, 245, int(a * 0.9))),
        ]:
            tb = draw.textbbox((0, 0), text, font=font)
            tx = (W - (tb[2] - tb[0])) // 2
            draw.text((tx + 2, y + 2), text, font=font, fill=(10, 14, 30, int(a * 0.7)))
            draw.text((tx, y), text, font=font, fill=col)
        # Stickers
        stickers = ["LIKE LA VIDÉO", "CLIQUE SUR + POUR T'ABONNER", "COMMENTE SI TU AIMES !"]
        for k, st in enumerate(stickers):
            sy = 1120 + k * 56 + int(6 * math.sin(t * 2.2 + k))
            sb = draw.textbbox((0, 0), st, font=F_STICKER)
            sx = (W - (sb[2] - sb[0])) // 2
            draw.text((sx, sy), st, font=F_STICKER, fill=(255, 220, 140, int(a * 0.85)))
        return np.array(im.convert("RGB"), dtype=np.uint8)

    if t >= SONG_DUR:
        # Outro
        lt = t - SONG_DUR
        base = OUTRO_BG.copy()
        im = Image.fromarray(base).convert("RGBA")
        draw = ImageDraw.Draw(im)
        a = int(245 * min(1.0, lt / 0.8))
        for text, font, y, col in [
            ("MERCI · WTBW", F_TITLE, 720, (255, 232, 180, a)),
            ("Désire-moi", F_SUB, 825, (235, 195, 110, a)),
            ("LIKE LA VIDÉO · ABONNE-TOI", F_STICKER, 920, (240, 240, 245, int(a * 0.9))),
        ]:
            tb = draw.textbbox((0, 0), text, font=font)
            tx = (W - (tb[2] - tb[0])) // 2
            draw.text((tx + 2, y + 2), text, font=font, fill=(10, 14, 30, int(a * 0.7)))
            draw.text((tx, y), text, font=font, fill=col)
        draw_bell(draw, W // 2, 1040, alpha=a)
        return np.array(im.convert("RGB"), dtype=np.uint8)

    # Main song
    cur_idx = 0
    for i, v in enumerate(VERSES):
        if t >= v["t0"]:
            cur_idx = i
    v = VERSES[cur_idx]
    bg = get_bg_frame(t, v["image"], cur_idx)
    im = Image.fromarray(bg).convert("RGBA")
    draw = ImageDraw.Draw(im)

    is_chorus = "Désire-moi, désire-moi" in v["texte_affiche"] or "Ayon dèkpè" in v["texte_affiche"] or "Vivi oor, ton goût" in v["texte_affiche"]
    draw_waves_and_sparkles(draw, t, intensity=1.35 if is_chorus else 0.9)

    # Top badge: Désire-moi <-> WTBW (2.4s each, 0.4s crossfade, opacity <= 0.72)
    cycle = t % 4.8
    if cycle < 2.0:
        b1, b2 = 0.72, 0.0
    elif cycle < 2.4:
        f = (cycle - 2.0) / 0.4
        b1, b2 = 0.72 * (1 - f), 0.72 * f
    elif cycle < 4.4:
        b1, b2 = 0.0, 0.72
    else:
        f = (cycle - 4.4) / 0.4
        b1, b2 = 0.72 * f, 0.72 * (1 - f)
    for btxt, ba in [("DSKY", b1), ("WTBW", b2)]:
        if ba > 0.02:
            bb = draw.textbbox((0, 0), btxt, font=F_BADGE)
            bx = (W - (bb[2] - bb[0])) // 2
            draw.text((bx, 165), btxt, font=F_BADGE, fill=(255, 232, 180, int(255 * ba)))

    # Progress line x 170 -> 910, y = 1550
    prog = max(0.0, min(1.0, (t - VERSES[0]["t0"]) / (SONG_DUR - VERSES[0]["t0"])))
    draw.line([(170, 1550), (910, 1550)], fill=(255, 255, 255, 55), width=4)
    draw.line([(170, 1550), (170 + int(740 * prog), 1550)], fill=(245, 200, 105, 220), width=5)

    # Scrolling/animated lyric in y=620..1340, max width <= 720
    if v["t0"] <= t <= v["t1"]:
        lt = t - v["t0"]
        dur = max(0.5, v["t1"] - v["t0"])
        alpha = 1.0
        if lt < 0.25:
            alpha = lt / 0.25
        elif dur - lt < 0.25:
            alpha = (dur - lt) / 0.25
        font = F_LYRIC_CHORUS if is_chorus else F_LYRIC
        lines = wrap_text(draw, v["texte_affiche"], font, max_w=720)
        line_h = 62 if is_chorus else 56
        total_h = len(lines) * line_h
        base_y = 1040 - total_h // 2 + int(6 * math.sin(t * 2.5))
        col = (255, 230, 155, int(255 * alpha)) if is_chorus else (250, 248, 242, int(255 * alpha))
        for li, line in enumerate(lines):
            lb = draw.textbbox((0, 0), line, font=font)
            lx = (W - (lb[2] - lb[0])) // 2
            ly = base_y + li * line_h
            draw.text((lx + 2, ly + 3), line, font=font, fill=(8, 12, 26, int(210 * alpha)))
            draw.text((lx, ly), line, font=font, fill=col)

    return np.array(im.convert("RGB"), dtype=np.uint8)

def encode_video(out_path, start_t, dur_t, audio_offset=None, add_outro_silence=False):
    n_frames = int(round(dur_t * FPS))
    cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
    ]
    if audio_offset is None:
        cmd += ["-i", AUDIO_SRC]
        if add_outro_silence:
            cmd += ["-filter_complex", f"[1:a]apad=pad_dur={OUTRO_DUR}[aout]", "-map", "0:v", "-map", "[aout]"]
        else:
            cmd += ["-map", "0:v", "-map", "1:a"]
    else:
        cmd += ["-ss", f"{audio_offset:.3f}", "-t", f"{dur_t:.3f}", "-i", AUDIO_SRC, "-map", "0:v", "-map", "1:a"]

    cmd += [
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
        "-movflags", "+faststart",
        "-t", f"{dur_t:.3f}",
        out_path
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for f in range(n_frames):
        t = start_t + f / FPS
        frame = render_frame(t)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="ignore")
    ret = proc.wait()
    print(f"Encoded {out_path}: exit={ret}, frames={n_frames}")
    if ret != 0:
        print(err[-1000:])

if __name__ == "__main__":
    encode_video("productions/desire-moi/Désire-moi_clip_9x16.mp4", 0.0, TOTAL_DUR, audio_offset=None, add_outro_silence=True)
    encode_video("productions/desire-moi/Désire-moi_teaser1_refrain.mp4", 29.47, 15.00, audio_offset=29.47)
    encode_video("productions/desire-moi/Désire-moi_teaser2_refrain.mp4", 73.67, 15.00, audio_offset=73.67)
