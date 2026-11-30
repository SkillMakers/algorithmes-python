"""Tests : chaque resultat cite dans la video est verifie ici.

    python -m unittest -v test_listes
"""
import random
import unittest

from listes import (classement, compter_mots, compter_occurrences, copie_superficielle_et_profonde, fusionner,
                    grille, grille_piege, inverser, pairs_au_carre, pairs_au_carre_boucle, retirer_en_parcourant_une_copie, retirer_sous_la_moyenne,
                    retirer_sous_la_moyenne_piege, sans_doublons, statistiques)

NOTES = [12, 8, 15, 9, 15, 11]


class TestCours(unittest.TestCase):

    def test_indices_et_tranches(self):
        """Indice negatif, tranches et IndexError, comme a l'ecran."""
        # GIVEN
        notes = list(NOTES)
        # WHEN / THEN
        self.assertEqual((notes[0], notes[-1], len(notes)), (12, 11, 6))
        self.assertEqual(notes[1:4], [8, 15, 9])
        self.assertEqual(notes[:2], [12, 8])
        self.assertEqual(notes[::2], [12, 15, 15])
        with self.assertRaises(IndexError):
            notes[6]

    def test_remove_ne_retire_que_la_premiere_occurrence(self):
        """remove(15) ne retire que le premier 15."""
        # GIVEN
        notes = list(NOTES)
        # WHEN
        notes.remove(15)
        # THEN
        self.assertEqual(notes, [12, 8, 9, 15, 11])


class TestEx1Statistiques(unittest.TestCase):

    def test_somme_moyenne_max_et_position(self):
        """Somme 70, moyenne 11,67, max 15 a la position 2 (le premier des deux 15)."""
        # GIVEN
        notes = list(NOTES)
        # WHEN
        total, moyenne, meilleure, position = statistiques(notes)
        # THEN
        self.assertEqual((total, meilleure, position), (70, 15, 2))
        self.assertAlmostEqual(moyenne, 70 / 6)

    def test_egal_aux_fonctions_integrees(self):
        """Sur 200 listes au hasard, le resultat est celui de sum(), max() et index()."""
        generateur = random.Random(1)
        for _ in range(200):
            # GIVEN
            notes = [generateur.randint(0, 20) for _ in range(generateur.randint(1, 30))]
            # WHEN
            total, moyenne, meilleure, position = statistiques(notes)
            # THEN
            self.assertEqual((total, meilleure, position), (sum(notes), max(notes), notes.index(max(notes))))
            self.assertAlmostEqual(moyenne, sum(notes) / len(notes))

    def test_liste_vide_refusee(self):
        """Une liste vide n'a pas de moyenne : ValueError."""
        # GIVEN
        notes = []
        # WHEN / THEN
        with self.assertRaises(ValueError):
            statistiques(notes)


class TestEx2Doublons(unittest.TestCase):

    def test_occurrences_et_doublons(self):
        """Les reponses du QCM : A trois fois, et les doublons retires dans l'ordre d'apparition."""
        # GIVEN
        reponses = ["B", "A", "C", "A", "B", "A", "D"]
        # WHEN / THEN
        self.assertEqual(compter_occurrences(reponses), {"B": 2, "A": 3, "C": 1, "D": 1})
        self.assertEqual(sans_doublons(reponses), ["B", "A", "C", "D"])
        self.assertEqual(sans_doublons(reponses), list(dict.fromkeys(reponses)))


class TestEx3TrierInverser(unittest.TestCase):

    def test_sort_renvoie_none(self):
        """sort() trie la liste sur place et renvoie None ; sorted() renvoie une nouvelle liste."""
        # GIVEN
        notes = list(NOTES)
        # WHEN
        resultat = notes.sort()
        # THEN
        self.assertIsNone(resultat)
        self.assertEqual(notes, [8, 9, 11, 12, 15, 15])
        self.assertEqual(sorted(NOTES), notes)

    def test_inverser(self):
        """La boucle donne le meme resultat que la tranche [::-1], sans modifier la liste."""
        # GIVEN
        notes = list(NOTES)
        # WHEN
        resultat = inverser(notes)
        # THEN
        self.assertEqual(resultat, [11, 15, 9, 15, 8, 12])
        self.assertEqual(resultat, notes[::-1])
        self.assertEqual(notes, NOTES)


class TestEx4Comprehension(unittest.TestCase):

    def test_comprehension_egale_boucle(self):
        """Les carres des pairs de 1 a 10 : 4, 16, 36, 64, 100, par la boucle comme en une ligne."""
        # GIVEN
        nombres = list(range(1, 11))
        # WHEN / THEN
        self.assertEqual(pairs_au_carre(nombres), [4, 16, 36, 64, 100])
        self.assertEqual(pairs_au_carre_boucle(nombres), pairs_au_carre(nombres))


