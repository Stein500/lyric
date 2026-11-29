import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC, USLT, ID3NoHeaderError

os.makedirs("productions/desire-moi/covers", exist_ok=True)

def load_font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def crop_cover_9x16(img_path):
    im = Image.open(img_path).convert("RGB")
    w, h = im.size
    # 768x1376 -> 1080x1920 (top-anchored slight crop)
    scale = 1080 / w
    new_h = int(round(h * scale))
    im = im.resize((1080, new_h), Image.Resampling.LANCZOS)
    return im.crop((0, 0, 1080, 1920))

def draw_cover_text(im, title="Désire-moi", brand="WTBW"):
    out = im.copy().convert("RGBA")
    draw = ImageDraw.Draw(out)
    f_title = load_font(96, bold=True)
    f_brand = load_font(42, bold=True)

    # Bottom safe zone: y = 1420..1550, x in 90..990
    tb = draw.textbbox((0, 0), title, font=f_title)
    tw = tb[2] - tb[0]
    tx = (1080 - tw) // 2
    ty = 1410
    # Subtle shadow
    draw.text((tx + 3, ty + 4), title, font=f_title, fill=(10, 14, 30, 200))
    draw.text((tx, ty), title, font=f_title, fill=(255, 232, 180, 255))

    bb = draw.textbbox((0, 0), brand, font=f_brand)
    bw = bb[2] - bb[0]
    bx = (1080 - bw) // 2
    by = 1525
    draw.text((bx + 2, by + 2), brand, font=f_brand, fill=(10, 14, 30, 200))
    draw.text((bx, by), brand, font=f_brand, fill=(235, 195, 110, 240))
    return out.convert("RGB")

c1 = draw_cover_text(crop_cover_9x16("productions/desire-moi/covers/cover_prop1_raw.png"))
c1.save("productions/desire-moi/covers/cover_prop1_9x16.jpg", quality=95, subsampling=0)

c2 = draw_cover_text(crop_cover_9x16("productions/desire-moi/covers/cover_prop2_raw.png"))
c2.save("productions/desire-moi/covers/cover_prop2_9x16.jpg", quality=95, subsampling=0)

# Square 1080x1080 from prop1 (top-anchored to keep face & add title at bottom)
raw1 = Image.open("productions/desire-moi/covers/cover_prop1_raw.png").convert("RGB")
w, h = raw1.size
sq = raw1.resize((1080, int(round(h * 1080 / w))), Image.Resampling.LANCZOS).crop((0, 0, 1080, 1080)).convert("RGBA")
sq_draw = ImageDraw.Draw(sq)
f_t = load_font(84, bold=True)
f_b = load_font(36, bold=True)
tb = sq_draw.textbbox((0, 0), "Désire-moi", font=f_t)
tx = (1080 - (tb[2] - tb[0])) // 2
sq_draw.text((tx + 3, 883), "Désire-moi", font=f_t, fill=(10, 14, 30, 210))
sq_draw.text((tx, 880), "Désire-moi", font=f_t, fill=(255, 232, 180, 255))
bb = sq_draw.textbbox((0, 0), "WTBW", font=f_b)
bx = (1080 - (bb[2] - bb[0])) // 2
sq_draw.text((bx + 2, 982), "WTBW", font=f_b, fill=(10, 14, 30, 210))
sq_draw.text((bx, 980), "WTBW", font=f_b, fill=(235, 195, 110, 240))
sq.convert("RGB").save("productions/desire-moi/covers/cover_square_1080x1080.jpg", quality=95, subsampling=0)

# Embed into MP3
mp3_path = "productions/desire-moi/Désire-moi.mp3"
try:
    tags = ID3(mp3_path)
except ID3NoHeaderError:
    tags = ID3()
tags.clear()
tags.add(TIT2(encoding=3, text="Désire-moi"))
tags.add(TPE1(encoding=3, text="WTBW"))
tags.add(TALB(encoding=3, text="Désire-moi"))
with open("Desire moi.txt", "r", encoding="utf-8") as f:
    clean_lyrics = "\n".join(
        l.split("]", 1)[1].strip() if "]" in l else l.strip()
        for l in f if l.strip() and not l.startswith("[length:")
    )
tags.add(USLT(encoding=3, lang="fra", desc="", text=clean_lyrics))
with open("productions/desire-moi/covers/cover_square_1080x1080.jpg", "rb") as imgf:
    tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=imgf.read()))
tags.save(mp3_path, v2_version=3)
print("Covers & MP3 ID3 tags saved successfully.")
