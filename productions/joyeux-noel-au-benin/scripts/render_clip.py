# -*- coding: utf-8 -*-
"""Rendu clip 1080x1920 30fps — v7.6 §5-§9. Pipe PIL → ffmpeg libx264.
Timeline : intro 0-37.32 (titre), 16 vers, breaks instrumentaux, outro 108.68-113.68 (MERCI).
"""
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from prepare_bg import cover_crop_1080x1920, enlarge_110, kenburns_crop
from lettering import fit_verse, measure_luminance, choose_ink, render_verse_layer, wave_offset, fade_alpha, CREME, NOIRE, DOREE
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = "productions/joyeux-noel-au-benin"
FPS = 30
W, H = 1080, 1920
MASTER_DUR = 108.68
OUTRO_DUR = 5.0
TOTAL_DUR = MASTER_DUR + OUTRO_DUR  # 113.68
TOTAL_FRAMES = int(round(TOTAL_DUR*FPS))  # 3410
print(f"Clip : {TOTAL_DUR:.2f}s = {TOTAL_FRAMES} frames")

vmap = json.load(open(f"{ROOT}/verses_map.json", encoding="utf-8"))

# Prépare fonds (base 1080x1920 + big 1188x2112) par image unique
uniq_imgs = sorted(set([v["image_rendu"] for v in vmap] + ["fonds/scene-02.jpg", "fonds/scene-01.jpg", "fonds/scene-12.jpg", "fonds/scene-19.jpg", "fonds/scene-20.jpg"]))
print("Images uniques :", uniq_imgs)
bg_cache = {}
for rel in uniq_imgs:
    path = f"{ROOT}/{rel}"
    base = cover_crop_1080x1920(path)
    big = enlarge_110(base)
    bg_cache[rel] = big
    print(f"  {rel} -> big {big.size}")

# Pré-calcule layout + encre par vers (encre mesurée à mi-vers, onde à mi-vers)
verse_prep = {}
for v in vmap:
    size, items, w, coll, amp = fit_verse(v["texte_source"], v["energie_E"], 1000+v["i"])
    block_x = (W-w)//2
    block_y = 900
    mid = (v["debut_source"]+v["fin_estimee_rendu"])/2
    dx, dy = wave_offset(mid, v["debut_source"], v["fin_estimee_rendu"]-v["debut_source"], v["energie_E"])
    # Fond à mi-vers (u=0.5, traj par index)
    big = bg_cache[v["image_rendu"]]
    frame_bg = kenburns_crop(big, v["i"]%4, 0.5)
    lum = measure_luminance(frame_bg, items, w, block_x, block_y, dx, dy)
    ink, contour, inkname = choose_ink(lum)
    verse_prep[v["i"]] = dict(size=size, items=items, w=w, coll=coll, amp=amp,
                              block_x=block_x, block_y=block_y, lum=lum, ink=ink, contour=contour, inkname=inkname)
    print(f"vers {v['i']:2d} size={size} w={w:.0f} lum={lum:.1f} encre={inkname} | {v['texte_source'][:30]}")

# Journal lisibilité (innovation)
journal = []
for v in vmap:
    p = verse_prep[v["i"]]
    journal.append({"i": v["i"], "texte": v["texte_source"], "rms_db": v.get("rms_db"), "E": v.get("energie_E"),
                    "taille": p["size"], "largeur_max": round(p["w"],1), "collisions": p["coll"],
                    "luminance": round(p["lum"],1), "encre": p["inkname"]})
