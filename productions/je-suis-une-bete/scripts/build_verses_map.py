#!/usr/bin/env python3
"""Construit verses_map.json et CARTE-VERS.md depuis Je suis une bête.txt et les fichiers réels."""
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
PROD = os.path.join(ROOT, "productions/je-suis-une-bete")
LRC_PATH = os.path.join(ROOT, "Je suis une bête.txt")
AUDIO_DUR = 230.000  # mesuré via ffmpeg PCM 16kHz (3680000 échantillons)

# Répartition des 97 vers sur les 24 scènes (1 ancre + 23 scènes) dans l'ordre chronologique
# Chaque tuple: (vers_debut_1idx, vers_fin_1idx, nom_fichier_image, section, style_animation)
SCENE_PLAN = [
    (1,  4,  "scene_01_ancre.png", "Intro",          "intro_ondulation_douce"),
    (5,  8,  "scene_02.png",       "Couplet 1",      "couplet_glissement_mots"),
    (9,  12, "scene_03.png",       "Couplet 1",      "couplet_glissement_mots"),
    (13, 16, "scene_04.png",       "Couplet 1",      "couplet_soulignement_cyan"),
    (17, 20, "scene_05.png",       "Couplet 1",      "couplet_glissement_mots"),
    (21, 24, "scene_06.png",       "Pré-Refrain 1",  "preref_montee_halo_or"),
    (25, 28, "scene_07.png",       "Pré-Refrain 1",  "preref_montee_halo_or"),
    (29, 33, "scene_08.png",       "Refrain 1",      "refrain_pulsation_cyan_or"),
    (34, 36, "scene_09.png",       "Refrain 1",      "refrain_pulsation_cyan_or"),
    (37, 40, "scene_10.png",       "Refrain 1",      "refrain_vague_lumineuse"),
    (41, 44, "scene_11.png",       "Couplet 2",      "couplet_glissement_mots"),
    (45, 48, "scene_12.png",       "Couplet 2",      "couplet_soulignement_cyan"),
    (49, 52, "scene_13.png",       "Couplet 2",      "couplet_glissement_mots"),
    (53, 56, "scene_14.png",       "Couplet 2",      "couplet_soulignement_cyan"),
    (57, 64, "scene_15.png",       "Pré-Refrain 2",  "preref_montee_halo_or"),
    (65, 70, "scene_16.png",       "Refrain 2",      "refrain_pulsation_cyan_or"),
    (71, 76, "scene_17.png",       "Refrain 2",      "refrain_vague_lumineuse"),
    (77, 80, "scene_18.png",       "Pont",           "pont_respiration_calme"),
    (81, 84, "scene_19.png",       "Pont",           "pont_respiration_calme"),
    (85, 87, "scene_20.png",       "Refrain Final",  "refrain_pulsation_cyan_or"),
    (88, 90, "scene_21.png",       "Refrain Final",  "refrain_vague_lumineuse"),
    (91, 92, "scene_22.png",       "Refrain Final",  "refrain_pulsation_cyan_or"),
    (93, 95, "scene_23.png",       "Refrain Final",  "refrain_vague_lumineuse"),
    (96, 97, "scene_24.png",       "Refrain Final",  "outro_eclat_aube"),
]


