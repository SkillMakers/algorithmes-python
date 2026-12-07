"""Tests : chaque resultat cite dans la video est verifie ici.

    python -m unittest -v test_algorithmique
"""
import calendar
import math
import random
import unittest

from algorithmique import (bissextile, bissextile_naif, compter_pairs, compter_pairs_oubli, echanger,
                           echanger_faux, est_premier, est_premier_naif, inverser_nombre, moyenne, moyenne_faux,
                           pgcd, pyramide, somme_chiffres, somme_jusqu_a, somme_jusqu_a_faux, syracuse, triangle)


class TestCours(unittest.TestCase):

    def test_range_exclut_la_borne_de_fin(self):
        """« Pour i de 1 a 5 » s'ecrit range(1, 5 + 1)."""
        # WHEN / THEN
        self.assertEqual(list(range(1, 5)), [1, 2, 3, 4])
        self.assertEqual(list(range(1, 5 + 1)), [1, 2, 3, 4, 5])


class TestEx1Echange(unittest.TestCase):

    def test_version_fausse_perd_a(self):
        """a = 5, b = 8 : la version fausse donne 8 et 8."""
        # WHEN
        resultat = echanger_faux(5, 8)
        # THEN
        self.assertEqual(resultat, (8, 8))

    def test_echange_avec_temp(self):
        """Avec la variable temporaire : 8 et 5, comme a, b = b, a."""
        # GIVEN
        a, b = 5, 8
        # WHEN
        resultat = echanger(a, b)
        a, b = b, a
        # THEN
        self.assertEqual(resultat, (8, 5))
        self.assertEqual((a, b), (8, 5))


class TestEx2Chiffres(unittest.TestCase):

    def test_2026(self):
        """2026 : somme des chiffres 10, nombre inverse 6202 ; 1200 inverse donne 21."""
        # WHEN / THEN
        self.assertEqual(somme_chiffres(2026), 10)
        self.assertEqual(inverser_nombre(2026), 6202)
        self.assertEqual(inverser_nombre(1200), 21)

    def test_egal_au_calcul_par_chaine(self):
        """Sur 500 entiers au hasard, meme resultat qu'en passant par les chaines."""
        # GIVEN
        rng = random.Random(73)
        for _ in range(500):
            n = rng.randint(0, 10**9)
            # WHEN / THEN
            self.assertEqual(somme_chiffres(n), sum(int(c) for c in str(n)))
            self.assertEqual(inverser_nombre(n), int(str(n)[::-1]))

    def test_zero_et_negatif(self):
        """0 donne 0 ; un negatif est refuse."""
        # WHEN / THEN
        self.assertEqual((somme_chiffres(0), inverser_nombre(0)), (0, 0))
        with self.assertRaises(ValueError):
            somme_chiffres(-5)
        with self.assertRaises(ValueError):
            inverser_nombre(-5)


class TestEx3Pgcd(unittest.TestCase):

    def test_1071_462(self):
        """pgcd(1071, 462) = 21 en 3 tours : restes 147, 21, 0."""
        # GIVEN
        trace = []
        # WHEN
        resultat = pgcd(1071, 462, trace)
        # THEN
        self.assertEqual(resultat, 21)
        self.assertEqual(trace, [(1071, 462, 147), (462, 147, 21), (147, 21, 0)])

    def test_egal_a_math_gcd(self):
        """Sur 500 couples au hasard, le resultat est celui de math.gcd."""
        # GIVEN
        rng = random.Random(1071)
        for _ in range(500):
            a, b = rng.randint(1, 10**6), rng.randint(1, 10**6)
            # WHEN / THEN
            self.assertEqual(pgcd(a, b), math.gcd(a, b))

    def test_ordre_des_arguments_indifferent(self):
        """Si a < b, le premier tour les echange : pgcd(462, 1071) = 21 aussi."""
        # WHEN / THEN
        self.assertEqual(pgcd(462, 1071), 21)

    def test_b_nul(self):
        """b = 0 : la boucle ne tourne pas, le PGCD vaut a (comme math.gcd)."""
        # WHEN / THEN
        self.assertEqual((pgcd(12, 0), pgcd(0, 12)), (12, 12))

    def test_negatif_ou_deux_zeros_refuses(self):
        """Un negatif, ou a = b = 0 : ValueError."""
        # WHEN / THEN
        for a, b in ((-4, 6), (4, -6), (0, 0)):
            with self.assertRaises(ValueError):
                pgcd(a, b)


