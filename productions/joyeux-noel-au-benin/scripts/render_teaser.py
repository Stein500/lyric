# -*- coding: utf-8 -*-
"""Teaser 10.00s = 300 frames — extrait refrain [70.91, 80.91] source. Même chaos/encre que clip."""
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from prepare_bg import cover_crop_1080x1920, enlarge_110, kenburns_crop
from lettering import fit_verse, measure_luminance, choose_ink, render_verse_layer, wave_offset, fade_alpha
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = "productions/joyeux-noel-au-benin"
FPS = 30
W, H = 1080, 1920
TEASER_START = 70.91
TEASER_DUR = 10.0
TEASER_FRAMES = 300
print(f"Teaser : {TEASER_DUR:.2f}s = {TEASER_FRAMES} frames, source [{TEASER_START}, {TEASER_START+TEASER_DUR}]")

vmap_all = json.load(open(f"{ROOT}/verses_map.json", encoding="utf-8"))
# Vers refrain : 13,14,15,16
vmap = [v for v in vmap_all if v["i"] in (13,14,15,16)]
# Temps teaser : t_teaser = t_source - 70.91
for v in vmap:
    v["debut_teaser"] = v["debut_source"] - TEASER_START
    v["fin_teaser"] = v["fin_estimee_rendu"] - TEASER_START
    print(f"vers {v['i']} source {v['debut_source']:.2f}-{v['fin_estimee_rendu']:.2f} -> teaser {v['debut_teaser']:.2f}-{v['fin_teaser']:.2f}")

uniq = sorted(set([v["image_rendu"] for v in vmap]))
bg_cache = {}
for rel in uniq:
    base = cover_crop_1080x1920(f"{ROOT}/{rel}")
    bg_cache[rel] = enlarge_110(base)

# Pré-calcule layout + encre (même graine/énergie que clip)
verse_prep = {}
for v in vmap:
    size, items, w, coll, amp = fit_verse(v["texte_source"], v["energie_E"], 1000+v["i"])
    block_x = (W-w)//2
    block_y = 900
    mid = (v["debut_source"]+v["fin_estimee_rendu"])/2
    dx, dy = wave_offset(mid, v["debut_source"], v["fin_estimee_rendu"]-v["debut_source"], v["energie_E"])
    frame_bg = kenburns_crop(bg_cache[v["image_rendu"]], v["i"]%4, 0.5)
    lum = measure_luminance(frame_bg, items, w, block_x, block_y, dx, dy)
    ink, contour, inkname = choose_ink(lum)
    verse_prep[v["i"]] = dict(size=size, items=items, w=w, block_x=block_x, block_y=block_y, ink=ink, contour=contour, inkname=inkname, lum=lum)
    print(f"vers {v['i']} lum={lum:.1f} encre={inkname}")

# Segments teaser : chaque vers [debut_teaser, fin_teaser] + gaps
segments = []
for idx, v in enumerate(vmap):
    segments.append((v["debut_teaser"], v["fin_teaser"], v["image_rendu"], v["i"]%4))
    if idx+1 < len(vmap):
        nxt_s = vmap[idx+1]["debut_teaser"]
        if nxt_s > v["fin_teaser"]+0.01:
            segments.append((v["fin_teaser"], nxt_s, v["image_rendu"], (v["i"]+1)%4))
    else:
        # Queue 9.58-10.00 : même image que vers 16
        if v["fin_teaser"] < 10.0:
            segments.append((v["fin_teaser"], 10.0, v["image_rendu"], 0))
segments.sort(key=lambda x: x[0])

def bg_at(t):
    for i,(s,e,img,traj) in enumerate(segments):
        if s <= t < e or (i==len(segments)-1 and t>=s):
            u = min(1.0, max(0.0, (t-s)/max(0.01,(e-s))))
            frame = kenburns_crop(bg_cache[img], traj, u)
            if i+1 < len(segments) and (e-t) < 0.35 and (e-t) > 0:
                s2,e2,img2,traj2 = segments[i+1]
                frame2 = kenburns_crop(bg_cache[img2], traj2, 0.0)
                frame = Image.blend(frame, frame2, 1-(e-t)/0.35)
            return frame
    return kenburns_crop(bg_cache[segments[-1][2]], segments[-1][3], 1.0)

CAVEAT = f"{ROOT}/fonts/Caveat.ttf"
f_badge = ImageFont.truetype(CAVEAT, 48)
f_sticker = ImageFont.truetype(CAVEAT, 40)
GOLD = (212,162,76)

