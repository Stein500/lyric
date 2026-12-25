#!/usr/bin/env python3
"""Rend les refrains seuls des deux chansons en 5:9 (1080 x 1944), 30 i/s.

Réutilise le moteur du projet : Caveat 700, écriture bornée, halo solide, encre P10/P90,
médaille ensō, badge et décor. Les paroles sont un calque séparé ; les crédits sont filtrés.

Usage :
  python scripts/rendre_refrains.py --song all --temoins --qa-partial
  python scripts/rendre_refrains.py --song all
"""
import argparse
import json
import math
import subprocess
import tempfile
import time
import wave
from pathlib import Path

import cv2
import numpy as np

import moteur
from finaliser import finaliser

BASE = Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
CFG = json.loads((BASE / "production.json").read_text(encoding="utf-8"))
VERSES = json.loads((BASE / "verses_map.json").read_text(encoding="utf-8"))
PLANS = json.loads((BASE / "plans.json").read_text(encoding="utf-8"))
VISAGES = json.loads((BASE / "visages.json").read_text(encoding="utf-8"))

W, H = CFG["formats"]["5x9"]
FPS = CFG["fps"]
SR = 48000
F = dict(W=W, H=H, haut=144, bas=1810, med=(900, 236), R=64, zoom=(1.00, 1.04), vise=1450)
moteur.FORMATS["5x9"] = F
moteur.SRC_W, moteur.SRC_H = W, H


def source(pattern: str) -> Path:
    found = list(RACINE.glob(pattern))
    if len(found) != 1:
        raise RuntimeError(f"Motif source non unique : {pattern} -> {len(found)} fichiers")
    return found[0]


