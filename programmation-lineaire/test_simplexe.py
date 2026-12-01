"""Tests : chaque resultat cite dans la video est verifie ici.

    python -m unittest -v test_simplexe
"""
import random
import unittest
from fractions import Fraction

from simplexe import dual_de_min, methode_graphique, simplexe, sommets

OBJECTIF = (40, 30)
CONTRAINTES = [(1, 1, "<=", 8), (2, 1, "<=", 12), (1, 2, "<=", 15)]
A = [[1, 1], [2, 1], [1, 2]]
B = [8, 12, 15]


class TestMethodeGraphique(unittest.TestCase):

    def test_sommets_de_l_atelier(self):
        """Les cinq sommets de la region admissible et leur profit."""
        # WHEN
        g = methode_graphique(OBJECTIF, CONTRAINTES)
        # THEN
        self.assertEqual([p for p, _ in g["sommets"]],
                         [(0, 0), (0, Fraction(15, 2)), (1, 7), (4, 4), (6, 0)])
        self.assertEqual([z for _, z in g["sommets"]], [0, 225, 250, 280, 240])
        self.assertEqual((g["statut"], g["optimum"], g["z"]), ("optimal", [(4, 4)], 280))

    def test_que_des_tables_rapporte_moins(self):
        """Six tables au plus, 240 EUR, contre 280 EUR pour le bon melange."""
        # WHEN
        que_tables = methode_graphique((1, 0), CONTRAINTES + [(0, 1, "<=", 0)])
        # THEN
        x, y = que_tables["optimum"][0]
        self.assertEqual((x, y), (6, 0))
        self.assertEqual(40 * x + 30 * y, 240)

    def test_minimisation(self):
        """Le melange le moins cher : 3 kg et 1 kg, 9 EUR, dans une region non bornee."""
        # WHEN
        m = methode_graphique((2, 3), [(1, 1, ">=", 4), (1, 3, ">=", 6)], sens="min")
        # THEN
        self.assertEqual((m["statut"], m["optimum"], m["z"]), ("optimal", [(3, 1)], 9))

    def test_infinite_de_solutions(self):
        """Objectif parallele a la contrainte de montage : deux sommets optimaux, toute l'arete entre eux."""
        # WHEN
        g = methode_graphique((40, 40), CONTRAINTES)
        # THEN
        self.assertEqual((g["optimum"], g["z"]), ([(1, 7), (4, 4)], 320))

    def test_non_borne_et_impossible(self):
        """Une region ouverte vers le haut, puis une region vide."""
        # WHEN / THEN
        self.assertEqual(methode_graphique((1, 1), [(1, -1, "<=", 2), (-1, 1, "<=", 3)])["statut"], "non borne")
        self.assertEqual(methode_graphique((1, 1), [(1, 1, "<=", 2), (1, 1, ">=", 5)])["statut"], "impossible")

    def test_region_non_bornee_mais_minimum_fini(self):
        """Minimiser sur une region ouverte n'est pas un probleme non borne."""
        # WHEN
        m = methode_graphique((1, 1), [(1, 1, ">=", 4)], sens="min")
        # THEN
        self.assertEqual((m["statut"], m["z"]), ("optimal", 4))


