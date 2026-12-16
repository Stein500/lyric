#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Orchestrateur — Fêtes 2027 : 3 clips 90,00 s + 3 statuts 30,00 s + 1 teaser 10,00 s.

Le maître audio est retrouvé par motif (*Whatever*), jamais par son nom complet.
Aucun nom de crédit n'est écrit dans aucun livrable.
"""
import glob
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moteur as M

ROOT = M.ROOT
OUT = M.OUT
RAPPORTS = M.RAPPORTS
TEXTES = os.path.join(ROOT, "textes", "verses.json")
REPO = os.path.dirname(os.path.dirname(ROOT))

# motif de recherche de la source — jamais le nom complet
MOTIF = "*Whatever*"


def trouver_maitre():
    hits = [p for p in glob.glob(os.path.join(REPO, MOTIF)) if p.lower().endswith(".mp3")]
    if len(hits) != 1:
        raise RuntimeError(f"motif {MOTIF} : {len(hits)} fichier(s) trouvé(s), 1 attendu")
    return hits[0]


NOMS = {
    "v1": ("clip-01-voeux-dsky-wtbw.mp4", "status-01-voeux-dsky-wtbw.mp4", "voeux"),
    "v2": ("clip-02-encouragement-dsky-wtbw.mp4", "status-02-encouragement-dsky-wtbw.mp4", "encouragement"),
    "v3": ("clip-03-priere-dsky-wtbw.mp4", "status-03-priere-dsky-wtbw.mp4", "priere"),
}


def ecrire_maps(videos, results):
    """verses_map.json + CARTE-VERS.md — disponible recalculé après rendu."""
    vmap = {"production": "fetes-2027-dsky-wtbw", "videos": []}
    md = ["# CARTE DES VERS — Fêtes 2027\n"]
    md.append("Maître retrouvé par motif `*Whatever*` (nom complet jamais recopié).\n")
    md.append("Décalage source = tranche + temps clip. Fin = début suivant.\n")
    for v in videos:
        vid = v["id"]
        res = results[vid]
        slice_start = v["tranche_source_s"][0]
        entries = []
        md.append(f"\n## {vid.upper()} — « {v['titre']} » "
                  f"(tranche {v['tranche_source_s'][0]:.2f} → {v['tranche_source_s'][1]:.2f} s)\n")
        md.append("| i | début source | fin source | texte affiché | scène | encre | "
                  "lum. sous glyphes | contraste p25 | disponible | statut |")
        md.append("|---|---|---|---|---|---|---|---|---|---|")
        for d in res["verses"]:
            da, db = d["window"]
            dispo = os.path.exists(res["out"]) and d["sprite"] is not None
            e = {
                "i": d["i"],
                "debut_source": round(slice_start + da, 3),
                "fin": round(slice_start + db, 3),
                "texte_source": d["texte"],
                "texte_affiche": d["texte"],
                "masque": None,
                "image": None,
                "scene": d.get("scene"),
                "disponible": bool(dispo),
                "reprise": None,
                "statut_controle": "controle_rendu" if dispo else "absent",
                "encre": list(d["ink"]),
                "halo": list(d["halo"]),
                "mesures": d["metrics"],
            }
            entries.append(e)
            m = d["metrics"]
            md.append(f"| {d['i']} | {e['debut_source']:.2f} s | {e['fin']:.2f} s | {d['texte']} | "
                      f"{d.get('scene')} | {d['ink']} | "
                      f"{m.get('luminance_sous_glyphes')} | {m.get('contraste_glyphes_fond_p25')} | "
                      f"{'oui' if dispo else 'non'} | {'contrôlé' if dispo else 'absent'} |")
        vmap["videos"].append({"id": vid, "titre": v["titre"],
                               "tranche_source_s": v["tranche_source_s"],
                               "verses": entries})
    with open(os.path.join(ROOT, "verses_map.json"), "w", encoding="utf-8") as f:
        json.dump(vmap, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "CARTE-VERS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")


def ecrire_maps_depuis_dumps():
    """Reconstruit verses_map.json + CARTE-VERS.md depuis rapports/render-*.json
    (les vidéos peuvent être rendues séparément sans perdre les autres)."""
    vmap = {"production": "fetes-2027-dsky-wtbw", "videos": []}
    md = ["# CARTE DES VERS — Fêtes 2027\n",
          "Maître retrouvé par motif `*Whatever*` (nom complet jamais recopié).",
          "debut_source = tranche + temps clip ; fin = début du vers suivant.\n"]
    for vid, (clip_name, _s, _t) in NOMS.items():
        p = os.path.join(RAPPORTS, f"render-{vid}.json")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            r = json.load(f)
        out_ok = os.path.exists(os.path.join(OUT, clip_name))
        entries = []
        md.append(f"\n## {vid.upper()} — « {r['titre']} » "
                  f"(tranche {r['tranche'][0]} → {r['tranche'][1]} s)")
        md.append("| i | début source | fin source | texte affiché | scène | encre | "
                  "lum. sous glyphes | contraste p25 | disponible | statut |")
        md.append("|---|---|---|---|---|---|---|---|---|---|")
        slice_start = r["tranche"][0]
        vs = r["verses"]
        for k, d in enumerate(vs):
            da, db = d["window"]
            fin = vs[k + 1]["window"][0] if k + 1 < len(vs) else db
            m = d.get("metrics") or {}
            e = {"i": d["i"], "debut_source": round(slice_start + da, 3),
                 "fin": round(slice_start + fin, 3),
                 "texte_source": d["texte"], "texte_affiche": d["texte"],
                 "masque": None, "image": None, "scene": d.get("scene"),
                 "disponible": bool(out_ok), "reprise": None,
                 "statut_controle": "controle_rendu" if out_ok else "absent",
                 "encre": d["ink"], "halo": d["halo"], "mesures": m}
            entries.append(e)
            md.append(f"| {d['i']} | {e['debut_source']:.2f} s | {e['fin']:.2f} s | "
                      f"{d['texte']} | {d.get('scene')} | {tuple(d['ink'])} | "
                      f"{m.get('luminance_sous_glyphes')} | "
                      f"{m.get('contraste_glyphes_fond_p25')} | "
                      f"{'oui' if out_ok else 'non'} | "
                      f"{'contrôlé' if out_ok else 'absent'} |")
        vmap["videos"].append({"id": vid, "titre": r["titre"],
                               "tranche_source_s": r["tranche"], "verses": entries})
    with open(os.path.join(ROOT, "verses_map.json"), "w", encoding="utf-8") as f:
        json.dump(vmap, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "CARTE-VERS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("maps reconstruites depuis les dumps")


def cut_status(clip, t_deb, out, duree=30.0):
    """Extrait statut WhatsApp (30,00 s) depuis le clip rendu, bornes inter-vers."""
    cmd = [M.FF, "-y", "-hide_banner", "-loglevel", "error",
           "-ss", f"{t_deb:.3f}", "-t", f"{duree:.3f}", "-i", clip,
           "-map_metadata", "-1", "-fflags", "+bitexact",
           "-af", "afade=t=in:st=0:d=0.5,afade=t=out:st=29.5:d=0.5",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-r", "30", "-frames:v", "900",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)


def main():
    src = trouver_maitre()
    print(f"maitre trouve (motif {MOTIF}) : {os.path.basename(src)[:6]}… "
          f"({os.path.getsize(src)} octets)")
    with open(TEXTES, encoding="utf-8") as f:
        data = json.load(f)
    videos = data["videos"]
    only = os.environ.get("VIDEOS")
    if only:
        keep = set(only.split(","))
        videos = [v for v in videos if v["id"] in keep]
    results = {}
    for v in videos:
        vid = v["id"]
        clip_name, status_name, _ = NOMS[vid]
        clip_path = os.path.join(OUT, clip_name)
        print(f"--- rendu {vid} « {v['titre']} » ---")
        res = M.render_clip(v, v["tranche_source_s"][0], clip_path, src,
                            duration=90.0)
        results[vid] = res
        # scènes dans la map
        scenes = M.load_scenes(vid, v)
        for d in res["verses"]:
            da = d["window"][0]
            d["scene"] = os.path.basename(scenes[min(len(scenes) - 1, int(da / (90.0 / len(scenes))))])
        print(f"    largeur max paroles : {res['max_width']} px (max 720)")
        # métriques de rendu persistantes (reconstruction des maps sans re-rendu)
        dump = []
        for d in res["verses"]:
            dump.append({k: d[k] for k in ("i", "texte", "window", "x0", "y0", "size",
                                           "w", "h", "ink", "halo", "metrics", "scene")
                         if k in d})
        with open(os.path.join(RAPPORTS, f"render-{vid}.json"), "w", encoding="utf-8") as f:
            json.dump({"titre": v["titre"], "tranche": v["tranche_source_s"],
                       "verses": dump, "max_width": res["max_width"]},
                      f, ensure_ascii=False, indent=1)
        # salve C : « unique 3 clips » — statuts/teaser ignorés si CLIPS_ONLY
        if os.environ.get("CLIPS_ONLY"):
            continue
        # statut 30 s : démarre sur une frontière de vers
        wins = res["windows"]
        t_deb = wins[2][0]
        cut_status(clip_path, t_deb, os.path.join(OUT, status_name))
        print(f"    statut 30 s -> {status_name} (depuis t={t_deb:.2f}s du clip)")
        results[vid]["status_deb"] = t_deb

    # teaser unique 10,00 s = 300 frames, sur l'accroche de V2 (si V2 rendu)
    if "v2" in results and not os.environ.get("CLIPS_ONLY"):
        v2 = videos[[v["id"] for v in videos].index("v2")]
        res2 = results["v2"]
        da7 = res2["windows"][7][0]        # « TU VAS Y ARRIVER » (1re occurrence)
        t0 = max(v2["intro_s"] + 0.2, da7 - 2.6)
        t1 = t0 + 10.0
        teaser_path = os.path.join(OUT, "teaser-fetes-2027-dsky-wtbw.mp4")
        print(f"--- teaser 10,00 s (fenêtre clip V2 {t0:.2f}→{t1:.2f}) ---")
        M.render_clip(v2, v2["tranche_source_s"][0], teaser_path, src,
                      duration=90.0, teaser_window=(t0, t1))

    # maps (depuis les dumps : ne perd pas les vidéos rendues à un autre tour)
    ecrire_maps_depuis_dumps()

    # récapitulatif métriques
    lignes = ["# MESURES MOTEUR — Fêtes 2027\n"]
    lignes.append("| vidéo | vers | taille | encre | lum. sous glyphes | "
                  "c. encre↔halo | c. glyphes↔fond p25 |")
    lignes.append("|---|---|---|---|---|---|---|")
    for vid, res in results.items():
        for d in res["verses"]:
            m = d["metrics"]
            lignes.append(f"| {vid} | {d['i']} « {d['texte'][:28]}… » | {d['size']} | "
                          f"{d['ink']} | {m.get('luminance_sous_glyphes')} | "
                          f"{m.get('contraste_encre_halo')} | "
                          f"{m.get('contraste_glyphes_fond_p25')} |")
    with open(os.path.join(RAPPORTS, "MESURES-MOTEUR.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lignes) + "\n")
    print("terminé — maps + mesures écrits.")


if __name__ == "__main__":
    main()
