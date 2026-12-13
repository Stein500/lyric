#!/usr/bin/env python3
"""build_maps_v7.py — carte des vers v7.7 (§5) pour TU ES TROP BELLE.

- Source paroles : `Tu es trop belle.txt` (motif `Tu es trop belle*`, jamais le nom complet
  du maître recopié dans un livrable §2.3).
- Master désigné par motif dans le dossier de production.
- Lignes « crédit technique » (tag beatmaker) : texte_affiche=null, masque=credit_technique (§2.2).
- Sorties : verses_map.json + CARTE-VERS.md (reproduction : rejouer ce script).

Aucune voix, musique ou bruitage générés (§5).
"""
import json, os, re, glob, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))            # .../scripts
PROD = os.path.dirname(HERE)                                  # .../tu-es-trop-belle
ROOT = os.path.dirname(os.path.dirname(PROD))                 # racine du dépôt

# --- motif : source paroles + master (§2.3 : jamais le nom complet) ---
txts = sorted(glob.glob(os.path.join(ROOT, "Tu es trop belle*.txt")))
assert txts, "paroles introuvables (motif 'Tu es trop belle*.txt')"
SRC = txts[0]
masters = sorted(glob.glob(os.path.join(ROOT, "Tu es trop belle*.mp3")))
assert masters, "master introuvable (motif 'Tu es trop belle*.mp3')"

DUREE_MASTER = 205.08          # durée décodée mesurée (v6.3 §11) — revérifiée au contrôle
DUREE_CLIP = DUREE_MASTER + 5.00   # §5 : + 5,00 s carte finale

CTA = [[51.6, 53.65], [197.2, 202.8]]   # fenêtres mesurées à la voix (reprises du morceau)

BUCKETS = [
    ("nuit",   0.0, 138.0, [f"s-{i:02d}" for i in range(1, 7)]),
    ("aube-a", 138.0, 176.0, ["s-07", "s-08"]),
    ("aube-b", 176.0, 999.0, ["s-09", "s-10"]),
]

PILULE_EN = ["J'ai", "peur", "de", "toi", "J'ai", "peur", "de", "toi"]


def syllabes(t):
    return max(1, len(re.findall(r"[aeiouyàâéèêëîïôùûü]+", t.lower())))


def est_sung(t, hook):
    pas = 0.34 if hook else 0.27   # s/syllabe (calage v6.3, hook tenu plus longtemps)
    return round(syllabes(t) * pas, 2)


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9' ]+", " ", t).strip()


lines = []
for raw in open(SRC, encoding="utf-8").read().splitlines():
    m = re.match(r"\[(\d+):(\d+\.\d+)\](.*)", raw.strip())
    if m:
        t0 = int(m.group(1)) * 60 + float(m.group(2))
        lines.append((t0, m.group(3).strip()))
assert len(lines) == 50, f"50 lignes attendues, {len(lines)} lues"

# --- marquage : crédits techniques (§2.2), refrains EN, reprises ---
seen = set()
verses = []
for i, (t0, txt) in enumerate(lines, 1):
    n = norm(txt)
    is_credit = ("techstein" in n) or ("beat we" in n) or ("beat we" in norm(txt.replace("ê", "e")))
    is_en = "i'm scared" in txt.lower()
    reprise = n in seen
    seen.add(n)
    verses.append({"i": i, "t0": t0, "txt": txt, "credit": is_credit, "en": is_en,
                   "reprise": reprise})

# --- fenêtres d'affichage : [t0, min(t0 suivant-0,1 ; fin_est+0,5 ; CTA-0,15)] ---
for k, v in enumerate(verses):
    nxt = verses[k + 1]["t0"] if k + 1 < len(verses) else DUREE_MASTER
    hook = v["en"] or ("t'es trop belle" in norm(v["txt"])) or ("honte des hommes" in norm(v["txt"]))
    v["est"] = est_sung(v["txt"], hook)
    fin = round(v["t0"] + v["est"], 2)
    end = min(nxt - 0.1, fin + 0.5)
    for c0, c1 in CTA:
        if v["t0"] < c0:
            end = min(end, c0 - 0.15)
    end = max(end, v["t0"] + 1.2)
    v["fin_estimee"] = fin
    v["fenetre"] = [v["t0"], round(end, 2)]
    v["energie"] = "refrain" if hook else ("pont" if v["t0"] >= 135.49 and v["t0"] < 161.54 else "couplet")