class TestEx5Fusion(unittest.TestCase):

    def test_exemple_de_la_video(self):
        """[3, 8, 12, 20] et [5, 6, 15] : 7 elements tries en 6 comparaisons."""
        # GIVEN
        compteur = [0]
        # WHEN
        resultat = fusionner([3, 8, 12, 20], [5, 6, 15], compteur)
        # THEN
        self.assertEqual(resultat, [3, 5, 6, 8, 12, 15, 20])
        self.assertEqual(compteur[0], 6)

    def test_egal_a_sorted_et_au_plus_n_comparaisons(self):
        """Sur des listes au hasard (vides comprises) : meme resultat que sorted(a + b),
        en len(a) + len(b) - 1 comparaisons au plus."""
        generateur = random.Random(2)
        for _ in range(300):
            # GIVEN
            a = sorted(generateur.randint(0, 50) for _ in range(generateur.randint(0, 20)))
            b = sorted(generateur.randint(0, 50) for _ in range(generateur.randint(0, 20)))
            compteur = [0]
            # WHEN
            resultat = fusionner(a, b, compteur)
            # THEN
            self.assertEqual(resultat, sorted(a + b))
            self.assertLessEqual(compteur[0], max(len(a) + len(b) - 1, 0))

    def test_deux_listes_de_100_000(self):
        """Pairs et impairs jusqu'a 200 000 : 199 999 comparaisons."""
        # GIVEN
        a, b = list(range(0, 200_000, 2)), list(range(1, 200_000, 2))
        compteur = [0]
        # WHEN
        resultat = fusionner(a, b, compteur)
        # THEN
        self.assertEqual(resultat, list(range(200_000)))
        self.assertEqual(compteur[0], 199_999)


class TestEx6SupprimerPendantLeParcours(unittest.TestCase):

    def test_le_piege_oublie_le_9(self):
        """La boucle avec remove() garde le 9, qui suivait le 8 retire."""
        # GIVEN
        notes = [8, 9, 12, 5, 15]
        # WHEN
        resultat = retirer_sous_la_moyenne_piege(notes)
        # THEN
        self.assertEqual(resultat, [9, 12, 15])

    def test_le_piege_tombe_juste_par_hasard(self):
        """Sans deux notes sous 10 qui se suivent, la version fausse donne la bonne reponse."""
        # GIVEN
        notes = [8, 12, 5, 15]
        # WHEN
        resultat = retirer_sous_la_moyenne_piege(notes)
        # THEN
        self.assertEqual(resultat, [12, 15])

    def test_la_correction(self):
        """La comprehension garde seulement les notes de 10 et plus."""
        # GIVEN
        notes = [8, 9, 12, 5, 15]
        # WHEN
        resultat = retirer_sous_la_moyenne(notes)
        # THEN
        self.assertEqual(resultat, [12, 15])

    def test_parcourir_une_copie(self):
        """En parcourant la copie notes[:], aucune note n'est sautee."""
        # GIVEN
        notes = [8, 9, 12, 5, 15]
        # WHEN
        resultat = retirer_en_parcourant_une_copie(notes)
        # THEN
        self.assertEqual(resultat, [12, 15])


class TestEx7Copies(unittest.TestCase):

    def test_grille_piege_et_corrigee(self):
        """[[0] * 3] * 3 : une case modifiee, trois lignes changent ; la comprehension corrige."""
        # GIVEN
        piege, juste = grille_piege(3, 3), grille(3, 3)
        # WHEN
        piege[0][0] = 1
        juste[0][0] = 1
        # THEN
        self.assertEqual(piege, [[1, 0, 0], [1, 0, 0], [1, 0, 0]])
        self.assertIs(piege[0], piege[1])
        self.assertEqual(juste, [[1, 0, 0], [0, 0, 0], [0, 0, 0]])
        self.assertIsNot(juste[0], juste[1])

    def test_alias_copie_superficielle_et_profonde(self):
        """L'alias et la copie superficielle partagent les listes interieures, la copie profonde non."""
        # GIVEN
        classes = [[12, 8], [15, 9]]
        alias, superficielle, profonde = copie_superficielle_et_profonde(classes)
        # WHEN
        superficielle[0].append(20)
        profonde[1].append(11)
        # THEN
        self.assertIs(alias, classes)
        self.assertIsNot(superficielle, classes)
        self.assertEqual(classes, [[12, 8, 20], [15, 9]])
        self.assertEqual(profonde, [[12, 8], [15, 9, 11]])


class TestEx8DictionnairesEtTuples(unittest.TestCase):

    def test_compter_mots(self):
        """« le » apparait 4 fois, la ponctuation et les majuscules sont ignorees."""
        # GIVEN
        phrase = "Le chat voit le chien, et le chien voit le chat."
        # WHEN
        compte = compter_mots(phrase)
        # THEN
        self.assertEqual(compte, {"le": 4, "chat": 2, "voit": 2, "chien": 2, "et": 1})

    def test_classement_par_note_puis_par_nom(self):
        """Note decroissante, et a egalite (14) l'ordre alphabetique : Lina avant Sami."""
        # GIVEN
        eleves = [("Lina", 14), ("Hugo", 17), ("Sami", 14), ("Emma", 9)]
        # WHEN / THEN
        self.assertEqual(classement(eleves), [("Hugo", 17), ("Lina", 14), ("Sami", 14), ("Emma", 9)])

    def test_un_tuple_ne_se_modifie_pas(self):
        """Affecter une case d'un tuple leve TypeError."""
        # GIVEN
        eleve = ("Lina", 14)
        # WHEN / THEN
        with self.assertRaises(TypeError):
            eleve[1] = 15


if __name__ == "__main__":
    unittest.main()
