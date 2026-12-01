"""Les exercices de la video, executes : chaque reponse est calculee par le programme.

    python demo.py
"""
import sys

from simplexe import afficher, dual_de_min, methode_graphique, simplexe, texte

# L'atelier : x tables, y etageres ; profit 40 EUR par table, 30 EUR par etagere.
OBJECTIF = (40, 30)
CONTRAINTES = [
    (1, 1, "<=", 8),    # montage : 1 h par table, 1 h par etagere, 8 h par jour
    (2, 1, "<=", 12),   # peinture : 2 h par table, 1 h par etagere, 12 h par jour
    (1, 2, "<=", 15),   # bois : 1 planche par table, 2 par etagere, 15 planches par jour
]
RESSOURCES = ["montage", "peinture", "bois"]


def titre(t):
    print(f"\n--- {t}")


def point(p):
    return f"({texte(p[0])}, {texte(p[1])})"


def profit(x, y):
    return OBJECTIF[0] * x + OBJECTIF[1] * y


def main():
    print(f"Python {sys.version.split()[0]}")

    titre("Accroche : que des tables ?")
    # que des tables : y = 0, le plus de tables possible
    que_tables = methode_graphique((1, 0), CONTRAINTES + [(0, 1, "<=", 0)])
    x = que_tables["optimum"][0][0]
    print(f"que des tables : {texte(x)} tables -> {texte(profit(x, 0))} EUR")
    g = methode_graphique(OBJECTIF, CONTRAINTES)
    xo, yo = g["optimum"][0]
    print(f"le meilleur melange : {texte(xo)} tables et {texte(yo)} etageres -> {texte(g['z'])} EUR")

    titre("Exercice 1 : le modele")
    print("max z = 40x + 30y")
    print("x + y <= 8      (montage)")
    print("2x + y <= 12    (peinture)")
    print("x + 2y <= 15    (bois)")
    print("x >= 0, y >= 0")

    titre("Exercice 2 : les sommets")
    for p, z in g["sommets"]:
        print(f"{point(p):<8} z = {texte(z)}")
    print(f"optimum : x = {texte(xo)}, y = {texte(yo)}, z = {texte(g['z'])}")

    titre("Exercice 3 : le simplexe")
    A = [[a, b] for a, b, _, _ in CONTRAINTES]
    b = [c for _, _, _, c in CONTRAINTES]
    s = simplexe(OBJECTIF, A, b, noms=["x", "y"])
    for k, t in enumerate(s["tableaux"], 1):
        print(f"tableau {k}")
        for l in afficher(t):
            print(l)
        if t["entrante"]:
            rapports = "   ".join(f"{v} : {texte(r)}" for v, r in t["rapports"].items())
            print(f"entre {t['entrante']}, rapports {rapports} -> sort {t['sortante']}")
        sommet = (s_val(t, "x"), s_val(t, "y"))
        print(f"sommet visite : {point(sommet)}, z = {texte(t['z'][-1])}")
    sol = s["solution"]
    print(f"statut : {s['statut']}")
    print(f"x = {texte(sol['x'])}, y = {texte(sol['y'])}, z = {texte(s['z'])}")
    print(f"ecarts : e1 = {texte(sol['e1'])}, e2 = {texte(sol['e2'])}, e3 = {texte(sol['e3'])}")

    titre("Exercice 4 : interpreter le tableau final")
    for nom, prix in zip(RESSOURCES, s["prix_fictifs"]):
        print(f"prix fictif {nom} : {texte(prix)} EUR")
    for i, nom in enumerate(RESSOURCES):
        b2 = list(b)
        b2[i] += 1
        z2 = simplexe(OBJECTIF, A, b2)["z"]
        print(f"une unite de {nom} en plus -> z = {texte(z2)} (+{texte(z2 - s['z'])})")

    titre("Exercice 5 : minimiser un cout")
    mini = [(1, 1, ">=", 4), (1, 3, ">=", 6)]
    m = methode_graphique((2, 3), mini, sens="min")
    for p, z in m["sommets"]:
        print(f"{point(p):<8} cout = {texte(z)}")
    xm, ym = m["optimum"][0]
    print(f"minimum : x = {texte(xm)} kg, y = {texte(ym)} kg, cout = {texte(m['z'])} EUR")
    c2, A2, b2 = dual_de_min((2, 3), [[1, 1], [1, 3]], [4, 6])
    d = simplexe(c2, A2, b2, noms=["u", "v"])
    print(f"dual : max 4u + 6v, u + v <= 2, u + 3v <= 3 -> z = {texte(d['z'])}")
    print(f"prix fictifs du dual : {texte(d['prix_fictifs'][0])} et {texte(d['prix_fictifs'][1])}"
          f" = la solution x et y")

    titre("Exercice 6 : les cas particuliers")
    inf = methode_graphique((40, 40), CONTRAINTES)
    print(f"objectif 40x + 40y : {len(inf['optimum'])} sommets optimaux "
          + " et ".join(point(p) for p in inf["optimum"]) + f", z = {texte(inf['z'])}")
    si = simplexe((40, 40), A, b, noms=["x", "y"])
    fin = si["tableaux"][-1]
    hors_base = [c for c in fin["colonnes"] if c not in fin["base"]]
    nuls = [c for c in hors_base if fin["z"][fin["colonnes"].index(c)] == 0]
    print(f"simplexe : z = {texte(si['z'])}, coefficient nul en ligne z pour : {', '.join(nuls)}")
    nb = [(1, -1, "<=", 2), (-1, 1, "<=", 3)]
    print(f"max x + y, x - y <= 2, -x + y <= 3 : graphique {methode_graphique((1, 1), nb)['statut']}, "
          f"simplexe {simplexe((1, 1), [[1, -1], [-1, 1]], [2, 3])['statut']}")
    imp = [(1, 1, "<=", 2), (1, 1, ">=", 5)]
    print(f"x + y <= 2 et x + y >= 5 : {methode_graphique((1, 1), imp)['statut']}")


def s_val(tableau, nom):
    """Valeur d'une variable dans un tableau : son second membre si elle est en base, sinon 0."""
    if nom in tableau["base"]:
        return tableau["lignes"][tableau["base"].index(nom)][-1]
    return 0


if __name__ == "__main__":
    main()