# --- scènes par bucket, une par vers (transition courte à chaque frontière) ---
counters = {b[0]: 0 for b in BUCKETS}
for v in verses:
    for name, lo, hi, scenes in BUCKETS:
        if lo <= v["t0"] < hi:
            v["bucket"] = name
            v["scene"] = scenes[counters[name] % len(scenes)]
            counters[name] += 1
            break

# --- disponible : recalculé depuis les fichiers réels (§5) ---
art = {}
for s in [f"s-{i:02d}" for i in range(1, 11)]:
    p = os.path.join(PROD, "art", s + ".png")
    art[s] = os.path.exists(p) and os.path.getsize(p) > 50000

out = {
    "production": "TU ES TROP BELLE",
    "artiste_ecran": "DSKY",
    "source_paroles": os.path.basename(SRC),
    "master_motif": "Tu es trop belle*",
    "duree_master": DUREE_MASTER,
    "duree_clip": DUREE_CLIP,
    "cta_windows": CTA,
    "credits_interdits": ["TechStein", "Wolof TechStein", "beat wê", "Wolof TechStein beat wê"],
    "scenes_disponibles": art,
    "verses": [],
}

for v in verses:
    credit = v["credit"]
    out["verses"].append({
        "i": v["i"],
        "debut_source": v["t0"],
        "fin": None if credit else v["fin_estimee"],
        "texte_source": v["txt"],
        "texte_affiche": None if credit else v["txt"],
        "masque": "credit_technique" if credit else None,
        "image": v["scene"],
        "scene": v["bucket"],
        "disponible": bool(art.get(v["scene"], False)),
        "reprise": v["reprise"],
        "statut_controle": "calage_provisoire" if not credit else "masque_verifie",
        "fenetre_affichage": None if credit else v["fenetre"],
        "pilule": PILULE_EN if v["en"] else None,
        "energie": v["energie"],
    })

with open(os.path.join(PROD, "verses_map.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# --- CARTE-VERS.md ---
with open(os.path.join(PROD, "CARTE-VERS.md"), "w", encoding="utf-8") as f:
    f.write("# CARTE DES VERS — TU ES TROP BELLE (v7.7 §5)\n\n")
    f.write(f"Source : `{os.path.basename(SRC)}` · master motif `Tu es trop belle*` · "
            f"{DUREE_MASTER:.2f} s décodées → clip {DUREE_CLIP:.2f} s\n\n")
    f.write("Les 5 lignes `Wolof TechStein beat wê` sont des **crédits techniques** (tag beatmaker) : "
            "conservées ici, **jamais affichées** (§2.2, `masque: credit_technique`).\n\n")
    f.write("| i | début | fin est. | scène | fenêtre aff. | masque | texte affiché |\n")
    f.write("|---|---|---|---|---|---|---|\n")
    for r in out["verses"]:
        fen = "—" if not r["fenetre_affichage"] else f"{r['fenetre_affichage'][0]:.2f}→{r['fenetre_affichage'][1]:.2f}"
        masq = r["masque"] or "—"
        fin = "—" if r["fin"] is None else f"{r['fin']:.2f}"
        txt = "∅ (crédit)" if r["texte_affiche"] is None else r["texte_affiche"].replace("|", "¦")
        f.write(f"| {r['i']:02d} | {r['debut_source']:.2f} | {fin} | "
                f"{r['image']} | {fen} | {masq} | {txt} |\n")
    f.write("\nFenêtres CTA (mesurées à la voix, reprises du morceau) : "
            + " · ".join(f"[{a}→{b}]" for a, b in CTA) + "\n")
    f.write("Pilule de traduction FR sur les 6 lignes EN (INNOVATION.md) : "
            + ", ".join(str(r["i"]) for r in out["verses"] if r["pilule"]) + "\n")

print("verses_map.json + CARTE-VERS.md écrits —",
      sum(1 for r in out["verses"] if r["masque"]), "crédits masqués,",
      sum(1 for r in out["verses"] if r["disponible"]), "vers disponibles",
      f"({sum(art.values())}/10 scènes sur disque)")
