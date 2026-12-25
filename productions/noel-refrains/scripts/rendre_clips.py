#!/usr/bin/env python3
"""Rend les clips complets des deux chansons en 5:9 (1080 x 1944), 30 i/s.

Le mode réutilise les scènes normalisées et les calques du renderer des refrains,
mais couvre toute la durée décodée de chaque maître. Les 10 images sont réutilisées
sur tout le clip ; les substitutions réservées au refrain ne s'appliquent pas ici.
Le crédit technique masqué dans verses_map.json n'est jamais rendu.

Usage :
  python scripts/rendre_clips.py --song all --temoins
  python scripts/rendre_clips.py --song all
"""
import argparse
import json
import math
from pathlib import Path

import cv2
import numpy as np

import moteur
from rendre_refrains import (
    BASE, CFG, F, FPS, SR, VISAGES, W, H, VERSES,
    RefrainFilm, SceneBook, badge_blocks, decode_audio, source,
)

OUTRO = float(CFG.get("clip_outro_seconds", 5.0))
MOVEMENTS = ["avance", "recule", "gauche", "droite", "monte", "descend", "diagonale"]
TRANSITIONS = ["fondu", "iris", "diagonale"]


def plans_complets(song: dict, duration: float) -> list[dict]:
    """Répartit les 10 scènes sur tout le clip, sans modifier les plans du refrain."""
    count = song["scenes"]["count"]
    bounds = [round(duration * i / count, 3) for i in range(count + 1)]
    bounds[-1] = round(duration, 3)
    plans = []
    for i in range(count):
        plans.append({
            "debut": bounds[i],
            "fin": bounds[i + 1],
            "scene": f"{i + 1:02d}",
            "mouvement": MOVEMENTS[i % len(MOVEMENTS)],
            "transition": TRANSITIONS[i % len(TRANSITIONS)],
        })
    return plans


def carte_texte(texte: str, taille: int, graine: int):
    """Construit un titre court et réduit sa taille si sa largeur dépasse la zone sûre."""
    for size in range(taille, 47, -4):
        block = moteur.Bloc([(texte, size, 0)], size, .8, graine, 1.0)
        if block.largeur <= 740:
            return block
    return block


