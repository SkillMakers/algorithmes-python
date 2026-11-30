"""Les exercices de la video, executes : chaque reponse est calculee par le programme.

    python demo.py
"""
import sys

from listes import (classement, compter_mots, compter_occurrences, copie_superficielle_et_profonde, fusionner,
                    grille, grille_piege, inverser, pairs_au_carre, pairs_au_carre_boucle, retirer_en_parcourant_une_copie, retirer_sous_la_moyenne,
                    retirer_sous_la_moyenne_piege, sans_doublons, statistiques)


def titre(texte):
    print(f"\n--- {texte}")


def main():
    print(f"Python {sys.version.split()[0]}")

    titre("Accroche : une case modifiee")
    g = grille_piege(3, 3)
    g[0][0] = 1
    print(f"[[0] * 3] * 3, puis g[0][0] = 1 -> {g}")

    titre("Le cours : indices et tranches")
    notes = [12, 8, 15, 9, 15, 11]
    print(f"notes = {notes}")
    print(f"notes[0] = {notes[0]}   notes[-1] = {notes[-1]}   len(notes) = {len(notes)}")
    print(f"notes[1:4] = {notes[1:4]}   notes[:2] = {notes[:2]}   notes[::2] = {notes[::2]}")
    try:
        notes[6]
    except IndexError as erreur:
        print(f"notes[6] -> IndexError: {erreur}")
    t = notes.copy()
    t.append(17)
    print(f"append(17) -> {t}")
    t.insert(0, 10)
    print(f"insert(0, 10) -> {t}")
    print(f"pop() renvoie {t.pop()} -> {t}")
    t.remove(15)
    print(f"remove(15) -> {t}   (seul le premier 15 part)")
    print(f"9 in notes -> {9 in notes}   20 in notes -> {20 in notes}")

    titre("Ex 1 : somme, moyenne, maximum et sa position, sans sum() ni max()")
    total, moyenne, meilleure, position = statistiques(notes)
    print(f"somme = {total}   moyenne = {moyenne:.2f}   max = {meilleure} en position {position}")
    print(f"verification : sum = {sum(notes)}   max = {max(notes)}   index = {notes.index(max(notes))}")
    position_si_egal = 0
    for i in range(len(notes)):
        if notes[i] >= notes[position_si_egal]:
            position_si_egal = i
    print(f"avec >= au lieu de > : position {position_si_egal}")

    titre("Ex 2 : occurrences et doublons")
    reponses = ["B", "A", "C", "A", "B", "A", "D"]
    print(f"reponses = {reponses}")
    print(f"compter_occurrences -> {compter_occurrences(reponses)}")
    print(f"reponses.count('A') = {reponses.count('A')}")
    print(f"sans_doublons -> {sans_doublons(reponses)}")
    print(f"list(dict.fromkeys(reponses)) -> {list(dict.fromkeys(reponses))}")

    titre("Ex 3 : trier et inverser")
    t = notes.copy()
    resultat = t.sort()
    print(f"resultat = t.sort() -> resultat = {resultat}   t = {t}")
    print(f"sorted(notes) -> {sorted(notes)}   notes = {notes}")
    print(f"sorted(notes, reverse=True) -> {sorted(notes, reverse=True)}")
    print(f"notes[::-1] -> {notes[::-1]}   inverser(notes) -> {inverser(notes)}")

    titre("Ex 4 : listes en comprehension")
    nombres = list(range(1, 11))
    print(f"nombres = {nombres}")
    print(f"boucle        -> {pairs_au_carre_boucle(nombres)}")
    print(f"comprehension -> {pairs_au_carre(nombres)}")
    print(f"[n * 2 for n in range(5)] -> {[n * 2 for n in range(5)]}")

    titre("Ex 5 : fusionner deux listes triees")
    a, b = [3, 8, 12, 20], [5, 6, 15]
    compteur = [0]
    print(f"fusionner({a}, {b}) -> {fusionner(a, b, compteur)}   {compteur[0]} comparaisons")
    grand_a, grand_b = list(range(0, 200_000, 2)), list(range(1, 200_000, 2))
    compteur = [0]
    fusion = fusionner(grand_a, grand_b, compteur)
    print(f"2 listes de 100 000 : {len(fusion)} elements, {compteur[0]} comparaisons, "
          f"identique a sorted(a + b) : {fusion == sorted(grand_a + grand_b)}")

    titre("Ex 6 : supprimer pendant le parcours")
    print(f"piege    : {retirer_sous_la_moyenne_piege([8, 9, 12, 5, 15])}")
    print(f"corrige  : {retirer_sous_la_moyenne([8, 9, 12, 5, 15])}")
    print(f"copie    : {retirer_en_parcourant_une_copie([8, 9, 12, 5, 15])}")
    print(f"piege sur [8, 12, 5, 15] : {retirer_sous_la_moyenne_piege([8, 12, 5, 15])}   (juste par hasard)")

    titre("Ex 7 : copies et listes de listes")
    notes = [12, 8, 15]
    autre = notes
    autre.append(20)
    print(f"autre = notes ; autre.append(20) -> notes = {notes}   autre is notes : {autre is notes}")
    copie = notes.copy()
    copie.append(5)
    print(f"copie = notes.copy() ; copie.append(5) -> notes = {notes}   copie = {copie}")
    classes = [[12, 8], [15, 9]]
    _, superficielle, profonde = copie_superficielle_et_profonde(classes)
    superficielle[0].append(20)
    print(f"copie superficielle, puis [0].append(20) -> classes = {classes}")
    profonde[1].append(11)
    print(f"copie profonde, puis [1].append(11) -> classes = {classes}   profonde = {profonde}")
    g = grille_piege(3, 3)
    g[0][0] = 1
    print(f"piege   : {g}   g[0] is g[1] : {g[0] is g[1]}")
    g = grille(3, 3)
    g[0][0] = 1
    print(f"corrige : {g}   g[0] is g[1] : {g[0] is g[1]}")

    titre("Ex 8 : dictionnaires et tuples")
    phrase = "Le chat voit le chien, et le chien voit le chat."
    print(f"compter_mots -> {compter_mots(phrase)}")
    eleves = [("Lina", 14), ("Hugo", 17), ("Sami", 14), ("Emma", 9)]
    print(f"classement -> {classement(eleves)}")
    nom, note = eleves[1]
    print(f"nom, note = eleves[1] -> nom = {nom}   note = {note}")
    try:
        eleves[0][1] = 15
    except TypeError as erreur:
        print(f"eleves[0][1] = 15 -> TypeError: {erreur}")


if __name__ == "__main__":
    main()
