"""Les exercices de la video, executes : chaque reponse est calculee par le programme.

    python demo.py
"""
import sys

from algorithmique import (bissextile, bissextile_naif, compter_pairs, compter_pairs_oubli, echanger,
                           echanger_faux, est_premier, est_premier_naif, inverser_nombre, moyenne, moyenne_faux,
                           pgcd, pyramide, somme_chiffres, somme_jusqu_a, somme_jusqu_a_faux, syracuse, triangle)

ANNEES = [2024, 2000, 1900, 2100]


def titre(texte):
    print(f"\n--- {texte}")


def main():
    print(f"Python {sys.version.split()[0]}")

    titre("Accroche : l'annee bissextile")
    for annee in ANNEES:
        print(f"{annee} : divisible par 4 -> {bissextile_naif(annee)}   regle complete -> {bissextile(annee)}")

    titre("Le cours : Pour i de 1 a 5")
    print(f"range(1, 5)     -> {list(range(1, 5))}")
    print(f"range(1, 5 + 1) -> {list(range(1, 5 + 1))}")

    titre("Ex 1 : echanger deux variables")
    print(f"a = 5, b = 8   version fausse -> a = {echanger_faux(5, 8)[0]}, b = {echanger_faux(5, 8)[1]}")
    print(f"a = 5, b = 8   avec temp      -> a = {echanger(5, 8)[0]}, b = {echanger(5, 8)[1]}")
    a, b = 5, 8
    a, b = b, a
    print(f"a, b = b, a    en Python      -> a = {a}, b = {b}")

    titre("Ex 2 : somme des chiffres et nombre inverse")
    print(f"somme_chiffres(2026) = {somme_chiffres(2026)}")
    print(f"inverser_nombre(2026) = {inverser_nombre(2026)}")
    print(f"inverser_nombre(1200) = {inverser_nombre(1200)}")

    titre("Ex 3 : PGCD par Euclide")
    trace = []
    resultat = pgcd(1071, 462, trace)
    print("   a      b      reste")
    for a, b, r in trace:
        print(f"{a:>5}  {b:>5}  {r:>5}")
    print(f"pgcd(1071, 462) = {resultat}   ({len(trace)} tours)")

    titre("Ex 4 : nombre premier")
    for n in (97, 1_000_003):
        premier, tours_naif = est_premier_naif(n)
        _, tours = est_premier(n)
        print(f"{n} premier : {premier}   jusqu'a n - 1 : {tours_naif} divisions   jusqu'a la racine : {tours}")
    print(f"est_premier(1) -> {est_premier(1)[0]}   est_premier(91) -> {est_premier(91)[0]} (7 x 13)")

    titre("Ex 5 : suite de Syracuse")
    for n in (6, 27):
        temps, altitude = syracuse(n)
        print(f"syracuse({n}) : temps de vol {temps}, altitude max {altitude}")

    titre("Ex 6 : boucles imbriquees")
    for ligne in triangle(4):
        print(ligne)
    print()
    for ligne in pyramide(4):
        print(ligne)

    titre("Ex 7 : trouver l'erreur")
    try:
        compter_pairs_oubli(10, 1000)
    except RuntimeError as erreur:
        print(f"erreur 1 -> {erreur}   corrige : {compter_pairs(10)} pairs de 1 a 10")
    notes = [12, 8, 15, 9]
    print(f"erreur 2 -> moyenne {moyenne_faux(notes)}   corrige : {moyenne(notes)}")
    print(f"erreur 3 -> somme de 1 a 10 = {somme_jusqu_a_faux(10)}   corrige : {somme_jusqu_a(10)}")

    titre("Ex 8 : annee bissextile")
    for annee in ANNEES:
        print(f"{annee} -> {bissextile(annee)}")


if __name__ == "__main__":
    main()