class TestEx4Premier(unittest.TestCase):

    def test_nombre_de_divisions(self):
        """97 : 95 divisions contre 8 ; 1 000 003 : 1 000 001 contre 999."""
        # WHEN / THEN
        self.assertEqual(est_premier_naif(97), (True, 95))
        self.assertEqual(est_premier(97), (True, 8))
        self.assertEqual(est_premier_naif(1_000_003), (True, 1_000_001))
        self.assertEqual(est_premier(1_000_003), (True, 999))

    def test_cas_limites(self):
        """0 et 1 ne sont pas premiers, 2 l'est, 91 = 7 x 13 ne l'est pas."""
        # WHEN / THEN
        self.assertEqual([est_premier(n)[0] for n in (0, 1, 2, 91)], [False, False, True, False])

    def test_deux_versions_d_accord(self):
        """De 0 a 2 000, les deux versions donnent la meme reponse."""
        # WHEN / THEN
        for n in range(2001):
            self.assertEqual(est_premier(n)[0], est_premier_naif(n)[0], n)


class TestEx5Syracuse(unittest.TestCase):

    def test_6_et_27(self):
        """6 : 8 etapes, altitude 16 ; 27 : 111 etapes, altitude 9 232."""
        # WHEN / THEN
        self.assertEqual(syracuse(6), (8, 16))
        self.assertEqual(syracuse(27), (111, 9232))

    def test_1(self):
        """Partir de 1 : temps de vol 0."""
        # WHEN / THEN
        self.assertEqual(syracuse(1), (0, 1))


class TestEx6BouclesImbriquees(unittest.TestCase):

    def test_triangle_et_pyramide(self):
        """Hauteur 4 : 10 etoiles dans le triangle, 16 dans la pyramide."""
        # WHEN
        t, p = triangle(4), pyramide(4)
        # THEN
        self.assertEqual(t, ["*", "**", "***", "****"])
        self.assertEqual(p, ["   *", "  ***", " *****", "*******"])
        self.assertEqual(sum(len(ligne) for ligne in t), 10)
        self.assertEqual(sum(ligne.count("*") for ligne in p), 16)


class TestEx7Erreurs(unittest.TestCase):

    def test_boucle_infinie(self):
        """Sans i = i + 1, la boucle ne s'arrete pas (le garde-fou l'arrete a 1 000 tours)."""
        # WHEN / THEN
        with self.assertRaises(RuntimeError):
            compter_pairs_oubli(10, 1000)
        self.assertEqual(compter_pairs(10), 5)

    def test_somme_dans_la_boucle(self):
        """[12, 8, 15, 9] : 2,25 au lieu de 11."""
        # GIVEN
        notes = [12, 8, 15, 9]
        # WHEN / THEN
        self.assertEqual(moyenne_faux(notes), 2.25)
        self.assertEqual(moyenne(notes), 11.0)

    def test_moyenne_liste_vide(self):
        """Une liste vide n'a pas de moyenne : ValueError."""
        # WHEN / THEN
        with self.assertRaises(ValueError):
            moyenne([])

    def test_borne_de_range(self):
        """Somme de 1 a 10 : 45 au lieu de 55."""
        # WHEN / THEN
        self.assertEqual(somme_jusqu_a_faux(10), 45)
        self.assertEqual(somme_jusqu_a(10), 55)


class TestEx8Bissextile(unittest.TestCase):

    def test_les_quatre_annees(self):
        """2024 et 2000 bissextiles ; 1900 et 2100 non, alors qu'elles sont divisibles par 4."""
        # GIVEN
        annees = [2024, 2000, 1900, 2100]
        # WHEN / THEN
        self.assertEqual([bissextile(a) for a in annees], [True, True, False, False])
        self.assertEqual([bissextile_naif(a) for a in annees], [True, True, True, True])

    def test_egal_au_module_calendar(self):
        """De 1583 a 3000, la regle complete donne la reponse de calendar.isleap."""
        # WHEN / THEN
        for annee in range(1583, 3001):
            self.assertEqual(bissextile(annee), calendar.isleap(annee), annee)

    def test_version_naive_fausse_trois_siecles_sur_quatre(self):
        """De 1601 a 2400, la version naive se trompe sur 1700, 1800, 1900, 2100, 2200, 2300."""
        # WHEN
        erreurs = [a for a in range(1601, 2401) if bissextile_naif(a) != calendar.isleap(a)]
        # THEN
        self.assertEqual(erreurs, [1700, 1800, 1900, 2100, 2200, 2300])


if __name__ == "__main__":
    unittest.main()
