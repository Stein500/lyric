#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Moteur de rendu — Grande Pompe (DSKY) · prompt universel v7.7.
Paroles défilantes animées, écriture chaotique déterministe, encre unique par vers
mesurée sous les glyphes réels, halo opposé, composition alpha-over.
Scènes 4:5 (1080x1350) -> 9:16 (1080x1920) par fenêtre glissante, sans déformation.
Aucun crédit technique à l'écran.
"""
import json, math, os, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

W, H, FPS = 1080, 1920, 30
SRC_W, SRC_H = 1080, 1350
WORK_S = 1.48                      # échelle de travail (couvre zoom 4 % + fenêtre)
WORK_W, WORK_H = round(SRC_W * WORK_S), round(SRC_H * WORK_S)   # 1598 x 1998
MARGIN_X = (WORK_W - W) // 2       # 259 px -> trajectoire ±108 px (10 % de 1080)
MARGIN_Y = (WORK_H - H) // 2       # 39 px

FONT_MARKER = os.path.join(ROOT, "engine", "PermanentMarker-Regular.ttf")
FONT_BADGE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_TITLE = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

CREAM = (245, 238, 220)
BLACK = (18, 14, 12)
GOLD = (232, 186, 80)
HALO_DARK = (12, 8, 6)
HALO_LIGHT = (250, 246, 240)
INKS = {"crème": CREAM, "noir": BLACK, "doré": GOLD}
HALOS = {"crème": HALO_DARK, "noir": HALO_LIGHT, "doré": HALO_DARK}

MAX_W = 740                         # largeur maximale mesurée des paroles
BAND_TOP_DEF = 700                  # bande nominale abaissée (visage dégagé, §6)
BAND_BOT_DEF = 1340
# écarts écrits en fiche : scènes à visage bas (sujet ou foule) -> texte descendu
BAND_TOP = {6: 1030, 10: 1030, 16: 1030}
BAND_BOT = {6: 1400, 10: 1400, 16: 1400}
SIZES = [66, 62, 58, 54, 50, 46]

REFRAIN_IDX = {14, 15, 16, 17, 18, 32, 33, 34, 35, 36, 37}
REFRAIN_ENTRY = [42.44, 95.89]
BADGE_PERIOD = 12.0
INTRO_END = 13.46
SONG_END = 142.07
CARTE_DUREE = 5.0


def smooth(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def rel_lum(c):
    def f(v):
        v /= 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


class Engine:
    def __init__(self, scenes_dir=None, for_teaser=False):
        self.verses = json.load(open(os.path.join(ROOT, "verses_map.json")))["lignes"]
        try:
            self.song_end = json.load(open(os.path.join(ROOT, "work", "duree.json")))["duree_decodee_s"]
        except Exception:
            self.song_end = SONG_END
        scenes_dir = scenes_dir or os.path.join(ROOT, "scenes")
        self.scene_files = {}
        for i in range(1, 21):
            p = os.path.join(scenes_dir, "scene-%02d.png" % i)
            if os.path.exists(p):
                self.scene_files[i] = p
        if not self.scene_files:
            raise SystemExit("aucune scène disponible")
        self.work = {}          # scène -> image de travail WORK_W x WORK_H
        self.glyph_cache = {}
        self.line_cache = {}    # (idx, size) -> layout
        self.ink_cache = {}     # idx -> décision d'encre
        self.contrast_log = []
        self.font_size = {}
        self._vignette = None
        self._badge_font = ImageFont.truetype(FONT_BADGE, 44)
        self._badge_font_big = ImageFont.truetype(FONT_BADGE, 50)
        self._title_font = ImageFont.truetype(FONT_TITLE, 92)
        self._artist_font = ImageFont.truetype(FONT_TITLE, 46)
        self._small_font = ImageFont.truetype(FONT_BADGE, 34)
        self._end_font = ImageFont.truetype(FONT_MARKER, 76)
        self._end_font2 = ImageFont.truetype(FONT_TITLE, 46)
        self._end_font3 = ImageFont.truetype(FONT_BADGE, 36)

    # ---------- assets ----------
    def work_img(self, sid):
        if sid in self.work:
            return self.work[sid]
        if sid not in self.scene_files:
            sid = sorted(self.scene_files)[(sid - 1) % len(self.scene_files)]
        im = Image.open(self.scene_files[sid]).convert("RGB")
        im = im.resize((WORK_W, WORK_H), Image.LANCZOS)
        self.work[sid] = im
        return im

    def vignette(self):
        if self._vignette is None:
            v = Image.new("L", (W, H), 0)
            d = ImageDraw.Draw(v)
            d.ellipse([-W * 0.35, -H * 0.28, W * 1.35, H * 1.28], fill=255)
            v = v.filter(ImageFilter.GaussianBlur(160))
            dark = Image.new("RGBA", (W, H), (8, 6, 10, 120))
            dark.putalpha(Image.eval(v, lambda p: 255 - p).point(lambda p: int(p * 0.62)))
            self._vignette = dark
        return self._vignette

    # ---------- chronologie des scènes ----------
    def timeline(self):
        ev = [(0.0, 1)]
        for v in self.verses:
            if v["texte_affiche"] is not None:
                ev.append((v["debut_source"], v["scene"] or 1))
        ev += [(126.0, 18), (133.0, 19), (138.5, 20)]
        ev.sort()
        out = []
        for i, (t, s) in enumerate(ev):
            if i and out[-1][1] == s:
                continue
            out.append((t, s))
        return out

    def scene_at(self, t):
        """(sid, sid_suivante, fondu 0..1) — transitions courtes entre fonds uniquement."""
        tl = self.timeline()
        cur = tl[0][1]
        nxt = None
        for i, (t0, s) in enumerate(tl):
            if t >= t0:
                cur = s
                nxt = tl[i + 1][1] if i + 1 < len(tl) else None
                start = t0
        blend = 0.0
        if nxt is not None:
            blend = 1.0 - smooth((t - start) / 0.4)
            if t - start > 0.4:
                blend, nxt = 0.0, None
        return cur, nxt, blend

    def crop_window(self, sid, t):
        k = 1 + 0.04 * (0.5 - 0.5 * math.cos(2 * math.pi * t / 20.0))   # zoom <= 4 %
        typ = sid % 4
        cx, cy = WORK_W / 2, WORK_H / 2
        if typ == 0:
            cx += 108 * math.sin(2 * math.pi * t / 16.0)
        elif typ == 1:
            cx -= 108 * math.sin(2 * math.pi * t / 16.0)
        elif typ == 2:
            cx += 108 * math.sin(2 * math.pi * t / 22.0)
        else:
            cx += 80 * math.sin(2 * math.pi * t / 19.0)
            cy += 25 * math.sin(2 * math.pi * t / 13.0)
        cw, ch = W / k, H / k
        x0 = min(max(cx - cw / 2, 0), WORK_W - cw)
        y0 = min(max(cy - ch / 2, 0), WORK_H - ch)
        return int(x0), int(y0), int(round(x0 + cw)), int(round(y0 + ch))

    def background(self, t):
        if t >= self.song_end:
            return self.endcard(t)
        sid, nxt, blend = self.scene_at(t)
        im = self.work_img(sid).crop(self.crop_window(sid, t)).resize((W, H), Image.BILINEAR)
        if nxt is not None and blend > 0:
            im2 = self.work_img(nxt).crop(self.crop_window(nxt, t)).resize((W, H), Image.BILINEAR)
            im = Image.blend(im, im2, 1.0 - blend)
        im = im.convert("RGBA")
        im.alpha_composite(self.vignette())
        return im

    def endcard(self, t):
        im = Image.new("RGBA", (W, H), (10, 10, 16, 255))
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.ellipse([W // 2 - 420, 340, W // 2 + 420, 1180], fill=(232, 186, 80, 46))
        glow = glow.filter(ImageFilter.GaussianBlur(140))
        im.alpha_composite(glow)
        # poussière d'or déterministe
        rnd = random.Random("endcard")
        d = ImageDraw.Draw(im)
        for _ in range(70):
            px = rnd.randint(60, W - 60)
            py = rnd.randint(200, H - 200)
            r = rnd.randint(2, 5)
            a = rnd.randint(50, 160)
            d.ellipse([px - r, py - r, px + r, py + r], fill=(232, 186, 80, a))
        fade = smooth((t - self.song_end) / 0.8)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        def ctr(txt, font, y, fill):
            bb = ld.textbbox((0, 0), txt, font=font)
            ld.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y - bb[1]), txt, font=font, fill=fill)
        ctr("MERCI · WTBW", self._end_font, 850, (245, 238, 220, 255))
        ctr("Grande Pompe", self._end_font2, 1000, (232, 186, 80, 255))
        ctr("DSKY", self._end_font3, 1080, (245, 238, 220, 230))
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * fade)))
        im.alpha_composite(layer)
        return im

    # ---------- layout des vers ----------
    def wrap(self, text, font, size):
        words = text.split(" ")
        lines, cur = [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if font.getlength(t) <= MAX_W - 24 or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
        return lines

    def layout(self, idx, size):
        key = (idx, size)
        if key in self.line_cache:
            return self.line_cache[key]
        v = self.verses[idx]
        text = v["texte_affiche"]
        font = ImageFont.truetype(FONT_MARKER, size)
        wrapped = self.wrap(text, font, size)
        if len(wrapped) > 2:
            return None
        energy = 1.7 if idx in REFRAIN_IDX else 1.0     # désordre borné, plus marqué au refrain
        glyphs = []
        gi = 0
        for li, ln in enumerate(wrapped):
            x = 0.0
            for ch in ln:
                rnd = random.Random("g%d:%d:%s" % (idx, gi, ch))
                adv = font.getlength(ch)
                dx = rnd.uniform(-1.5, 4.5) * energy * 0.6
                dy = rnd.uniform(-3, 3) * energy
                rot = rnd.uniform(-5, 5) * energy
                sc = rnd.uniform(0.95, 1.06)
                glyphs.append({"ch": ch, "li": li, "x": x + dx, "dy": dy, "rot": rot,
                               "sc": sc, "adv": adv, "gi": gi})
                x += adv + rnd.uniform(0.5, 2.0)
                gi += 1
            glyphs.append({"ch": "\n", "li": li, "x": x, "dy": 0, "rot": 0, "sc": 1,
                           "adv": 0, "gi": -1})
        # contrôle de collision : deux glyphes voisins ne se recouvrent pas
        # (bbox réelle après rotation, auto-correction puis revérification)
        font = ImageFont.truetype(FONT_MARKER, size)
        overlaps, ajust = 0, 0
        by_line = {}
        for g in glyphs:
            if g["gi"] < 0:
                continue
            by_line.setdefault(g["li"], []).append(g)
        for ln, gs in by_line.items():
            boxes = []
            for g in gs:
                bb = font.getbbox(g["ch"])
                ang = abs(math.radians(g["rot"]))
                w = ((bb[2] - bb[0]) * math.cos(ang) + (bb[3] - bb[1]) * math.sin(ang)) * g["sc"]
                boxes.append((g, bb, w))
            for (ga, bba, wa), (gbb, bbb, wbb) in zip(boxes, boxes[1:]):
                end_a = ga["x"] + bba[0] + wa
                start_b = gbb["x"] + bbb[0]
                if start_b < end_a - 2:
                    gbb["x"] = end_a - 2 - bbb[0]
                    ajust += 1
            # revérification après auto-correction
            for (ga, bba, wa), (gbb, bbb, wbb) in zip(boxes, boxes[1:]):
                if gbb["x"] + bbb[0] < ga["x"] + bba[0] + wa - 2:
                    overlaps += 1
        widths = {}
        for ln, gs in by_line.items():
            last = gs[-1]
            widths[ln] = last["x"] + last["adv"] * last["sc"] + 16
        total_w = max(widths.values()) if widths else 0
        res = {"glyphs": glyphs, "lines": wrapped, "size": size, "overlaps": overlaps,
               "ajustements": ajust, "width": round(total_w), "nlines": len(wrapped),
               "pad": 40}
        self.line_cache[key] = res
        return res

    def fit(self, idx):
        if idx in self.font_size:
            return self.font_size[idx]
        for s in SIZES:
            lay = self.layout(idx, s)
            if lay and lay["width"] <= MAX_W and lay["nlines"] <= 2:
                self.font_size[idx] = s
                return s
        self.font_size[idx] = 46
        return 46

    def glyph_sprite(self, ch, size, ink, halo, stroke=7):
        key = (ch, size, ink, halo, stroke)
        if key in self.glyph_cache:
            return self.glyph_cache[key]
        font = ImageFont.truetype(FONT_MARKER, size)
        pad = int(size * 0.5) + 14
        bb = font.getbbox(ch)
        w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
        halo_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        hd = ImageDraw.Draw(halo_layer)
        hd.text((pad - bb[0], pad - bb[1]), ch, font=font, fill=halo + (255,),
                stroke_width=stroke, stroke_fill=halo + (255,))
        halo_layer = halo_layer.filter(ImageFilter.GaussianBlur(2.5))
        fill_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        fd = ImageDraw.Draw(fill_layer)
        fd.text((pad - bb[0], pad - bb[1]), ch, font=font, fill=ink + (255,))
        # remplissage PAR-DESSUS le halo (alpha-over) — jamais en addition
        halo_layer.alpha_composite(fill_layer)
        self.glyph_cache[key] = (halo_layer, pad - bb[0], pad - bb[1])
        return self.glyph_cache[key]

    def measure_ink(self, bg, idx, lay, ox_block, oy_block, line_h):
        """Luminance sous les glyphes réels (positions exactes de collage) -> décision par vers."""
        px = bg.load()
        font = ImageFont.truetype(FONT_MARKER, lay["size"])
        vals = []
        for g in lay["glyphs"]:
            if g["gi"] < 0:
                continue
            bb = font.getbbox(g["ch"])
            gx = int(ox_block + lay["pad"] + g["x"] + bb[0])
            gy = int(oy_block + lay["pad"] + g["li"] * line_h + g["dy"] + bb[1])
            gw, gh = max(2, bb[2] - bb[0]), max(2, bb[3] - bb[1])
            for yy in range(max(0, gy), min(gy + gh, H), 3):
                for xx in range(max(0, gx), min(gx + gw, W), 3):
                    r, gg, b = px[xx, yy][:3]
                    vals.append(0.2126 * r + 0.7152 * gg + 0.0722 * b)
        if not vals:
            return "doré", 128.0, 128.0
        vals.sort()
        p25 = vals[len(vals) // 4]
        med = vals[len(vals) // 2]
        ink = "crème" if med < 92 else ("noir" if med > 150 else "doré")
        return ink, med, p25

    def line_layer(self, idx, size, ink, lay):
        """Couche RGBA du vers complet (halo+remplissage par glyphe, chaos prédéterminé)."""
        pad = 40
        line_h = size * 1.25
        bw = int(lay["width"]) + 2 * pad
        bh = int(line_h * lay["nlines"]) + 2 * pad
        layer = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        halo = HALOS[ink]
        ink_rgb = INKS[ink]
        stroke = max(5, int(size * 0.13))
        for g in lay["glyphs"]:
            if g["gi"] < 0:
                continue
            spr, ox, oy = self.glyph_sprite(g["ch"], size, ink_rgb, halo, stroke)
            dx, dy = pad + g["x"], pad + g["li"] * line_h + g["dy"]
            if g["sc"] != 1.0:
                nw, nh = max(1, int(spr.width * g["sc"])), max(1, int(spr.height * g["sc"]))
                spr = spr.resize((nw, nh), Image.BILINEAR)
                ox, oy = ox * g["sc"], oy * g["sc"]
            if g["rot"]:
                rot = spr.rotate(g["rot"], expand=True, resample=Image.BICUBIC)
                px_ = dx - ox + (spr.width - rot.width) / 2
                py_ = dy - oy + (spr.height - rot.height) / 2
                spr = rot
            else:
                px_, py_ = dx - ox, dy - oy
            layer.alpha_composite(spr, (int(px_), int(py_)))
        return layer, pad, line_h

    # ---------- calques ----------
    def draw_badge(self, im, t):
        if t < INTRO_END + 0.5 or t >= self.song_end:
            return
        p = (t - INTRO_END) % BADGE_PERIOD
        if p < 5.6:
            a_d, a_w = 1.0, 0.0
        elif p < 6.4:
            a_d, a_w = 1.0 - smooth((p - 5.6) / 0.8), smooth((p - 5.6) / 0.8)
        elif p < 11.6:
            a_d, a_w = 0.0, 1.0
        else:
            a_d, a_w = smooth((p - 11.6) / 0.8), 1.0 - smooth((p - 11.6) / 0.8)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        for txt, a in (("DSKY", a_d), ("WTBW", a_w)):
            if a <= 0.01:
                continue
            f = self._badge_font_big if txt == "WTBW" else self._badge_font
            bb = d.textbbox((0, 0), txt, font=f)
            x = (W - (bb[2] - bb[0])) // 2 - bb[0]
            d.text((x, 160 - bb[1]), txt, font=f, fill=(245, 238, 220, int(255 * 0.72 * a)))
        im.alpha_composite(layer)

    def draw_progress(self, im, t):
        if t >= self.song_end:
            return
        d = ImageDraw.Draw(im, "RGBA")
        x0, x1, y = 60, 900, 1540
        d.rounded_rectangle([x0, y, x1, y + 6], 3, fill=(10, 8, 12, 140))
        frac = max(0.0, min(1.0, t / self.song_end))
        if frac > 0:
            d.rounded_rectangle([x0, y, x0 + int((x1 - x0) * frac), y + 6], 3,
                                fill=(232, 186, 80, 210))

    def draw_sticker(self, im, t):
        if t < INTRO_END or t >= self.song_end:
            return
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        txt = "WTBW"
        f = self._small_font
        bb = d.textbbox((0, 0), txt, font=f)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        x, y = 70, 1450
        d.rounded_rectangle([x - 14, y - 10, x + tw + 14, y + th + 14], 12,
                            fill=(10, 8, 12, 150), outline=(232, 186, 80, 170), width=2)
        d.text((x - bb[0], y - bb[1]), txt, font=f, fill=(232, 186, 80, 235))
        layer = layer.rotate(-6, center=(x + tw / 2, y + th / 2), resample=Image.BICUBIC)
        im.alpha_composite(layer)

    def draw_bell(self, im, t):
        """Clochette vectorielle courte, sans bruitage — jamais sur une syllabe ni un visage."""
        for t0 in (58.2, 111.2, 127.0):
            dt = t - t0
            if 0 <= dt <= 0.9:
                a = smooth(dt / 0.2) * (1 - smooth((dt - 0.55) / 0.35))
                ang = 14 * math.sin(dt * 14) * (1 - dt)
                bell = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
                d = ImageDraw.Draw(bell)
                cx, cy = 70, 62
                d.pieslice([cx - 34, cy - 30, cx + 34, cy + 34], 180, 360,
                           fill=(232, 186, 80, 255), outline=(40, 30, 10, 255), width=3)
                d.rectangle([cx - 40, cy + 2, cx + 40, cy + 12],
                            fill=(232, 186, 80, 255), outline=(40, 30, 10, 255), width=3)
                d.ellipse([cx - 7, cy + 16, cx + 7, cy + 30], fill=(232, 186, 80, 255))
                d.ellipse([cx - 5, cy - 40, cx + 5, cy - 30], fill=(232, 186, 80, 255))
                bell = bell.rotate(ang, expand=True, resample=Image.BICUBIC)
                bell.putalpha(bell.getchannel("A").point(lambda v: int(v * a)))
                im.alpha_composite(bell, (950, 260))

    def draw_sparks(self, im, t):
        """INNOVATION : gerbe d'or à chaque entrée de refrain ; scintillation rare en couplet."""
        rnd = random.Random("sparks")
        d = ImageDraw.Draw(im, "RGBA")
        burst = None
        for e in REFRAIN_ENTRY:
            dt = t - e
            if 0 <= dt <= 2.6:
                burst = dt
        n = 110 if burst is not None else 3
        for i in range(n):
            seed = random.Random("p%d" % i)
            x0 = seed.uniform(80, W - 80)
            vy = seed.uniform(90, 190)
            ph = seed.uniform(0, 6.28)
            sway = seed.uniform(10, 40)
            born = seed.uniform(0, 1.2) if burst is not None else seed.uniform(0, 9)
            life = seed.uniform(1.4, 2.4)
            if burst is not None:
                age = burst - born
            else:
                age = (t + born) % 9.0
            if age < 0 or age > life:
                continue
            k = age / life
            y = 30 + vy * age
            if y > 500:
                continue
            x = x0 + sway * math.sin(age * 3 + ph)
            r = max(1, int(4 * (1 - k) + 1))
            a = int(235 * (1 - k) ** 1.4) if burst is not None else int(90 * (1 - k))
            if a <= 6:
                continue
            d.ellipse([x - r, y - r, x + r, y + r], fill=(232, 186, 80, a))
            if r >= 3:
                d.ellipse([x - r // 2, y - r // 2, x + r // 2, y + r // 2],
                          fill=(255, 240, 200, min(255, a + 30)))

    def draw_intro(self, im, t):
        if t >= INTRO_END:
            return
        a = smooth(t / 1.2) * (1 - smooth((t - (INTRO_END - 1.3)) / 1.3))
        if a <= 0.01:
            return
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        def ctr(txt, font, y, fill):
            bb = d.textbbox((0, 0), txt, font=font)
            d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y - bb[1]), txt, font=font, fill=fill)
        ctr("Grande Pompe", self._title_font, 980, (245, 238, 220, 255))
        d.line([W // 2 - 150, 1040, W // 2 + 150, 1040], fill=(232, 186, 80, 220), width=3)
        ctr("DSKY", self._artist_font, 1110, (232, 186, 80, 240))
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
        im.alpha_composite(layer)

    # ---------- composition ----------
    def active_lines(self, t):
        act = []
        for v in self.verses:
            if v["texte_affiche"] is None:
                continue
            t0 = v["debut_source"]
            t1 = v["fin"] if v["fin"] is not None else 126.0   # fin inconnue -> calage provisoire
            if t0 <= t <= t1:
                dur = max(0.8, t1 - t0)
                a = smooth(min((t - t0) / (0.12 * dur), (t1 - t) / (0.10 * dur)))
                if a > 0.01:
                    act.append((v, a, dur))
        return act

    def draw_lyrics(self, im, t, report=None):
        act = self.active_lines(t)
        if not act:
            return
        bg_l = im.convert("RGB")   # copie SANS paroles : mesure sous les glyphes réels
        sid = self.scene_at(t)[0]
        band_top = BAND_TOP.get(sid, BAND_TOP_DEF)
        band_bot = BAND_BOT.get(sid, BAND_BOT_DEF)
        for v, a, dur in act:
            idx = v["i"]
            size = self.fit(idx)
            lay = self.layout(idx, size)
            if not lay:
                continue
            line_h = size * 1.25
            block_h = line_h * lay["nlines"]
            pad = lay["pad"]
            x0 = (W - int(lay["width"])) // 2 - pad
            y0 = int(band_top + (band_bot - band_top - block_h) / 2) - pad
            # animation : ondulation verticale + dérive horizontale douces (pas de saut)
            und = 6 * math.sin(2 * math.pi * t / 2.4 + idx)
            drv = 4 * math.sin(2 * math.pi * t / 5.0 + idx * 0.7)
            if x0 + drv < 0:
                drv = -x0
            bx, by = int(x0 + drv), int(y0 + und)
            if idx not in self.ink_cache:
                ink, med, p25 = self.measure_ink(bg_l, idx, lay, bx, by, line_h)
                self.ink_cache[idx] = (ink, med, p25)
                if report is not None:
                    report.append({
                        "i": idx, "texte": v["texte_affiche"], "taille": size,
                        "luminance_mesuree": round(med, 1), "p25_fond": round(p25, 1),
                        "encre": ink, "halo": "sombre" if ink in ("crème", "doré") else "clair",
                        "contraste_encre_halo": contrast(INKS[ink], HALOS[ink]),
                        "contraste_glyphe_fond_p25": contrast(INKS[ink], tuple([int(p25)] * 3)),
                        "largeur_mesuree": lay["width"], "chevauchements": lay["overlaps"],
                    })
            ink = self.ink_cache[idx][0]
            layer, _, _ = self.line_layer(idx, size, ink, lay)
            f = layer.copy()
            f.putalpha(f.getchannel("A").point(lambda vv: int(vv * a)))
            im.alpha_composite(f, (bx, by))

    def frame(self, t, report=None):
        im = self.background(t)
        self.draw_sparks(im, t)
        self.draw_bell(im, t)
        self.draw_lyrics(im, t, report=report)
        self.draw_intro(im, t)
        self.draw_badge(im, t)
        self.draw_progress(im, t)
        self.draw_sticker(im, t)
        return im.convert("RGB")
