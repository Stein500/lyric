# -*- coding: utf-8 -*-
"""Mapping vers -> image (32 scenes utiles) : narration qui suit le sens des paroles.
Chaque vers recoit une image ; les refrains repetent volontairement une image (reprise)."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]

# i -> scene. Progression : nuit/boue -> doute -> chute -> relevement -> lumiere
M = {
 0:"s1-00",   # WTBW (signature) : plan large, seule silhouette
 1:"s5-28",   # myope : macro des yeux plisses
 2:"s1-02",   # attends : il s'arrete
 3:"s4-19",   # je vois flou : dans la brume du pont
 4:"s1-00",   # refrain boue : la grande etendue de boue
 5:"s5-29",   # j'vois pas la foule : seul en couleur dans la foule
 6:"s4-23",   # refrain : a genoux dans la boue
 7:"s4-24",   # la vie me coule : plan large, village, lune
 8:"s1-01",   # WTBW (signature)
 9:"s2-08",   # dans la nuit
 10:"s1-03",  # ombres et prieres
 11:"s5-34",  # yeux sales : macro de l'oeil
 12:"s2-09",  # je me cogne partout
 13:"s5-29",  # les gens passent
 14:"s1-04",  # visages flous
 15:"s2-10",  # monde trop clair
 16:"s4-22",  # j'avance a tatons : le saut
 17:"s4-19",  # oh j'vois flou : brume
 18:"s2-11",  # oh j'avance
 19:"s1-00",  # refrain boue
 20:"s5-29",  # pas la foule
 21:"s4-23",  # refrain, il se releve
 22:"s4-24",  # la vie me coule
 23:"s1-05",  # WTBW (signature)
 24:"s4-18",  # formes et couleurs : il regarde ses mains
 25:"s5-28",  # tout est flou
 26:"s2-12",  # je prends mon temps
 27:"s2-13",  # peur des vestes
 28:"s1-06",  # les details m'echappent
 29:"s1-07",  # brouillard
 30:"s3-16",  # sans lunettes
 31:"s3-17",  # ma prison
 32:"s4-19",  # oh j'vois flou
 33:"s2-14",  # oh j'avance
 34:"s4-25",  # j'avance quand meme : montee d'energie
 35:"s4-26",  # j'suis un myope : la rue des lanternes
 36:"s4-25",  # quand meme
 37:"s5-31",  # il court
 38:"s1-00",  # refrain boue
 39:"s5-29",  # pas la foule
 40:"s4-23",  # refrain
 41:"s4-24",  # la vie me coule
 42:"s5-30",  # WTBW (signature) : l'eau-miroir etoilee
 43:"s5-33",  # je vois flou (fin) : sur le toit
 44:"s5-34",  # myope : macro de l'oeil
 45:"s4-27",  # Yeah : lever de soleil
}
def main():
    p = ROOT/"verses_map.json"
    m = json.load(open(p, encoding="utf-8"))
    for v in m["verses"]:
        i = v["i"]; sc = M.get(i)
        if sc:
            v["image"] = f"assets/{sc}.png"
            v["scene"] = sc
            v["disponible"] = (ROOT/f"assets/{sc}.png").exists()
    m["scenes_utilisees"] = sorted({M[i] for i in M})
    m["nb_scenes"] = len(m["scenes_utilisees"])
    m["mapping"] = "narration : nuit/boue -> doute -> chute -> relevement -> lumiere"
    json.dump(m, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("vers mappes :", sum(1 for v in m["verses"] if v.get("scene")))
    print("scenes uniques :", m["nb_scenes"])
    manquants = [v["i"] for v in m["verses"] if not v.get("disponible")]
    print("images manquantes :", manquants or "aucune")
if __name__=="__main__": main()
