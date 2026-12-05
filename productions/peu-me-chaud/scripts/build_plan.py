#!/usr/bin/env python3
"""Contrat des vers et plan des 17 scènes récupérées pour Peu me chaud."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def tc(s):
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", s)
    return int(m.group(1))*60 + float(m.group(2)), m.group(3)

raw = []
for line in (ROOT/"paroles-source.txt").read_text(encoding="utf-8").splitlines():
    if re.match(r"\[\d+:", line):
        t, text = tc(line)
        raw.append({"debut_source": round(t, 3), "texte_source": text})

# 30 scenes, ancre comprise. Les numeros correspondent aux fichiers scene-XX.png.
scenes = [
 ("Chambre nocturne, veilleuse chaude, personnage assis au bord du lit, regard camera, calme melancolique"),
 ("Meme chambre, gros plan serre, visage fatigue mais digne, lumiere ambre douce"),
 ("Couloir sombre d'appartement, personnage adosse au mur, solitude, lumiere bleue et ambre"),
 ("Toit de ville africaine la nuit, personnage debout de trois quarts, vent leger, expression retenue"),
 ("Rue nocturne apres la pluie, reflets dores, personnage qui marche lentement, visage visible"),
 ("Chambre avant l'aube, miroir sans reflet lisible, personnage de profil, masque emotionnel"),
 ("Gros plan visage, larme retenue, eclairage chaude lateral, fond sombre"),
 ("Personnage pres d'une fenetre, pluie fine, lumiere neon douce, regard perdu"),
 ("Salle de bain sombre, personnage devant le miroir, visage fatigue, lumiere blanche attenuee"),
 ("Cuisine nocturne, personnage assis seul a une table, lumiere suspendue chaude"),
 ("Ruelle urbaine nocturne, personnage immobile, silhouettes floues tres loin, visage clair"),
 ("Toit au petit matin, personnage assis, ciel bleu profond et premier liseré dore"),
 ("Chambre, personnage qui esquisse un sourire malgre la tristesse, lumiere douce"),
 ("Piste de danse vide, personnage au centre, geste de danse retenu, projecteurs ambres"),
 ("Ruines poetiques d'une ancienne cour, personnage debout, poussiere doree, dignite"),
 ("Gros plan visage avec fine fissure de lumiere sur le cote, metaphore du masque, sans masque reel"),
 ("Armure symbolique d'ombre derriere le personnage, sans texte, visage humain visible"),
 ("Personnage sous un porche, pluie, attente silencieuse, lumiere chaude"),
 ("Face camera, expression interrogeante, fond nuit urbaine flou, gros plan"),
 ("Visage epuise, regard direct, lumiere rasante, emotion sincere"),
 ("Profil dans l'obscurite, un seul contour dore, retenue"),
 ("Personnage qui hausse doucement les epaules, petit sourire triste, chambre"),
 ("Retour au refrain, personnage de face, energie un peu plus forte, poing pres du coeur"),
 ("Meme energie, plan rapproche, regard camera, lumiere chaude"),
 ("Personnage qui essuie discretement une larme, sourire fragile"),
 ("Personnage debout dans la lumiere d'une porte ouverte, solitude apaisee"),
 ("Marche dans la ville a l'aube, pas plus assurés, expression apaisee"),
 ("Toit au lever du soleil, personnage de dos legerement tourne, visage de trois quarts visible"),
 ("Portrait final serre, regard camera, lumiere doree, espoir discret"),
 ("Plan large final, personnage seul sous le ciel de l'aube, petite silhouette mais visage visible, espace calme"),
]

# Affectation héritée réduite aux 17 scènes récupérées ; répétitions intentionnelles.
mapping = [
 0,1,2,3,4,5,6,7, 8,9,10,11,12,13,14,15,16,17,18,19,
 22,23,24,25,8,12,13,14,15,16,17,18,19,20,21,2,3,4,5,22,
 23,24,25,22,23,24,27,26,28,29,
]
mapping = [scene % 17 for scene in mapping]
scenes = scenes[:17]
assert len(mapping) == len(raw), (len(mapping), len(raw))

verses=[]
for i,(v,sc) in enumerate(zip(raw,mapping)):
    end = raw[i+1]["debut_source"] if i+1 < len(raw) else None
    verses.append({
        "i": i,
        "debut_source": v["debut_source"],
        "fin": end,
        "texte_source": v["texte_source"],
        "texte_affiche": "WTBW" if v["texte_source"].startswith("Wolof TechStein") else v["texte_source"],
        "image": f"fonds/scene-{sc:02d}.png",
        "scene": sc,
        "description_scene": scenes[sc],
        "disponible": (ROOT/f"fonds/scene-{sc:02d}.png").is_file(),
        "reprise": mapping[:i].count(sc) > 0,
        "statut_controle": "provisoire — fin issue du vers suivant, écoute non effectuée"
    })

(ROOT/"verses_map.json").write_text(json.dumps({
    "titre": "Peu me chaud", "artiste": "Dsky", "signature_affichee": "WTBW",
    "audio_maitre": "master-source.mp3", "duree_source_indiquee": 144.0,
    "calage": "provisoire — bornes de fin non vérifiées à l'écoute",
    "nombre_images_demande": 25, "nombre_images_disponibles": 17, "ancre": "fonds/scene-00.png",
    "innovation": "Encre Contraste Vérifiée",
    "vers": verses
}, ensure_ascii=False, indent=2), encoding="utf-8")

plan = {"style": "personnage anime premium, fidele aux references, expressions adaptees", "ancre": 0,
        "images": [{"scene": i, "fichier": f"fonds/scene-{i:02d}.png", "description": d,
                    "vers": [v["i"] for v in verses if v["scene"] == i]} for i,d in enumerate(scenes)]}
(ROOT/"plan-scenes.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")

md = ["# CARTE DES VERS — PEU ME CHAUD · DSKY", "", "Calage **provisoire** : fins reprises du début du vers suivant, sans validation d'écoute. `disponible` est recalculé depuis les fichiers.", "", "| i | début | fin | affiché | scène | dispo | statut |", "|---|---:|---:|---|---:|---|---|"]
for v in verses:
    md.append(f"| {v['i']} | {v['debut_source']:.2f} | {v['fin'] if v['fin'] is not None else 'null'} | {v['texte_affiche']} | {v['scene']:02d} | {'oui' if v['disponible'] else 'non'} | provisoire |")
(ROOT/"CARTE-VERS.md").write_text("\n".join(md)+"\n", encoding="utf-8")
print(f"{len(verses)} vers, {len(scenes)} scenes, {sum(v['disponible'] for v in verses)} affectations disponibles")
