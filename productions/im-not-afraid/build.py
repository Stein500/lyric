#!/usr/bin/env python3
"""Build clip 5:8 + teaser 5:8 (signature curviligne). Streame les frames bruts
dans ffmpeg (libx264, preset slow, tune animation, crf, BT.709, faststart,
aucune metadonnée)."""
import json
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

import engine as E

BASE = Path(__file__).resolve().parent
SCENES_DIR = BASE / "assets" / "scenes"
OUT_DIR = BASE / "build"
AUDIO = BASE.parent.parent / "I'm not afraid- Daïsky.mp3"

CLIP_DUR = 220.1334        # audio 215.12 + 5.00 outro ; porte a 6604 trames = ceil((215.12+5.00)*30)
TEASER_BOUNDS = (89.9, 106.8)

INK_DORÉ = (255, 197, 66)
INK_ROUGE = (230, 60, 60)


def tri(t, period, amp):
    """Ondale triangulaire : vaut 0 en t=0 avec vitesse maximale,
    amplitude bornee, jamais de point mort (pas de gel)."""
    phase = ((t / period) + 0.25) % 1.0
    return amp * (1 - 4 * abs(phase - 0.5))


def load_scenes():
    scenes = {}
    for i in range(1, 13):
        p = SCENES_DIR / f"scene{i:02d}_58.png"
        if p.exists():
            scenes[i] = Image.open(p).convert("RGB")
    return scenes


