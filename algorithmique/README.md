# Algorithmique : exercices corrigés (pseudo-code et Python)

Vidéo : https://youtu.be/kM3urlDvIiw (playlist [Python](https://www.youtube.com/playlist?list=PLe6-9MbhEih4iKO3s9BT_tp4VyfGJvDiB))

Huit exercices d'algorithmique corrigés comme à l'examen : le pseudo-code, le tableau de suivi, puis la traduction en
Python. Chaque réponse de la vidéo est calculée par le programme (`preuves/demo.txt`) et vérifiée par 24 tests.

| Fichier | Contenu |
|---|---|
| [`pseudo/`](pseudo/) | le pseudo-code de chaque exercice, tel qu'il s'affiche dans la vidéo |
| [`algorithmique.py`](algorithmique.py) | une fonction par exercice, et les versions fausses à côté des corrections |
| [`demo.py`](demo.py) | l'accroche, le cours et les exercices 1 à 8, exécutés |
| [`test_algorithmique.py`](test_algorithmique.py) | 24 tests (`unittest`), dont des comparaisons avec `math.gcd` et `calendar.isleap` |

```
python demo.py
python -m unittest -v test_algorithmique
```

Testé avec Python 3.15.1 et 3.11, sans aucune bibliothèque à installer.

Les exercices :
1. échanger deux variables : pourquoi `a ← b` puis `b ← a` perd une valeur, et la variable temporaire ;
2. la somme des chiffres et le nombre à l'envers, avec `mod` et `div` (`%` et `//`), sans chaîne de caractères ;
3. le PGCD par l'algorithme d'Euclide, avec son tableau de suivi (pgcd(1071, 462) = 21 en 3 tours) ;
4. un nombre est-il premier ? Jusqu'à n - 1, puis jusqu'à la racine (97 : 95 divisions contre 8) ;
5. la suite de Syracuse : temps de vol et altitude (27 : 111 étapes, 9 232 au plus haut) ;
6. les boucles imbriquées : triangle et pyramide d'étoiles ;
7. trouver l'erreur : la boucle qui n'avance pas, la somme remise à zéro, la borne de `range` ;
8. l'année bissextile : « divisible par 4 » se trompe sur 1900 et 2100, la règle grégorienne complète.