json.dump(journal, open(f"{ROOT}/journal-lisibilite.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
print("journal-lisibilite.json écrit")

# Segments fond : liste (t_start, t_end, image, traj_idx)
# Intro : 0-18.66 scene-02, 18.66-37.32 scene-01
# Verses : chaque vers [debut, fin_estimee] + gaps (breaks) avec image du vers précédent ou suivant ?
# Règle : fond du vers actif pendant [debut, fin_estimee] ; pendant gaps, fond du vers précédent (ou suivant si gap avant premier vers)
segments = []
segments.append((0.0, 18.66, "fonds/scene-02.jpg", 0))
segments.append((18.66, 37.32, "fonds/scene-01.jpg", 1))
# Verses + gaps jusqu'à 108.68
# Construit une timeline continue : pour chaque vers, segment [debut, fin_estimee] avec son image ;
# gaps [fin_estimee, next_debut] avec image du vers précédent (sauf gap après vers 16 -> scene-11 puis scene-02)
for idx, v in enumerate(vmap):
    s = v["debut_source"]
    e = v["fin_estimee_rendu"]
    segments.append((s, e, v["image_rendu"], v["i"]%4))
    # Gap après ce vers
    if idx+1 < len(vmap):
        nxt_s = vmap[idx+1]["debut_source"]
        if nxt_s > e + 0.01:
            # Gap : image dédiée break si dispo (vers 9 -> scene-12 marché), sinon vers courant
            gap_img = "fonds/scene-12.jpg" if v["i"]==9 else v["image_rendu"]
            segments.append((e, nxt_s, gap_img, (v["i"]+1)%4))
    else:
        # Après vers 16 : 80.49-94.0 scene-19 (célébration), 94.0-108.68 scene-20 (nuit)
        if e < 94.0:
            segments.append((e, 94.0, "fonds/scene-19.jpg", 2))
        segments.append((94.0, 108.68, "fonds/scene-20.jpg", 3))
# Outro : 108.68-113.68 scene-20 (nuit étoilée, carte MERCI)
segments.append((108.68, TOTAL_DUR, "fonds/scene-20.jpg", 0))
segments.sort(key=lambda x: x[0])
print(f"{len(segments)} segments fond")
for s in segments:
    print(f"  {s[0]:6.2f}-{s[1]:6.2f} {s[2]} traj{s[3]}")

def bg_at(t):
    """Retourne (frame_bg RGB, seg_idx) avec xfade 0.35s entre segments."""
    # Trouve segment courant
    for i, (s,e,img,traj) in enumerate(segments):
        if s <= t < e or (i==len(segments)-1 and t>=s):
            u = (t-s)/max(0.01,(e-s))
            u = min(1.0, max(0.0, u))
            frame = kenburns_crop(bg_cache[img], traj, u)
            # Xfade avec suivant si dans les 0.35s avant fin
            if i+1 < len(segments) and (e - t) < 0.35 and (e - t) > 0:
                s2,e2,img2,traj2 = segments[i+1]
                u2 = (t-s2)/max(0.01,(e2-s2)) if t>=s2 else 0.0
                # Pendant xfade, t est encore dans segment i, mais on blend avec début du suivant (u2=0)
                # Plus simple : blend frame (u) avec frame2 (u=0)
                frame2 = kenburns_crop(bg_cache[img2], traj2, 0.0)
                alpha = (e - t)/0.35  # 1 -> 0
                # frame = blend(frame, frame2, 1-alpha)
                frame = Image.blend(frame, frame2, 1-alpha)
            return frame, i
    # Fallback dernier
    s,e,img,traj = segments[-1]
    return kenburns_crop(bg_cache[img], traj, 1.0), len(segments)-1

# Fonts cartes/badge
CAVEAT = f"{ROOT}/fonts/Caveat.ttf"
f_title1 = ImageFont.truetype(CAVEAT, 84)
f_title2 = ImageFont.truetype(CAVEAT, 64)
f_title3 = ImageFont.truetype(CAVEAT, 52)
f_badge = ImageFont.truetype(CAVEAT, 48)
f_sticker = ImageFont.truetype(CAVEAT, 40)
GOLD = (212,162,76)
CREME_RGB = (255,248,220)

def draw_centered(draw, y, text, font, fill, stroke_fill=(25,22,18)):
    bbox = draw.textbbox((0,0), text, font=font)
    w = bbox[2]-bbox[0]
    x = (W-w)//2 - bbox[0]
    draw.text((x, y), text, font=font, fill=fill, stroke_width=2, stroke_fill=stroke_fill)
    return w

def draw_badge(frame_rgba, t):
    # Alternance Treblo ↔ WTBW toutes les 4s, y=170, opacité ≤0.72
    txt = "Treblo" if int(t//4)%2==0 else "WTBW"
    # Opacité 0.72 max, avec léger pulse ? Fixe 0.72 pour simplicité
    alpha = int(255*0.72)
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    # Badge en haut-gauche (x=80) pour ne jamais couvrir le visage centré (v7.6 §5, §9)
    d.text((80, 160), txt, font=f_badge, fill=GOLD+(alpha,), stroke_width=2, stroke_fill=(25,22,18,alpha))
    frame_rgba.alpha_composite(overlay)

def draw_filet(frame_rgba, t):
    prog = t/TOTAL_DUR
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    x0, x1 = 170, 170+740
    x = x0 + (x1-x0)*prog
    d.line([(x0,1480),(x,1480)], fill=GOLD+(200,), width=4)
    # Fond filet (piste)
    d.line([(x0,1480),(x1,1480)], fill=(255,255,255,60), width=2)
    frame_rgba.alpha_composite(overlay)

def draw_sparkles(frame_rgba, t):
    # 4 étincelles dorées, positions déterministes, twinkle sin
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    pts = [(150,1350),(900,1350),(150,350),(900,350)]
    for i,(x,y) in enumerate(pts):
        a = 0.5+0.5*math.sin(2*math.pi*t/1.5 + i*1.7)
        r = 8+6*a
        alpha = int(120+100*a)
        # Croix 4 branches
        d.line([(x-r,y),(x+r,y)], fill=GOLD+(alpha,), width=3)
        d.line([(x,y-r),(x,y+r)], fill=GOLD+(alpha,), width=3)
    frame_rgba.alpha_composite(overlay)

def draw_sticker(frame_rgba):
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    d.text((100, 1420), "WTBW", font=f_sticker, fill=GOLD+(200,), stroke_width=2, stroke_fill=(25,22,18,200))
    frame_rgba.alpha_composite(overlay)

def draw_bell(frame_rgba, t):
    # Clochette 70.91-72.11 (1.2s), swing sin
    if not (70.91 <= t < 72.11):
        return
    u = (t-70.91)/1.2
    swing = math.sin(u*math.pi*3)*10  # degrés approx via décalage x
    cx, cy = 850, 350
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    # Corps clochette (arc + rect)
    d.ellipse([cx-22, cy-28, cx+22, cy+18], fill=GOLD+(230,), outline=(25,22,18,230), width=2)
    d.rectangle([cx-22, cy-5, cx+22, cy+18], fill=GOLD+(230,))
    d.ellipse([cx-6, cy+14, cx+6, cy+26], fill=(25,22,18,230))
    # Décalage swing
    # (simplifié : on décale tout de swing px)
    # Pour simplicité, on dessine déjà décalé ? Ici on ignore swing fin, on ajoute petit décalage via translation
    # On recompose avec offset
    frame_rgba.alpha_composite(overlay)

def draw_intro(frame_rgba, t):
    # 0-37.32, fade in 0-1s, fade out 36.32-37.32
    if t < 0 or t >= 37.32:
        return
    a_in = min(1.0, t/1.0)
    a_out = min(1.0, max(0.0, (37.32-t)/1.0))
    a = min(a_in, a_out)
    if a <= 0:
        return
    alpha = int(255*a)
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    # Encre : fond clair (ciel) -> noire avec contour clair ; on mesure ? Ici on force noire (lum élevée)
    # Pour scene-01 doré (mid), noire reste lisible avec contour clair.
    fill = (22,22,22,alpha)
    stroke = (255,252,240,alpha)
    draw_centered(d, 780, "Joyeux Noël au Bénin", f_title1, fill, stroke)
    draw_centered(d, 880, "Le Cœur en Or", f_title2, fill, stroke)
    draw_centered(d, 960, "Treblo · WTBW", f_title3, fill, stroke)
    frame_rgba.alpha_composite(overlay)

def draw_outro(frame_rgba, t):
    # 108.68-113.68, fade in 0.5s
    if t < 108.68 or t >= TOTAL_DUR:
        return
    a = min(1.0, (t-108.68)/0.5)
    alpha = int(255*a)
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    fill = CREME_RGB+(alpha,)
    stroke = (25,22,18,alpha)
    draw_centered(d, 760, "MERCI · WTBW", f_title1, fill, stroke)
    draw_centered(d, 870, "Joyeux Noël au Bénin", f_title2, fill, stroke)
    draw_centered(d, 950, "Le Cœur en Or — Treblo", f_title3, fill, stroke)
    frame_rgba.alpha_composite(overlay)

# Lance ffmpeg pipe
out_video = f"{ROOT}/livrables/clip-joyeux-noel-au-benin.mp4"
os.makedirs(f"{ROOT}/livrables", exist_ok=True)
cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
       "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", "Joyeux Noël au Bénin - Le Cœur en Or - Treblo.ogg",
       "-map", "0:v", "-map", "1:a",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-b:v", "8M", "-maxrate", "12M", "-bufsize", "16M",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
       "-t", str(TOTAL_DUR), "-movflags", "+faststart", out_video]
print(" ".join(cmd))
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
try:
    for n in range(TOTAL_FRAMES):
        t = n/FPS
        bg, seg_idx = bg_at(t)
        frame = bg.convert("RGBA")
        # Paroles : trouve vers actif
        active = None
        for v in vmap:
            if v["debut_source"] <= t < v["fin_estimee_rendu"]:
                active = v
                break
        if active is not None:
            p = verse_prep[active["i"]]
            dx, dy = wave_offset(t, active["debut_source"], active["fin_estimee_rendu"]-active["debut_source"], active["energie_E"])
            alpha = fade_alpha(t, active["debut_source"], active["fin_estimee_rendu"])
            layer = render_verse_layer(active["texte_source"], p["size"], p["items"], p["ink"], p["contour"],
                                       block_x=p["block_x"], block_y=p["block_y"], wave_dx=dx, wave_dy=dy, alpha=alpha)
            frame.alpha_composite(layer)
        # Habillage
        draw_intro(frame, t)
        draw_outro(frame, t)
        draw_badge(frame, t)
        draw_filet(frame, t)
        draw_sparkles(frame, t)
        draw_sticker(frame)
        draw_bell(frame, t)
        # Envoie RGB
        proc.stdin.write(frame.convert("RGB").tobytes())
        if n % 300 == 0:
            print(f"frame {n}/{TOTAL_FRAMES} t={t:.2f}s seg={seg_idx} vers={active['i'] if active else '-'}", flush=True)
    proc.stdin.close()
    proc.wait()
    print(f"Clip écrit : {out_video}")
except Exception as e:
    import traceback; traceback.print_exc()
    proc.kill()
    raise