def audio_rms(ffmpeg, t0, t1, fps):
    """RMS par trame sur [t0, t1] depuis le maitre (cœur qui bat)."""
    cmd = [ffmpeg, "-v", "quiet", "-ss", str(t0), "-t", str(t1 - t0),
           "-i", str(AUDIO), "-f", "f32le", "-ac", "1", "-ar", "48000", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    import numpy as np
    a = np.frombuffer(raw, dtype=np.float32)
    n = len(a) // int(48000 / fps)
    a = a[: n * int(48000 / fps)].reshape(n, -1)
    rms = np.sqrt((a ** 2).mean(axis=1))
    return rms


def bg_frame(scene_img, zoom, drift_x):
    """Recadrage au zoom (jamais d'étirement) + dérive horizontale bornée."""
    z = max(1.0, min(1.035, zoom))
    w, h = scene_img.size
    nw, nh = int(w * 0.8 * z), int(h * 0.8 * z)
    im = scene_img.resize((nw, nh), Image.LANCZOS)
    cx, cy = nw / 2 + drift_x, nh / 2
    x0 = int(cx - E.W / 2)
    y0 = int(cy - E.H / 2)
    x0 = max(0, min(nw - E.W, x0))
    y0 = max(0, min(nh - E.H, y0))
    return im.crop((x0, y0, x0 + E.W, y0 + E.H))


def fade_alpha(layer, f):
    if f >= 1.0:
        return layer
    a = layer.split()[3].point(lambda v: int(v * f))
    out = layer.copy()
    out.putalpha(a)
    return out


def build_clip(ffmpeg):
    print("=== BUILD CLIP 5:8 ===", flush=True)
    data = E.load_map()
    verses = data["verses"]
    bounds = E.scene_bounds(data)
    scenes = load_scenes()
    missing = [s for s in bounds if s not in scenes]
    if missing:
        print("SCENES MANQUANTES:", missing)
        sys.exit(1)
    n_frames = int(math.ceil(CLIP_DUR * E.FPS))
    rms = audio_rms(ffmpeg, 0, CLIP_DUR, E.FPS)

    # --- pre-render des blocs de paroles (ink adaptative sur fond reel) ---
    blocks = {}
    ink_log = []
    for v in verses:
        if v["texte_affiche"] is None:
            continue
        if v["id"] in ("s1_title", "s12_outro", "s12_outro_titre"):
            continue
        s = v["scene"]
        t_mid = (v["t_start"] + v["t_end"]) / 2
        p = (t_mid - bounds[s][0]) / max(1e-6, (bounds[s][1] - bounds[s][0]))
        bg = bg_frame(scenes[s], 1.0 + 0.035 * p, 0)
        if v["id"] in ("s1_cta1", "s1_cta2", "s1_cta3", "s12_cta1", "s12_cta2", "s12_cta3"):
            continue
        quote = bool(v.get("note") and "citation" in v.get("note", ""))
        paren = "parenthese" in v.get("note", "")
        r = E.fit_size(v["texte_affiche"], v["id"], bg=bg, quote=quote, paren=paren)
        if r[0] is None:
            print("VERS INRANGEABLE:", v["id"], v["texte_affiche"])
            sys.exit(1)
        layer, info = r[0], r[1]
        tlayer = None
        if v.get("traduction"):
            tlayer, tinfo = E.render_translation(v["traduction"], info["size"], v["id"] + "t", bg=bg)
            if tlayer is None:
                print("TRADUCTION INRANGEABLE:", v["id"])
                sys.exit(1)
            info["trad_ink"] = tinfo["ink"]
            info["trad_halo"] = tinfo["halo"]
            info["trad_contraste_P25"] = tinfo["glyph_bg_P25"]
        blocks[v["id"]] = {"layer": layer, "trad": tlayer, "info": info,
                           "y": 1230 + (s % 3) * 30}
        ink_log.append({"id": v["id"], **{k: info[k] for k in
                        ("size", "lines", "width", "ink", "halo", "contraste_ink_halo",
                         "sep_P10", "sep_P90", "glyph_bg_P25") if k in info}})
    json.dump(ink_log, open(OUT_DIR / "ink_log_clip.json", "w"), indent=1, ensure_ascii=False)

    # --- badge pre-render par scene (ink adaptative, largeur capee) ---
    def fit_badge(text, seed, bg, max_w=240):
        layer, info = None, None
        for size in E.SCALE_LADDER:
            layer, info = E.render_block(text, size, seed, bg=bg)
            if layer is not None and info["width"] <= max_w:
                return layer, info
        return layer, info

    badges = {}
    for s, img in scenes.items():
        bg = img.crop((40, 60, 320, 340)).convert("RGBA")
        layer, info = fit_badge("WTBW", f"badge|{s}", bg)
        layer2, _ = fit_badge("DSKY WTBW", f"badge|{s}|d", bg)
        badges[s] = (layer, layer2)
    # stickers CTA + cartes
    ctas = {}
    for cid, (txt, icon) in {"s1_cta1": ("ABONNE-TOI", "bell"), "s1_cta2": ("LIKE", "heart"),
                             "s1_cta3": ("COMMENTE", "comment"),
                             "s12_cta1": ("LIKE", "heart"), "s12_cta2": ("ABONNE-TOI", "bell"),
                             "s12_cta3": ("PARTAGE", "share")}.items():
        ctas[cid] = E.cta_sticker(txt, icon, cid)
    title_layer, _ = E.fit_size("I'm not afraid", "title", bg=None)
    artist_layer, _ = E.fit_size("DSKY WTBW", "artist", bg=None)
    merci_layer, _ = E.fit_size("MERCI · WTBW", "merci", bg=None)
    fin_layer, _ = E.fit_size("I'm not afraid — DSKY WTBW", "fin", bg=None)

    # --- ffmpeg ---
    audio_cmd = ["-v", "quiet", "-i", str(AUDIO),
                 "-af", f"apad=whole_dur={CLIP_DUR}",
                 "-c:a", "aac", "-b:a", "256k", "-map_metadata", "-1"]
    cmd = [ffmpeg, "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{E.W}x{E.H}",
           "-r", str(E.FPS), "-i", "-"] + audio_cmd + [
           "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", "27",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-movflags", "+faststart",
           "-fflags", "+bitexact", "-map_metadata", "-1", "-map_chapters", "-1",
           "-shortest", str(OUT_DIR / "clip-im-not-afraid.mp4")]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    active = {}  # verse_id -> alpha
    for f in range(n_frames):
        t = f / E.FPS
        # scene courante
        s = None
        for sc in sorted(bounds):
            if bounds[sc][0] <= t < bounds[sc][1]:
                s = sc
                break
        if s is None:
            s = 12
        p = (t - bounds[s][0]) / max(1e-6, bounds[s][1] - bounds[s][0])
        p = max(0.0, min(1.0, p))
        zoom_dir = 1 if s % 2 else -1
        drift_dir = 1 if (s // 2) % 2 else -1
        zoom = 1.038 + 0.004 * math.sin(2 * math.pi * t / 3.5)  # <= 4 %, marge ±21 px
        drift = (tri(t, 1.4, 17) + tri(t, 0.8, 3)) * drift_dir  # derive bornee, vitesse constante
        bg = bg_frame(scenes[s], zoom, drift).convert("RGBA")

        # active verses
        cur_ids = [v["id"] for v in verses if v["t_start"] <= t < v["t_end"]]
        shown = []
        for vid in cur_ids:
            v = next(x for x in verses if x["id"] == vid)
            if v["texte_affiche"] is None or vid not in blocks:
                if vid in ctas or vid in ("s1_title", "s12_outro", "s12_outro_titre"):
                    shown.append(vid)
                continue
            vd = (v["t_end"] - v["t_start"])
            fin = (t - v["t_start"]) / vd
            fo = 0.12
            alpha = min(1.0, fin / fo, (1 - max(0.0, fin - 0.9)) / 0.1)
            shown.append(vid)
            active[vid] = alpha
        for vid in list(active):
            if vid not in cur_ids:
                del active[vid]

        frame = bg
        # titre intro
        if "s1_title" in cur_ids:
            fin = (t - 0) / 13.0
            a = min(1.0, fin / 0.12, (1 - max(0.0, fin - 0.85)) / 0.1)
            tl = fade_alpha(title_layer, a)
            frame.paste(tl, ((E.W - tl.width) // 2, 640), tl)
            al = fade_alpha(artist_layer, a)
            frame.paste(al, ((E.W - al.width) // 2, 640 + title_layer.height + 20), al)
        # blocs de paroles
        for vid in shown:
            if vid in ctas:
                st = ctas[vid]
                x = 240 if vid.startswith("s1") else 240
                y = 1050 if vid.startswith("s1") else 980
                fin = (t - next(x for x in verses if x["id"] == vid)["t_start"]) / \
                      max(0.01, next(x for x in verses if x["id"] == vid)["t_end"] -
                          next(x for x in verses if x["id"] == vid)["t_start"])
                a = min(1.0, fin / 0.12, (1 - max(0.0, fin - 0.9)) / 0.1)
                stl = fade_alpha(st, a)
                frame.paste(stl, (x, y), stl)
            elif vid in ("s12_outro", "s12_outro_titre"):
                fin = (t - 211.9) / (CLIP_DUR - 211.9)
                a = min(1.0, fin / 0.15)
                ml = fade_alpha(merci_layer, a)
                frame.paste(ml, ((E.W - ml.width) // 2, 780), ml)
                fl = fade_alpha(fin_layer, a)
                frame.paste(fl, ((E.W - fl.width) // 2, 780 + merci_layer.height + 30), fl)
            elif vid in blocks:
                b = blocks[vid]
                layer = b["layer"]
                wave_y = 7 * math.sin(2 * math.pi * t / 4.5)
                wave_x = 5 * math.sin(2 * math.pi * t / 7.0)
                x = int((E.W - layer.width) // 2 + wave_x)
                y = int(b["y"] + wave_y)
                alpha = active.get(vid, 1.0)
                frame.paste(fade_alpha(layer, alpha), (x, y), fade_alpha(layer, alpha))
                if b["trad"] is not None:
                    tl = b["trad"]
                    tx = int((E.W - tl.width) // 2 + wave_x)
                    ty = int(y + layer.height + 18)
                    frame.paste(fade_alpha(tl, alpha), (tx, ty), fade_alpha(tl, alpha))
        # badge animé (alternance fondu croisé)
        bidx = int(t // 4) % 2
        bl = badges[s][bidx]
        cf = (t % 4) / 4
        bl1 = fade_alpha(badges[s][0], 1 - cf)
        bl2 = fade_alpha(badges[s][1], cf)
        bx = E.MEDAILLE[0] - bl1.width // 2
        by = E.MEDAILLE[1] - bl1.height // 2
        frame.paste(bl1, (bx, by), bl1)
        frame.paste(bl2, (bx, by), bl2)
        # ensō progressif + cœur battant
        d = ImageDraw.Draw(frame)
        prog = min(1.0, t / CLIP_DUR)
        angle = 90 - 360 * prog
        head = math.radians(angle)
        cx, cy, r = E.MEDAILLE
        d.arc([cx - r, cy - r, cx + r, cy + r], start=90, end=angle,
              fill=INK_DORÉ + (255,), width=10)
        rm = float(rms[f]) if f < len(rms) else 0.0
        rm = min(1.0, rm / 0.25)
        hd = E.heart_dot(cx + r * math.cos(head), cy - r * math.sin(head),
                         14, INK_ROUGE + (255,), rm)
        frame.paste(hd, (int(cx + r * math.cos(head) - hd.width // 2),
                         int(cy - r * math.sin(head) - hd.height // 2)), hd)
        proc.stdin.write(frame.convert("RGB").tobytes())
        if f % 300 == 0:
            print(f"clip frame {f}/{n_frames} t={t:.1f}s", flush=True)
    proc.stdin.close()
    proc.wait()
    print("clip terminé, code", proc.returncode, flush=True)


def build_teaser(ffmpeg):
    print("=== BUILD TEASER 5:8 (signature curviligne) ===", flush=True)
    t0, t1 = TEASER_BOUNDS
    dur = t1 - t0
    n_frames = int(math.ceil(dur * E.FPS))
    data = E.load_map()
    refs = [v for v in data["verses"] if v.get("refrain") and v["t_start"] >= t0 - 1e-9
            and v["t_end"] <= t1 + 1e-9]
    scenes = load_scenes()
    scene6 = scenes[6]
    rms = audio_rms(ffmpeg, t0, t1, E.FPS)

    audio_cmd = ["-v", "quiet", "-ss", str(t0), "-t", str(dur),
                 "-i", str(AUDIO), "-c:a", "aac", "-b:a", "256k", "-map_metadata", "-1"]
    cmd = [ffmpeg, "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{E.W}x{E.H}",
           "-r", str(E.FPS), "-i", "-"] + audio_cmd + [
           "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", "23",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-movflags", "+faststart",
           "-fflags", "+bitexact", "-map_metadata", "-1", "-map_chapters", "-1",
           "-shortest", str(OUT_DIR / "teaser-im-not-afraid.mp4")]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    CX, CY, R = 550, 430, 250  # ensō signature
    total_chars = sum(len(v["texte_affiche"]) for v in refs)

    for f in range(n_frames):
        t = f / E.FPS
        p = t / dur
        # fond : scene 6, zoom lent, derive
        zoom = 1.038 + 0.004 * math.sin(2 * math.pi * t / 2.5)  # <= 4 %, marge ±21 px
        drift = tri(t, 2.0, 17) + tri(t, 1.1, 3)  # derive bornee dans la marge, vitesse constante
        frame = bg_frame(scene6, zoom, drift).convert("RGBA")
        d = ImageDraw.Draw(frame)
        # ensō signature : tourne a l'envers, se referme sur le dernier mot
        end_angle = 90 + 360 * p  # sens inverse
        d.arc([CX - R, CY - R, CX + R, CY + R], start=90, end=end_angle,
              fill=INK_DORÉ + (255,), width=12)
        # mots sur la courbe : repartie sur l'arc deja trace
        for v in refs:
            if not (v["t_start"] <= t0 + t < v["t_end"]):
                continue
            vs = (t0 + t - v["t_start"]) / max(1e-6, v["t_end"] - v["t_start"])
            fsize = 60
            font = E._font(fsize)
            text = v["texte_affiche"]
            total = len(text)
            i0 = int(vs * total)
            seg = text[i0:] if vs < 0.999 else text
            # position sur l'arc
            base = math.radians(end_angle)
            span = math.radians(30)
            for j, ch in enumerate(seg):
                if ch == " ":
                    continue
                frac = j / max(1, len(seg))
                a = base - span * frac - math.radians(90)
                x = CX + R * math.cos(a)
                y = CY - R * math.sin(a)
                g = E.glyph_layer(ch, fsize, "teaser|" + v["id"])
                tang = a + math.pi / 2
                g2 = g.rotate(math.degrees(tang), expand=True, resample=Image.BICUBIC)
                frame.paste(g2, (int(x - g2.width / 2), int(y - g2.height / 2)), g2)
        # traduction sous l'arc (ligne droite, halo)
        for v in refs:
            if v["t_start"] <= t0 + t < v["t_end"] and v.get("traduction"):
                tlayer, _ = E.render_translation(v["traduction"], 60, "teasertr|" + v["id"], bg=None)
                if tlayer:
                    frame.paste(tlayer, ((E.W - tlayer.width) // 2, 1080), tlayer)
        # badge classique (WTBW)
        bl, _ = E.fit_size("WTBW", "teaserbadge", bg=None)
        frame.paste(bl, (E.MEDAILLE[0] - bl.width // 2, E.MEDAILLE[1] - bl.height // 2), bl)
        # coeur en tete de tracé
        head = math.radians(end_angle)
        rm = min(1.0, float(rms[f]) / 0.25) if f < len(rms) else 0.0
        hd = E.heart_dot(CX + R * math.cos(head), CY - R * math.sin(head),
                         16, INK_ROUGE + (255,), rm)
        frame.paste(hd, (int(CX + R * math.cos(head) - hd.width // 2),
                         int(CY - R * math.sin(head) - hd.height // 2)), hd)
        proc.stdin.write(frame.convert("RGB").tobytes())
        if f % 150 == 0:
            print(f"teaser frame {f}/{n_frames} t={t:.1f}s", flush=True)
    proc.stdin.close()
    proc.wait()
    print("teaser terminé, code", proc.returncode, flush=True)


if __name__ == "__main__":
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    OUT_DIR.mkdir(exist_ok=True)
    mode = sys.argv[1] if len(sys.argv) > 1 else "clip"
    if mode == "clip":
        build_clip(ffmpeg)
    elif mode == "teaser":
        build_teaser(ffmpeg)
