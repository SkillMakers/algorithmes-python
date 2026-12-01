# Programmation linéaire : méthode graphique et simplexe, exercices corrigés

Vidéo : https://youtu.be/Pf7HaO950jw (playlist [Informatique théorique](https://www.youtube.com/playlist?list=PLT-BYxVemAYU))

Six exercices corrigés sur un seul énoncé suivi de bout en bout (un atelier qui fabrique des tables et des étagères) :
le modèle, la méthode graphique, le simplexe, puis l'interprétation du tableau final. Chaque réponse de la vidéo est
calculée par le programme (`preuves/demo.txt`) et vérifiée par 19 tests.

| Fichier | Contenu |
|---|---|
| [`simplexe.py`](simplexe.py) | le simplexe en tableaux (fractions exactes), la méthode graphique à deux variables, le dual |
| [`demo.py`](demo.py) | les exercices 1 à 6, exécutés |
| [`test_simplexe.py`](test_simplexe.py) | 19 tests (`unittest`), dont 300 problèmes tirés au hasard où simplexe et méthode graphique doivent tomber d'accord |

```
python demo.py
python -m unittest -v test_simplexe
```

Testé avec Python 3.15.1 et 3.11, sans aucune bibliothèque à installer (si `scipy` est présent, un test compare en
plus le résultat à `scipy.optimize.linprog`).

Les exercices :
1. modéliser : max z = 40x + 30y, montage x + y ≤ 8, peinture 2x + y ≤ 12, bois x + 2y ≤ 15 ;
2. méthode graphique : la région admissible, les sommets, la droite de profit, l'optimum (4, 4) à 280 € ;
3. le simplexe : variables d'écart, tableau de départ, deux pivots, le chemin (0, 0) → (6, 0) → (4, 4) ;
4. interpréter le tableau final : ressources saturées et prix fictifs (+20 €, +10 €, 0 €), vérifiés en ajoutant une heure ;
5. minimiser un coût (mélange de deux aliments) et le dual ;
6. les cas particuliers : infinité de solutions, problème non borné, problème impossible.