def parse_lrc(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            m = re.match(r"^\[(\d+):(\d+\.\d+)\](.*)$", s)
            if m:
                t = int(m.group(1)) * 60 + float(m.group(2))
                txt = m.group(3).strip()
                rows.append((round(t, 2), s, txt))
    return rows


def main():
    lines = parse_lrc(LRC_PATH)
    assert len(lines) == 97, f"Attendu 97 lignes, trouvé {len(lines)}"

    verse_to_scene = {}
    for s_idx, (a, b, img, sec, anim) in enumerate(SCENE_PLAN, 1):
        for v in range(a, b + 1):
            verse_to_scene[v] = (s_idx, img, sec, anim)

    seen_images = set()
    verses = []
    # Fins de phrases connues uniquement par analyse silence/chute avant refrains et fin
    verified_silence_caps = {
        28: 60.02,   # silence_start mesuré 60.0207
        64: 143.19,  # silence_start mesuré 143.1879
        84: 192.96,  # silence_start mesuré 192.9557
        97: 226.45,  # silence_start mesuré 226.4463
    }

    for i, (t0, raw_line, txt) in enumerate(lines, 1):
        s_idx, img_name, sec, anim = verse_to_scene[i]
        rel_img = f"fonds/{img_name}"
        abs_img = os.path.join(PROD, rel_img)
        disponible = os.path.isfile(abs_img) and os.path.getsize(abs_img) > 0
        reprise = img_name in seen_images
        seen_images.add(img_name)

        next_t = lines[i][0] if i < len(lines) else AUDIO_DUR
        cap = verified_silence_caps.get(i, next_t)
        # Estimation provisoire d'affichage (pour moteur de rendu) sans fabriquer fin source:
        nb_mots = len(re.findall(r"\S+", txt))
        est_dur = min(max(0.4, cap - t0), max(2.2, 0.30 * nb_mots))
        # Ne jamais couper avant la prochaine entrée vocale si inférieure à 2.2s, sauf silence vérifié
        fin_provisoire = round(min(cap, max(t0 + est_dur, min(cap, next_t))), 2)

        statut = "genere_et_controle" if disponible else "en_attente_generation"
        verses.append({
            "i": i,
            "debut_source": t0,
            "fin": None,  # fin non fournie dans Je suis une bête.txt -> calage provisoire
            "fin_estimee_provisoire": fin_provisoire,
            "section": sec,
            "animation": anim,
            "texte_source": txt,
            "texte_affiche": txt,
            "image": rel_img,
            "scene_index": s_idx,
            "disponible": disponible,
            "reprise": reprise,
            "statut_controle": statut,
        })

    contract = {
        "titre": "Je suis une bête",
        "titre_audio_fichier": "Bête - Daïsky.mp3",
        "titre_id3_source": "J'suis une bête",
        "artiste": "Daïsky",
        "source_paroles": "Je suis une bête.txt",
        "source_audio": "Bête - Daïsky.mp3",
        "duree_audio_mesuree_s": AUDIO_DUR,
        "duree_clip_cible_s": AUDIO_DUR + 5.0,
        "calage_statut": "provisoire (débuts fournis dans Je suis une bête.txt ; fins non fournies = null)",
        "nb_scenes_cible": 24,
        "nb_scenes_disponibles": len({v["image"] for v in verses if v["disponible"]}),
        "verses": verses,
    }

    out_json = os.path.join(PROD, "verses_map.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(contract, f, ensure_ascii=False, indent=2)

    # Génération de CARTE-VERS.md directement depuis verses_map.json
    md_lines = [
        "# CARTE DES VERS — *Je suis une bête* (Daïsky)",
        "",
        f"- **Source paroles** : `{contract['source_paroles']}` ({len(verses)} vers)",
        f"- **Source audio** : `{contract['source_audio']}` (durée décodée mesurée : `{AUDIO_DUR:.3f} s`)",
        f"- **Statut calage** : `{contract['calage_statut']}`",
        f"- **Scènes disponibles sur disque** : `{contract['nb_scenes_disponibles']} / {contract['nb_scenes_cible']}`",
        "",
        "| # | Début source | Fin source | Fin est. prov. | Section | Image | Dispo | Reprise | Statut | Texte affiché |",
        "|---:|---:|---:|---:|---|---|---:|---:|---|---|",
    ]
    for v in verses:
        fin_str = "null" if v["fin"] is None else f"{v['fin']:.2f}"
        md_lines.append(
            f"| {v['i']} | {v['debut_source']:.2f} | {fin_str} | {v['fin_estimee_provisoire']:.2f} | "
            f"{v['section']} | `{v['image']}` | {'oui' if v['disponible'] else 'non'} | "
            f"{'oui' if v['reprise'] else 'non'} | {v['statut_controle']} | {v['texte_affiche']} |"
        )

    out_md = os.path.join(PROD, "CARTE-VERS.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    print(f"Written {out_json} & {out_md}: {contract['nb_scenes_disponibles']}/{contract['nb_scenes_cible']} scenes available.")


if __name__ == "__main__":
    main()