def decode_audio(path: Path) -> np.ndarray:
    result = subprocess.run(
        [moteur.FF, "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "s16le", "-"],
        capture_output=True, check=True,
    )
    return np.frombuffer(result.stdout, np.int16).reshape(-1, 2)


def badge_blocks(title: str, slug: str):
    wtbw = moteur.Bloc([("WTBW", 52, 0)], 52, .9, 40, 1.1)
    if slug == "bells-of-joy":
        lines, size = [("Bells of", 40, 0), ("Joy", 40, 0)], 40
    else:
        lines, size = [("Beat wê", 38, 0), ("ce soir", 38, 0)], 38
    title_block = moteur.Bloc(lines, size, .9, 41, 1.1)
    return [wtbw, title_block]


class SceneBook:
    def __init__(self, song: dict, allow_partial: bool):
        self.song = song
        self.allow_partial = allow_partial
        folder = BASE / song["scenes"]["normalized_folder"]
        self.images = {}
        for path in sorted(folder.glob("scene-*.jpg")):
            scene = path.name.split("-")[1].split(".")[0]
            image = cv2.imread(str(path), cv2.IMREAD_COLOR)
            if image is None or image.shape[:2] != (H, W):
                raise RuntimeError(f"Image normalisée illisible ou mauvaise dimensions : {path.name}")
            self.images[scene] = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        self.expected = song["scenes"]["count"]
        self.substituts = 0
        self.substitutions = song.get("refrain_scene_substitutions", {})
        self.resolved = {}
        self.fallbacks = set()
        if len(self.images) != self.expected and not allow_partial:
            raise RuntimeError(f"{song['slug']} : {len(self.images)}/{self.expected} images normalisées ; salve incomplète")
        if not self.images:
            raise RuntimeError(f"{song['slug']} : aucune image normalisée")

    def resolve(self, scene: str) -> str:
        if scene in self.resolved:
            return self.resolved[scene]
        target = self.substitutions.get(scene, scene)
        if target not in self.images:
            if not self.allow_partial:
                raise RuntimeError(f"Scène manquante : {scene} -> {target}")
            available = sorted(self.images)
            target = available[(int(scene) - 1) % len(available)]
            self.fallbacks.add(scene)
        self.resolved[scene] = target
        if target != scene:
            self.substituts += 1
        return target

    def image(self, scene: str) -> np.ndarray:
        return self.images[self.resolve(scene)]


class RefrainFilm:
    def __init__(self, song: dict, allow_partial: bool = False):
        self.song = song
        self.slug = song["slug"]
        self.title = song["title"]
        self.start = float(song["refrain"]["debut"])
        self.end = float(song["refrain"]["fin"])
        self.duration = self.end - self.start
        self.F = F
        self.book = SceneBook(song, allow_partial)
        self.allow_partial = allow_partial
        self.visages = VISAGES.get(self.slug, {})
        self.plans = [dict(p) for p in PLANS[self.slug]]
        self.vers = [v for v in VERSES[self.slug] if v.get("refrain") and v.get("texte_affiche")]
        self.medailles = {}
        for side, center in (("droite", (900, 236)), ("gauche", (180, 236))):
            format_side = dict(F)
            format_side["med"] = center
            medallion = moteur.Medaille(format_side, noms=("WTBW", "WTBW"))
            medallion.blocs = badge_blocks(self.title, self.slug)
            self.medailles[side] = medallion
        self.D = moteur.Decor(F, graine=17 if self.slug == "bells-of-joy" else 29)
        for p in self.D.p:
            p["c"] = [(255, 243, 218), (255, 197, 66), (255, 250, 229)][int(p["t"]) % 3]
        self._make_transition_masks()
        full = decode_audio(source(song["source_audio_pattern"]))
        a0, a1 = round(self.start * SR), round(self.end * SR)
        self.pcm = full[a0:a1].copy()
        fade_in, fade_out = int(.020 * SR), int(.080 * SR)
        if len(self.pcm) > fade_in + fade_out:
            self.pcm[:fade_in] = (self.pcm[:fade_in].astype(np.float32) * np.linspace(0, 1, fade_in)[:, None]).astype(np.int16)
            self.pcm[-fade_out:] = (self.pcm[-fade_out:].astype(np.float32) * np.linspace(1, 0, fade_out)[:, None]).astype(np.int16)
        self.n = math.ceil(self.duration * FPS - 1e-6)
        ech = round(self.n * SR / FPS)
        if len(self.pcm) >= ech:
            self.pcm = self.pcm[:ech]
        else:
            self.pcm = np.pad(self.pcm, ((0, ech - len(self.pcm)), (0, 0)))
        self.niveau, self.coup = moteur.enveloppe(self.pcm, self.n + 1)
        self.textes = []
        self.rapport = []
        self.preparer()

    def _make_transition_masks(self):
        yy, xx = np.mgrid[:H // 4, :W // 4].astype(np.float32)
        self.iris = np.hypot(xx - W / 8, yy - H * .36 / 4) * 4
        self.diag = (xx * .8 + yy) * 4 / (W * .8 + H)

    def plan_at(self, t: float) -> tuple[int, dict]:
        i = max(k for k, p in enumerate(self.plans) if p["debut"] <= t + 1e-6)
        return i, self.plans[i]

    def camera(self, p: dict, t: float):
        u = float(np.clip((t - p["debut"]) / max(.001, p["fin"] - p["debut"]), 0, 1))
        move = p.get("mouvement", "avance")
        if move == "avance":
            z = 1.00 + .04 * u
        elif move == "recule":
            z = 1.04 - .04 * u
        else:
            z = 1.02 + .01 * math.sin(math.pi * u)
        lw, lh = W / z, H / z
        max_x, max_y = (W - lw) / 2, (H - lh) / 2
        cx, cy = W / 2, H / 2
        if move == "gauche":
            cx += .80 * max_x * (1 - 2 * u)
        elif move == "droite":
            cx += .80 * max_x * (2 * u - 1)
        elif move == "monte":
            cy += .65 * max_y * (2 * u - 1)
        elif move == "descend":
            cy += .65 * max_y * (1 - 2 * u)
        elif move == "diagonale":
            cx += .55 * max_x * (2 * u - 1)
            cy += .45 * max_y * (1 - 2 * u)
        sx = float(np.clip(cx - lw / 2, 0, W - lw))
        sy = float(np.clip(cy - lh / 2, 0, H - lh))
        return z, sx, sy

    def render_scene(self, p: dict, t: float) -> np.ndarray:
        z, sx, sy = self.camera(p, t)
        matrix = np.float32([[1 / z, 0, sx], [0, 1 / z, sy]])
        return cv2.warpAffine(
            self.book.image(p["scene"]), matrix, (W, H),
            flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
            borderMode=cv2.BORDER_REPLICATE,
        )

    def scene(self, t: float, transitions: bool = True) -> np.ndarray:
        i, p = self.plan_at(t)
        d = .24
        a = b = None
        if transitions and i + 1 < len(self.plans) and p["fin"] - t < d:
            a, b, u = p, self.plans[i + 1], (t - p["fin"] + d) / (2 * d)
        elif transitions and i and t - p["debut"] < d:
            a, b, u = self.plans[i - 1], p, (t - p["debut"] + d) / (2 * d)
        if a is None:
            return self.render_scene(p, t)
        A, B = self.render_scene(a, t), self.render_scene(b, t)
        u = float(moteur.lisse(u))
        kind = b.get("transition", "fondu")
        if kind == "fondu":
            return cv2.addWeighted(A, 1 - u, B, u, 0)
        if kind == "iris":
            radius = u * float(self.iris.max()) * 1.15
            mask = np.clip((radius - self.iris) / 90 + .5, 0, 1)
        else:
            mask = np.clip((u * 1.35 - self.diag) / .22, 0, 1)
        mask = cv2.resize(mask, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        return np.clip(B * mask + A * (1 - mask), 0, 255).astype(np.uint8)

    def faces_on_screen(self, p: dict, t: float):
        z, sx, sy = self.camera(p, t)
        # Tant qu'une boîte n'a pas été relevée, on réserve prudemment la zone basse.
        # Cette boîte conservatrice ne touche pas la médaille haute.
        scene = self.book.resolve(p["scene"])
        if p["scene"] in self.book.fallbacks:
            boxes = [[0.0, 0.32, 1.0, 0.68]]
        else:
            boxes = self.visages.get(scene) or [[0.0, 0.32, 1.0, 0.68]]
        result = []
        for box in boxes:
            result.append((
                (box[0] * W - sx) * z, (box[1] * H - sy) * z,
                (box[2] * W - sx) * z, (box[3] * H - sy) * z,
            ))
        return result

    def faces_at(self, t: float):
        result = []
        for p in self.plans:
            if p["debut"] - .3 <= t < p["fin"] + .3:
                result += self.faces_on_screen(p, t)
        return result

    def menton_for(self, a: float, b: float) -> float:
        bottoms = []
        for t in np.linspace(a + .02, b - .02, 5):
            for box in self.faces_at(float(t)):
                bottoms.append(box[3])
        return max(1230.0, max(bottoms, default=0) + 42)

    def measure_ink(self, block, cx: float, cy: float, times):
        mask = np.maximum(*block.masques(None)) > 128
        ys, xs = np.nonzero(mask)
        x0 = int(cx - (block.bx0 + block.bx1) / 2)
        y0 = int(cy - (block.by0 + block.by1) / 2)
        X = np.clip(xs + x0, 0, W - 1)
        Y = np.clip(ys + y0, 0, H - 1)
        pixels = [self.scene(float(t), False)[Y, X] for t in times]
        return moteur.choisir_encre(np.concatenate(pixels))

    def preparer(self):
        for i, v in enumerate(self.vers):
            a, b = v["debut"], v["fin"]
            menton = self.menton_for(a, b)
            defil = 70.0
            available = F["bas"] - menton - 46 - defil
            # Sur les plans complets, certains visages sont bas : on supprime le
            # défilement plutôt que de faire passer les lettres sur un visage.
            if available < 180:
                defil = 0.0
                available = F["bas"] - menton - 46
            if available < 120:
                raise RuntimeError(f"Zone paroles trop petite pour {v['id']} : {available:.0f} px")
            block = moteur.composer(v["texte_affiche"], v.get("traduction"), available, v.get("refrain", True), 1000 + i)
            cy = min(
                max(menton + 46 + block.hauteur / 2, F["vise"]),
                F["bas"] - defil - block.hauteur / 2,
            )
            ink = self.measure_ink(block, W / 2, cy, np.linspace(a + .08, b - .08, 3))
            item = dict(v=v, a=a, b=b, bl=block, cx=W / 2, cy=cy, ink=ink, defil=defil)
            self.textes.append(item)
            self.rapport.append({
                "id": v["id"], "texte": v["texte_affiche"], "traduction": v.get("traduction"),
                "taille": block.taille, "largeur_mesuree": block.largeur, "hauteur": block.hauteur,
                "centre_y": round(cy, 1), "debut_y": round(cy + defil - block.hauteur / 2, 1),
                "fin_y": round(cy + block.hauteur / 2, 1), "menton_releve": round(menton, 1),
                "encre": ink["nom"], "halo": ink["halo"],
                **{k: round(ink[k], 3) for k in (
                    "l_moy", "l_p10", "l_p25", "l_p90", "c_encre_halo", "c_trad_halo",
                    "sep_p10", "sep_p90", "c_encre_fond_p25"
                )},
            })
        self.medaille_touche_visage = []
        self.medaille_choix = {}
        for p in self.plans:
            times = np.linspace(p["debut"], p["fin"], 5)
            collisions = {}
            for side, medallion in self.medailles.items():
                box = medallion.boite
                touched = False
                for t in times:
                    for face in self.faces_on_screen(p, float(t)):
                        if face[0] < box[2] and face[2] > box[0] and face[1] < box[3] and face[3] > box[1]:
                            touched = True
                collisions[side] = touched
            safe = [side for side in ("droite", "gauche") if not collisions[side]]
            side = safe[0] if safe else min(collisions, key=collisions.get)
            p["medaille"] = side
            p["touche"] = collisions[side]
            self.medaille_choix[p["scene"]] = side
            if p["touche"]:
                self.medaille_touche_visage.append(p["scene"])
            medallion = self.medailles[side]
            mask = medallion.disque > .5
            ys, xs = np.nonzero(mask)
            x0, y0 = medallion.cx - medallion.n // 2, medallion.cy - medallion.n // 2
            mid = (p["debut"] + p["fin"]) / 2
            image = self.render_scene(p, mid)
            p["ink"] = moteur.choisir_encre(image[ys[::7] + y0, xs[::7] + x0])

    def poser_texte(self, image: np.ndarray, item: dict, t: float):
        a, b = item["a"], item["b"]
        if not a <= t < b:
            return
        duration = b - a
        enter = float(np.clip(.12 * duration, .16, .38))
        leave = float(np.clip(.10 * duration, .12, .30))
        alpha = float(moteur.lisse((t - a) / enter)) * float(1 - moteur.lisse((t - (b - leave)) / leave))
        u = float(np.clip((t - a) / duration, 0, 1))
        cy = item["cy"] + item["defil"] * (1 - u)
        cx = item["cx"] + 7 * math.sin(2 * math.pi * .09 * t)
        item["bl"].peindre(
            image, cx, cy, item["ink"], t, alpha=alpha,
            entree=float(np.clip((t - a) / (enter * 1.5), 0, 1)),
        )

    def image(self, i: int) -> np.ndarray:
        t = self.start + i / FPS
        image = self.scene(t)
        k = min(int(round(i)), len(self.coup) - 1)
        self.D.dessiner(image, t, float(self.niveau[k]), float(self.coup[k]), self.faces_at(t))
        progress = float(np.clip((t - self.start) / self.duration, 0, 1))
        _, plan = self.plan_at(t)
        medallion = self.medailles[plan.get("medaille", "droite")]
        medallion.dessiner(image, progress, t, plan["ink"], float(self.coup[k]))
        for item in self.textes:
            self.poser_texte(image, item, t)
        return image

    def write_qa(self, suffix: str = ""):
        report = {
            "song": self.slug,
            "format": "5:9",
            "dimensions": [W, H],
            "fps": FPS,
            "refrain_source": [self.start, self.end],
            "duree_refrain": round(self.duration, 3),
            "images_prevues": self.n,
            "scenes_disponibles": len(self.book.images),
            "scenes_requises": self.book.expected,
            "substituts_qa": self.book.substituts,
            "medaille_touche_visage": self.medaille_touche_visage,
            "medaille_choix": self.medaille_choix,
            "vers": self.rapport,
            "audio_non_ecoute": True,
            "ocr": "non mesuré",
            "suffix": suffix,
        }
        path = BASE / f"qa/lisibilite-{self.slug}{suffix}.json"
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return path

    def temoins(self):
        folder = BASE / "qa/temoins" / self.slug
        folder.mkdir(parents=True, exist_ok=True)
        for item in self.textes:
            t = (item["a"] + item["b"]) / 2
            i = max(0, min(self.n - 1, round((t - self.start) * FPS)))
            image = self.image(i)
            path = folder / f"{item['v']['id']}.jpg"
            cv2.imwrite(str(path), cv2.cvtColor(image, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
            print(f"témoin {path.name}")
        self.write_qa("-temoins")

    def render(self, output: Path):
        if self.allow_partial or len(self.book.images) != self.book.expected:
            raise RuntimeError("Rendu final refusé tant que la salve de 10 images est incomplète")
        output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            wav = Path(tmp.name)
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(self.pcm.astype(np.int16).tobytes())
        cmd = [
            moteur.FF, "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-i", str(wav), "-map", "0:v", "-map", "1:a", "-map_metadata", "-1", "-map_chapters", "-1",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1",
            "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", "27",
            "-maxrate", "4M", "-bufsize", "8M", "-profile:v", "high", "-threads", "2",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-bsf:v", "filter_units=remove_types=6", "-c:a", "aac", "-b:a", "256k", "-frames:v", str(self.n),
            "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact",
            "-metadata:s:v", "handler_name=", "-metadata:s:a", "handler_name=", "-movflags", "+faststart", str(output),
        ]
        started = time.time()
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        try:
            for i in range(self.n):
                process.stdin.write(self.image(i).tobytes())
                if i % 150 == 149:
                    print(f"{self.slug}: {i + 1}/{self.n} images ({(i + 1) / max(.1, time.time() - started):.1f} i/s)", flush=True)
            process.stdin.close()
            if process.wait() != 0:
                raise RuntimeError("ffmpeg a échoué")
        finally:
            if process.poll() is None:
                process.kill()
            wav.unlink(missing_ok=True)
        finaliser(str(output))
        self.write_qa()
        print(f"fini {output} ({output.stat().st_size // 1024} Ko, {time.time() - started:.0f} s)")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--song", default="all", choices=["all"] + [s["slug"] for s in CFG["songs"]])
    parser.add_argument("--temoins", action="store_true")
    parser.add_argument("--qa-partial", action="store_true")
    args = parser.parse_args()
    songs = CFG["songs"] if args.song == "all" else [s for s in CFG["songs"] if s["slug"] == args.song]
    for song in songs:
        film = RefrainFilm(song, allow_partial=args.qa_partial)
        if args.temoins:
            film.temoins()
        else:
            film.render(BASE / "livrables" / f"refrain-{song['slug']}-5x9.mp4")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
