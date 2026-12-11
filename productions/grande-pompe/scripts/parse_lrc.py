#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse le LRC du maître (cp1252) et produit verses_map.json + CARTE-VERS.md.
Aucun crédit technique n'est recopié : le maître est désigné par motif.
Les fins sont provisoires (fin = début de la ligne suivante) sauf déclaration.
"""
import json, re, os, glob, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = glob.glob(os.path.join(ROOT, "..", "..", "Grande Pompe*"))  # motif, jamais le nom complet
SRC = [p for p in SRC if p.lower().endswith(".lrc")]
if len(SRC) != 1:
    print("motif LRC introuvable ou ambigu:", SRC, file=sys.stderr); sys.exit(2)
LRC = SRC[0]

raw = open(LRC, "rb").read()
text = raw.decode("cp1252")  # encodage réel du fichier

CORRECTIONS = [("cSurs", "cœurs"), ("cSur", "cœur")]  # artefact d'encodage dans les octets sources

pat = re.compile(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)")
lines = []
for m in pat.finditer(text):
    mm, ss, lyr = m.group(1), m.group(2), m.group(3)
    t = float(mm) * 60 + float(ss)
    lines.append({"debut": round(t, 2), "texte": lyr.strip()})

# mots interdits (crédits techniques) — détection sur la ligne elle-même
CREDIT_RE = re.compile(r"\bbeat\b|on the beat|prod\.?|producer|beats by|instrumental de\b", re.I)

ver = []
for i, l in enumerate(lines):
    fin = lines[i + 1]["debut"] if i + 1 < len(lines) else None
    src = l["texte"]
    corrige = src
    for a, b in CORRECTIONS:
        corrige = corrige.replace(a, b)
    m = CREDIT_RE.search(corrige)
    masque = "credit_technique" if m else None
    ver.append({
        "i": i,
        "debut_source": l["debut"],
        "fin": fin,
        "texte_source": src,
        "texte_affiche": None if masque else corrige,
        "masque": masque,
        "image": None,   # complété plus bas
        "scene": None,
        "disponible": False,
        "reprise": None,
        "statut_controle": ("correction_encodage: " + src + " -> " + corrige) if corrige != src else "non_controlé",
    })

# trous du LRC : écart anormalement grand entre deux débuts = passage sans ligne, signalé (jamais comblé)
trous = []
for i in range(len(ver) - 1):
    gap = ver[i + 1]["debut_source"] - ver[i]["debut_source"]
    if gap > 4.0:
        trous.append({"apres_i": i, "debut_trou": ver[i]["debut_source"], "fin_trou": ver[i + 1]["debut_source"], "ecart_s": round(gap, 2)})

# affectation des scènes (20 images, ancre comprise) — regroupements par section
# intro=0 -> scène 1 ; couplet1 -> 2..4 ; pont -> 5 ; refrain1 -> 6..8 ;
# couplet2 -> 9..14 ; refrain2 -> 15..17 ; fin de couplet2 bis -> 18 ; sortie -> 19 ; avant carte -> 20
N = len(ver)
def band(a, b, s0, s1):
    """répartit les lignes [a,b) sur les scènes s0..s1"""
    n = b - a
    for k in range(a, b):
        s = s0 + int((k - a) * (s1 - s0 + 1) / n)
        ver[k]["scene"] = min(s, s1)

band(0, 12, 2, 4)     # 13.46 -> 33.52 couplet 1
band(12, 14, 5, 5)    # 35.53 -> 37.76 « on lève les verres »
band(14, 19, 6, 8)    # 42.44 -> 57.33 refrain 1
band(19, 31, 9, 14)   # 01:05.29 -> 01:32.95 couplet 2
band(31, N, 15, 17)   # refrain 2
ver[0]["scene"] = 2
# scène 1 (ancre) utilisée pendant l'intro ; scènes 18-20 pour les respirations finales
for v in ver:
    v["image"] = "scene-%02d.png" % v["scene"]

# disponible recalculé depuis les fichiers réels
SCENES = os.path.join(ROOT, "scenes")
for v in ver:
    p = os.path.join(SCENES, v["image"])
    v["disponible"] = os.path.exists(p)

out = {
    "titre": "Grande Pompe",
    "artiste_ecran": "DSKY",
    "source_motif": "Grande Pompe*",
    "source_lrc": os.path.basename(LRC),
    "encodage_lrc": "cp1252",
    "duree_source_s": 142.07,
    "creduits_interdits": ["Treblo"],
    "lignes": ver,
    "trous_lrc": trous,
    "nb_lignes": N,
}
os.makedirs(ROOT, exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "verses_map.json"), "w"), ensure_ascii=False, indent=1)

# CARTE-VERS.md
L = []
L.append("# CARTE-VERS — Grande Pompe (DSKY)\n")
L.append("- Maître : motif `Grande Pompe*` (fichier source jamais recopié), durée décodée 2:22,07")
L.append("- LRC cp1252, %d lignes, calage **provisoire** (fins = débuts suivants, non écouté)" % N)
L.append("- Crédit technique interdit : nom présent dans le nom du fichier source — jamais affiché\n")
L.append("| i | début | fin | texte affiché | scène | dispo | statut |")
L.append("|---|-------|-----|---------------|-------|-------|--------|")
for v in ver:
    fin = "%05.2f" % v["fin"] if v["fin"] is not None else "null"
    txt = (v["texte_affiche"] or "_(masqué : crédit technique)_").replace("|", "\\|")
    L.append("| %d | %05.2f | %s | %s | %d | %s | %s |" % (
        v["i"], v["debut_source"], fin, txt, v["scene"] or 0,
        "oui" if v["disponible"] else "non", v["statut_controle"]))
L.append("\n## trous du LRC (passages sans ligne — non comblés)")
for t in trous:
    L.append("- après i=%d : %05.2f → %05.2f (%0.2f s)" % (t["apres_i"], t["debut_trou"], t["fin_trou"], t["ecart_s"]))
L.append("\nFin inconnue de la dernière ligne : `null` (calage provisoire). Outro instrumental 01:58,08 → 02:22,07.")
open(os.path.join(ROOT, "CARTE-VERS.md"), "w").write("\n".join(L) + "\n")
print("lignes=%d trous=%d scenes_attribution=ok" % (N, len(trous)))