def draw_badge(frame_rgba, t):
    txt = "WTBW"  # seule signature visible, jamais Treblo
    alpha = int(255*0.72)
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    # Badge en haut-gauche (x=80) pour ne jamais couvrir le visage centré (v7.6 §5, §9)
    d.text((80, 160), txt, font=f_badge, fill=GOLD+(alpha,), stroke_width=2, stroke_fill=(25,22,18,alpha))
    frame_rgba.alpha_composite(overlay)

def draw_filet(frame_rgba, t):
    prog = t/TEASER_DUR
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    x0, x1 = 170, 170+740
    x = x0+(x1-x0)*prog
    d.line([(x0,1480),(x,1480)], fill=GOLD+(200,), width=4)
    d.line([(x0,1480),(x1,1480)], fill=(255,255,255,60), width=2)
    frame_rgba.alpha_composite(overlay)

def draw_sparkles(frame_rgba, t):
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    pts = [(150,1350),(900,1350),(150,350),(900,350)]
    for i,(x,y) in enumerate(pts):
        a = 0.5+0.5*math.sin(2*math.pi*t/1.5 + i*1.7)
        r = 8+6*a
        alpha = int(120+100*a)
        d.line([(x-r,y),(x+r,y)], fill=GOLD+(alpha,), width=3)
        d.line([(x,y-r),(x,y+r)], fill=GOLD+(alpha,), width=3)
    frame_rgba.alpha_composite(overlay)

def draw_sticker(frame_rgba):
    overlay = Image.new("RGBA", (W,H), (0,0,0,0))
    d = ImageDraw.Draw(overlay)
    d.text((100,1420), "WTBW", font=f_sticker, fill=GOLD+(200,), stroke_width=2, stroke_fill=(25,22,18,200))
    frame_rgba.alpha_composite(overlay)

# Extrait audio teaser (réencodage AAC à déclarer)
teaser_audio = f"{ROOT}/livrables/teaser-audio.m4a"
os.makedirs(f"{ROOT}/livrables", exist_ok=True)
cmd_audio = [FF, "-y", "-hide_banner", "-loglevel", "error",
             "-ss", str(TEASER_START), "-t", str(TEASER_DUR),
             "-i", "Joyeux Noël au Bénin - Le Cœur en Or - Treblo.ogg",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", teaser_audio]
print(" ".join(cmd_audio))
subprocess.run(cmd_audio, check=True)
print(f"Audio teaser : {teaser_audio}")

out_video = f"{ROOT}/livrables/teaser-joyeux-noel-au-benin.mp4"
cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
       "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", teaser_audio,
       "-map", "0:v", "-map", "1:a",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-b:v", "8M", "-maxrate", "12M", "-bufsize", "16M",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
       "-t", str(TEASER_DUR), "-movflags", "+faststart", out_video]
print(" ".join(cmd))
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
try:
    for n in range(TEASER_FRAMES):
        t = n/FPS
        frame = bg_at(t).convert("RGBA")
        active = None
        for v in vmap:
            if v["debut_teaser"] <= t < v["fin_teaser"]:
                active = v
                break
        if active is not None:
            p = verse_prep[active["i"]]
            # Onde : temps source pour continuité avec clip (même phase)
            t_src = t + TEASER_START
            dx, dy = wave_offset(t_src, active["debut_source"], active["fin_estimee_rendu"]-active["debut_source"], active["energie_E"])
            alpha = fade_alpha(t, active["debut_teaser"], active["fin_teaser"])
            layer = render_verse_layer(active["texte_source"], p["size"], p["items"], p["ink"], p["contour"],
                                       block_x=p["block_x"], block_y=p["block_y"], wave_dx=dx, wave_dy=dy, alpha=alpha)
            frame.alpha_composite(layer)
        draw_badge(frame, t)
        draw_filet(frame, t)
        draw_sparkles(frame, t)
        draw_sticker(frame)
        proc.stdin.write(frame.convert("RGB").tobytes())
        if n % 60 == 0:
            print(f"frame {n}/{TEASER_FRAMES} t={t:.2f}s vers={active['i'] if active else '-'}", flush=True)
    proc.stdin.close()
    proc.wait()
    print(f"Teaser écrit : {out_video}")
except Exception as e:
    import traceback; traceback.print_exc()
    proc.kill()
    raise
