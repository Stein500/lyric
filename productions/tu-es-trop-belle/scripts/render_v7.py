#!/usr/bin/env python3
"""render_v7.py — rendu clip / teaser / planche (v7.7 §10/§11).

Modes :
  --smoke                     portes §7.0 (largeurs, chevauchements) + 3 frames témoins (§7.2)
  --out F.mp4 --start A --end B   rendu muet A→B s (30 i/s) ; clip = 0→210.08, teaser = 300 frames
  --planche                   planche de contrôle de tous les vers affichés
L'audio est muxé à part (jamais généré) — voir le bloc de livraison.
"""
import argparse, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from lyric_v7 import Engine, planche, W, H, FPS, PROD
import imageio_ffmpeg

def ffmpeg_bin():
    return imageio_ffmpeg.get_ffmpeg_exe()

def smoke(engine):
    print("=== portes §7.0 ===")
    bad = 0
    maxw = 0
    for i, blk in sorted(engine.blocks.items()):
        maxw = max(maxw, blk.width_measured)
        flag = ""
        if blk.width_measured > 740:
            flag += " LARGEUR>740"
        if blk.max_overlap > 0:
            flag += f" CHEVAUCHEMENT={blk.max_overlap:.1f}"
        if flag:
            bad += 1
            print(f"  v{i:02d} {blk.width_measured:.0f}px{flag}")
    print(f"  largeur max mesurée = {maxw:.0f}px (seuil 740) · vers fautifs = {bad}")
    # pilules
    for i, p in sorted(engine.pilules.items()):
        ok = "OK" if p.total <= 740 else "TROP LARGE"
        print(f"  pilule v{i:02d}: {p.total:.0f}px {ok}")
    print("=== frames témoins (§7.2 encre adaptative) ===")
    os.makedirs(os.path.join(PROD, "chk"), exist_ok=True)
    for t, name in ((15.0, "smoke-fond-sombre"), (140.5, "smoke-fond-clair"), (163.0, "smoke-refrain")):
        img = engine.frame(t)
        img.save(os.path.join(PROD, "chk", name + ".png"))
        print(f"  t={t} -> chk/{name}.png")
    for row in engine.ink_table():
        print("  encre:", row)
    return bad

def render(engine, out, t0, t1):
    n = round((t1 - t0) * FPS)
    cmd = [ffmpeg_bin(), "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-r", str(FPS), "-an",
           "-metadata", "title=", "-metadata", "artist=", "-metadata", "comment=",
           out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        t = t0 + k / FPS
        p.stdin.write(engine.frame(t).tobytes())
        if k % 300 == 0:
            print(f"  frame {k}/{n} t={t:.2f}s", flush=True)
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        raise SystemExit("ffmpeg encode failed")
    print(f"render -> {out} ({n} frames, {(t1-t0):.2f}s)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--planche", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    args = ap.parse_args()
    engine = Engine()
    if args.smoke:
        sys.exit(1 if smoke(engine) else 0)
    if args.planche:
        sz = planche(engine, os.path.join(PROD, "CONTROLE-V7-paroles.jpg"))
        print("planche:", sz)
        return
    if args.out:
        render(engine, args.out, args.start, args.end or engine.map["duree_clip"])

if __name__ == "__main__":
    main()
