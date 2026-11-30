# Listes en Python : exercices corrigés

Vidéo : https://youtu.be/zZxtIjURoF4 (playlist [Python](https://www.youtube.com/playlist?list=PLe6-9MbhEih4iKO3s9BT_tp4VyfGJvDiB))

Huit exercices corrigés sur les listes, du plus simple au sujet d'examen, avec les dictionnaires et les tuples.
Chaque réponse de la vidéo est calculée par le programme (`preuves/demo.txt`) et vérifiée par 21 tests.

| Fichier | Contenu |
|---|---|
| [`listes.py`](listes.py) | une fonction par exercice, et les versions piégées à côté des corrections |
| [`demo.py`](demo.py) | le cours et les exercices 1 à 8, exécutés |
| [`test_listes.py`](test_listes.py) | 21 tests (`unittest`) |

```
python demo.py
python -m unittest -v test_listes
```

Testé avec Python 3.15.1 et 3.11, sans aucune bibliothèque à installer.

Les exercices :
1. somme, moyenne, meilleure note et sa position, sans `sum()` ni `max()` ;
2. compter les réponses d'un QCM, puis supprimer les doublons en gardant l'ordre ;
3. trier et inverser : le piège de `resultat = t.sort()`, qui vaut `None` ;
4. les carrés des nombres pairs, avec une boucle puis en compréhension ;
5. fusionner deux listes triées sans tout retrier (n - 1 comparaisons au plus) ;
6. le piège : retirer des éléments pendant qu'on parcourt la liste (une note est sautée, sans erreur) ;
7. le signe égal ne copie pas : `copy`, `deepcopy`, et la grille `[[0] * 3] * 3` dont les trois lignes changent ensemble ;
8. dictionnaires et tuples : compter les mots d'une phrase, classer des élèves par note puis par nom.