class ClipFilm(RefrainFilm):
    """Film complet ; les méthodes de dessin restent celles des refrains validés."""

    def __init__(self, song: dict, allow_partial: bool = False):
        self.song = song
        self.slug = song["slug"]
        self.title = song["title"]
        self.start = 0.0
        self.F = F
        self.book = SceneBook(song, allow_partial)
        # Les substitutions 03→02 / 05→02 sont propres au refrain seulement.
        self.book.substitutions = {}
        self.book.resolved = {}
        self.allow_partial = allow_partial
        self.visages = VISAGES.get(self.slug, {})

        master = decode_audio(source(song["source_audio_pattern"]))
        self.audio_duration = len(master) / SR
        self.outro = OUTRO
        self.end = self.audio_duration + self.outro
        self.duration = self.end
        self.plans = plans_complets(song, self.duration)
        self.vers = []
        for original in VERSES[self.slug]:
            if not original.get("texte_affiche") or original.get("masque"):
                continue
            if original["debut"] >= self.audio_duration:
                continue
            verse = dict(original)
            verse["fin"] = min(float(verse["fin"]), self.audio_duration)
            if verse["fin"] > verse["debut"]:
                self.vers.append(verse)

        self.medailles = {}
        for side, center in (("droite", (900, 236)), ("gauche", (180, 236))):
            format_side = dict(F)
            format_side["med"] = center
            medallion = moteur.Medaille(format_side, noms=("WTBW", "WTBW"))
            medallion.blocs = badge_blocks(self.title, self.slug)
            self.medailles[side] = medallion
        self.D = moteur.Decor(F, graine=17 if self.slug == "bells-of-joy" else 29)
        for petal in self.D.p:
            petal["c"] = [(255, 243, 218), (255, 197, 66), (255, 250, 229)][int(petal["t"]) % 3]
        self._make_transition_masks()

        self.n = math.ceil(self.duration * FPS - 1e-6)
        ech = round(self.n * SR / FPS)
        if len(master) >= ech:
            self.pcm = master[:ech].copy()
        else:
            self.pcm = np.pad(master, ((0, ech - len(master)), (0, 0)))
        self.niveau, self.coup = moteur.enveloppe(self.pcm, self.n + 1)
        self.textes = []
        self.rapport = []
        self.preparer()
        self.cartes = self.preparer_cartes()

    def preparer_cartes(self) -> list[dict]:
        """Ajoute un titre d'ouverture bref et une carte de fin de 5 s."""
        cards = []
        first = min((v["debut"] for v in self.vers), default=self.audio_duration)
        intro_end = min(6.0, max(0.0, first - .25))
        if intro_end > .5:
            cards.append(self.make_carte(self.title, 0.0, intro_end, 810))
        cards.append(self.make_carte("MERCI · WTBW", self.audio_duration + .10, self.duration, 811))
        return cards

    def make_carte(self, text: str, a: float, b: float, seed: int) -> dict:
        block = carte_texte(text, 104, seed)
        menton = self.menton_for(a, b)
        available = F["bas"] - menton - 46
        # Réduit le titre si une boîte de visage basse laisse peu de hauteur.
        while block.hauteur > available and block.taille > 48:
            block = carte_texte(text, block.taille - 4, seed)
        if block.hauteur > available:
            raise RuntimeError(f"Carte trop haute pour {self.slug}: {block.hauteur} > {available}")
        cy = min(
            max(menton + 46 + block.hauteur / 2, F["vise"]),
            F["bas"] - block.hauteur / 2,
        )
        ink = self.measure_ink(block, W / 2, cy, np.linspace(a + .05, b - .05, 3))
        return dict(a=a, b=b, bl=block, cx=W / 2, cy=cy, ink=ink, defil=0.0)

    def image(self, i: int) -> np.ndarray:
        image = super().image(i)
        t = self.start + i / FPS
        for card in self.cartes:
            self.poser_texte(image, card, t)
        return image

    def write_qa(self, suffix: str = ""):
        report = {
            "song": self.slug,
            "kind": "clip_complet",
            "format": "5:9",
            "dimensions": [W, H],
            "fps": FPS,
            "audio_duree_decodee": round(self.audio_duration, 6),
            "outro_duree": self.outro,
            "duree_clip": round(self.duration, 6),
            "images_prevues": self.n,
            "scenes_disponibles": len(self.book.images),
            "scenes_requises": self.book.expected,
            "substituts_qa": self.book.substituts,
            "scenes_utilisees": [p["scene"] for p in self.plans],
            "medaille_touche_visage": self.medaille_touche_visage,
            "medaille_choix": self.medaille_choix,
            "vers": self.rapport,
            "cartes": [
                {"debut": round(c["a"], 3), "fin": round(c["b"], 3),
                 "taille": c["bl"].taille, "largeur": c["bl"].largeur,
                 "hauteur": c["bl"].hauteur, "centre_y": round(c["cy"], 1)}
                for c in self.cartes
            ],
            "audio_non_ecoute": True,
            "ocr": "non mesuré",
            "suffix": suffix,
        }
        path = BASE / f"qa/lisibilite-clip-{self.slug}{suffix}.json"
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return path

    def temoins(self):
        """Échantillonne chaque plan, l'ouverture et la carte de fin."""
        folder = BASE / "qa/temoins-clips" / self.slug
        folder.mkdir(parents=True, exist_ok=True)
        samples = [(f"plan-{p['scene']}", (p["debut"] + p["fin"]) / 2) for p in self.plans]
        samples += [("intro", min(.5, self.duration / 2)), ("outro", self.audio_duration + 2.5)]
        for name, t in samples:
            i = max(0, min(self.n - 1, round(t * FPS)))
            image = self.image(i)
            path = folder / f"{name}.jpg"
            cv2.imwrite(str(path), cv2.cvtColor(image, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
            print(f"témoin complet {path.name}")
        self.write_qa("-temoins")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--song", default="all", choices=["all"] + [s["slug"] for s in CFG["songs"]])
    parser.add_argument("--temoins", action="store_true")
    parser.add_argument("--qa-partial", action="store_true")
    args = parser.parse_args()
    songs = CFG["songs"] if args.song == "all" else [s for s in CFG["songs"] if s["slug"] == args.song]
    for song in songs:
        film = ClipFilm(song, allow_partial=args.qa_partial)
        if args.temoins:
            film.temoins()
        else:
            film.render(BASE / "livrables" / f"clip-{song['slug']}-5x9.mp4")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