class TestSimplexe(unittest.TestCase):

    def test_trois_tableaux_et_leurs_pivots(self):
        """Entre x (sort e2, pivot 2), puis y (sort e1, pivot 1/2), puis optimal."""
        # WHEN
        s = simplexe(OBJECTIF, A, B, noms=["x", "y"])
        # THEN
        t1, t2, t3 = s["tableaux"]
        self.assertEqual((t1["entrante"], t1["sortante"], t1["rapports"]), ("x", "e2", {"e1": 8, "e2": 6, "e3": 15}))
        self.assertEqual(t1["lignes"][1][0], 2)
        self.assertEqual((t2["entrante"], t2["sortante"], t2["rapports"]), ("y", "e1", {"e1": 4, "x": 12, "e3": 6}))
        self.assertEqual(t2["lignes"][0][1], Fraction(1, 2))
        self.assertEqual(t2["z"], [0, 10, 0, -20, 0, 240])
        self.assertEqual((t3["entrante"], t3["z"]), (None, [0, 0, -20, -10, 0, 280]))

    def test_solution_ecarts_et_prix_fictifs(self):
        """x = y = 4, 280 EUR ; 3 planches de reste ; prix fictifs 20, 10 et 0."""
        # WHEN
        s = simplexe(OBJECTIF, A, B, noms=["x", "y"])
        # THEN
        sol = s["solution"]
        self.assertEqual((s["statut"], sol["x"], sol["y"], s["z"]), ("optimal", 4, 4, 280))
        self.assertEqual((sol["e1"], sol["e2"], sol["e3"]), (0, 0, 3))
        self.assertEqual(s["prix_fictifs"], [20, 10, 0])

    def test_prix_fictif_verifie_en_ajoutant_une_unite(self):
        """Une heure de montage en plus : +20 ; de peinture : +10 ; une planche : +0."""
        for i, gain in enumerate([20, 10, 0]):
            with self.subTest(ressource=i):
                # GIVEN
                b2 = list(B)
                b2[i] += 1
                # WHEN
                z2 = simplexe(OBJECTIF, A, b2)["z"]
                # THEN
                self.assertEqual(z2 - 280, gain)

    def test_le_simplexe_suit_les_sommets(self):
        """Chaque tableau est un sommet : (0, 0), puis (6, 0), puis (4, 4)."""
        # WHEN
        s = simplexe(OBJECTIF, A, B, noms=["x", "y"])
        # THEN
        def valeur(t, nom):
            return t["lignes"][t["base"].index(nom)][-1] if nom in t["base"] else 0
        self.assertEqual([(valeur(t, "x"), valeur(t, "y")) for t in s["tableaux"]], [(0, 0), (6, 0), (4, 4)])

    def test_dual_de_la_minimisation(self):
        """Le dual vaut 9, et ses prix fictifs sont la solution 3 et 1."""
        # GIVEN
        c, A2, b = dual_de_min((2, 3), [[1, 1], [1, 3]], [4, 6])
        # WHEN
        d = simplexe(c, A2, b)
        # THEN
        self.assertEqual((c, A2, b), ([4, 6], [[1, 1], [1, 3]], [2, 3]))
        self.assertEqual((d["z"], d["prix_fictifs"]), (9, [3, 1]))

    def test_cas_particuliers(self):
        """Coefficient nul hors base = infinite de solutions ; colonne sans positif = non borne."""
        # WHEN
        inf = simplexe((40, 40), A, B, noms=["x", "y"])
        nb = simplexe((1, 1), [[1, -1], [-1, 1]], [2, 3])
        # THEN
        fin = inf["tableaux"][-1]
        nuls = [c for c in fin["colonnes"] if c not in fin["base"] and fin["z"][fin["colonnes"].index(c)] == 0]
        self.assertEqual((inf["z"], nuls), (320, ["e2"]))
        self.assertEqual(nb["statut"], "non borne")

    def test_pas_de_boucle_sur_l_exemple_de_beale(self):
        """L'exemple de Beale fait tourner la regle de Dantzig en rond ; le passage a Bland l'arrete."""
        # GIVEN
        c = [Fraction(3, 4), -20, Fraction(1, 2), -6]
        A2 = [[Fraction(1, 4), -8, -1, 9], [Fraction(1, 2), -12, Fraction(-1, 2), 3], [0, 0, 1, 0]]
        # WHEN
        s = simplexe(c, A2, [0, 0, 1])
        # THEN
        self.assertEqual((s["statut"], s["z"]), ("optimal", Fraction(5, 4)))

    def test_entrees_invalides_refusees(self):
        """Noms en double ou en nombre faux, lignes de mauvaise longueur, sens inconnu, couts negatifs."""
        # WHEN / THEN
        with self.assertRaises(ValueError):
            simplexe((1, 1), [[1, 0], [0, 1]], [2, 3], noms=["e1", "e2"])
        with self.assertRaises(ValueError):
            simplexe((1, 1), [[1, 1]], [2], noms=["x"])
        with self.assertRaises(ValueError):
            simplexe((1, 1), [[1, 1, 1]], [3])
        with self.assertRaises(ValueError):
            methode_graphique((1, 1), [(1, 1, "<", 4)])
        with self.assertRaises(ValueError):
            methode_graphique((40, 30), CONTRAINTES, sens="Max")
        with self.assertRaises(ValueError):
            dual_de_min((-1, 3), [[1, 1]], [4])

    def test_decimaux_et_egalite(self):
        """Des coefficients decimaux donnent les sommets exacts ; une egalite est respectee."""
        # WHEN
        g = methode_graphique((0, 1), [(0.3, 0.6, "<=", 0.7), (1, 0, "<=", 1)])
        e = methode_graphique((1, 1), [(1, 1, "=", 4)])
        # THEN
        self.assertEqual(g["z"], Fraction(7, 6))
        self.assertEqual(g["z"], simplexe((0, 1), [[0.3, 0.6], [1, 0]], [0.7, 1])["z"])
        self.assertEqual((e["statut"], e["z"]), ("optimal", 4))

    def test_second_membre_negatif_refuse(self):
        """b < 0 : l'origine n'est pas admissible, le simplexe simple ne s'applique pas."""
        # WHEN / THEN
        with self.assertRaises(ValueError):
            simplexe((1, 1), [[1, 1]], [-1])


class TestAccord(unittest.TestCase):

    def test_simplexe_et_methode_graphique_d_accord(self):
        """Sur 300 problemes tires au hasard, le simplexe trouve la meme valeur que les sommets."""
        rng = random.Random(70)
        for _ in range(300):
            # GIVEN
            c = (rng.randint(0, 9), rng.randint(0, 9))
            A2 = [[rng.randint(0, 6), rng.randint(0, 6)] for _ in range(rng.randint(1, 4))]
            b = [rng.randint(0, 20) for _ in A2]
            # WHEN
            s = simplexe(c, A2, b)
            g = methode_graphique(c, [(a1, a2, "<=", bi) for (a1, a2), bi in zip(A2, b)])
            # THEN
            self.assertEqual(s["statut"] == "non borne", g["statut"] == "non borne", (c, A2, b))
            if s["statut"] == "optimal":
                self.assertEqual(s["z"], g["z"], (c, A2, b))

    def test_accord_avec_scipy(self):
        """Meme valeur que scipy.optimize.linprog (si scipy est installe)."""
        try:
            from scipy.optimize import linprog
        except ImportError:
            self.skipTest("scipy absent")
        # WHEN
        r = linprog([-40, -30], A_ub=A, b_ub=B, bounds=[(0, None)] * 2, method="highs")
        # THEN
        self.assertAlmostEqual(-r.fun, 280)
        self.assertAlmostEqual(r.x[0], 4)
        self.assertAlmostEqual(r.x[1], 4)

    def test_sommets_sans_contrainte(self):
        """Sans contrainte, le seul sommet est l'origine."""
        # WHEN / THEN
        self.assertEqual(sommets([]), [(0, 0)])


if __name__ == "__main__":
    unittest.main()
