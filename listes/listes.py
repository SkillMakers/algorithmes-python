"""Listes en Python : les exercices corriges de la video, sans bibliotheque.

Chaque exercice a sa fonction ; `demo.py` les execute et `test_listes.py` verifie chaque
resultat cite dans la video.

    python demo.py
    python -m unittest -v test_listes
"""
import copy


# --- Ex 1 : somme, moyenne, maximum, sans les fonctions integrees ---------------------------

def statistiques(notes):
    """Somme, moyenne, plus grande note et sa position, en un seul parcours.

    On n'utilise ni sum(), ni max(), ni index() : c'est ce que demande l'exercice d'examen.
    La liste ne doit pas etre vide (pas de moyenne d'une liste vide).
    """
    if not notes:
        raise ValueError("la liste est vide")
    total = 0
    meilleure = notes[0]
    position = 0
    for i in range(len(notes)):
        total += notes[i]
        if notes[i] > meilleure:      # strictement : a egalite, on garde la premiere position
            meilleure = notes[i]
            position = i
    return total, total / len(notes), meilleure, position


# --- Ex 2 : compter les occurrences, supprimer les doublons ---------------------------------

def compter_occurrences(elements):
    """Un dictionnaire element -> nombre d'apparitions, en un seul parcours.

    Les elements servent de cles : ils doivent etre hachables (nombres, chaines, tuples), pas des listes.
    """
    compte = {}
    for x in elements:
        compte[x] = compte.get(x, 0) + 1
    return compte


def sans_doublons(elements):
    """Les elements sans doublons, dans l'ordre de leur premiere apparition.

    Un ensemble (set) memorise ce qu'on a deja vu ; la liste garde l'ordre. list(set(...))
    supprimerait aussi les doublons, mais l'ordre d'un ensemble n'est pas garanti.
    Comme pour un dictionnaire, les elements doivent etre hachables (pas des listes).
    """
    vus = set()
    resultat = []
    for x in elements:
        if x not in vus:
            vus.add(x)
            resultat.append(x)
    return resultat


# --- Ex 3 : trier et inverser ----------------------------------------------------------------

def inverser(elements):
    """Une nouvelle liste a l'envers, avec une boucle (la liste de depart n'est pas modifiee)."""
    resultat = []
    for i in range(len(elements) - 1, -1, -1):
        resultat.append(elements[i])
    return resultat


# --- Ex 4 : listes en comprehension -----------------------------------------------------------

def pairs_au_carre_boucle(nombres):
    """Le carre de chaque nombre pair, avec une boucle."""
    resultat = []
    for n in nombres:
        if n % 2 == 0:
            resultat.append(n * n)
    return resultat


def pairs_au_carre(nombres):
    """La meme chose en une ligne : une liste en comprehension."""
    return [n * n for n in nombres if n % 2 == 0]


# --- Ex 5 : fusionner deux listes triees -------------------------------------------------------

def fusionner(a, b, compteur=None):
    """Fusionne deux listes deja triees en une liste triee, en len(a) + len(b) - 1 comparaisons au plus.

    Deux indices avancent chacun dans sa liste ; a chaque tour on prend le plus petit des deux
    elements en tete. `compteur` (liste d'un element) compte les comparaisons.
    """
    i = j = 0
    resultat = []
    while i < len(a) and j < len(b):
        if compteur is not None:
            compteur[0] += 1
        if a[i] <= b[j]:              # <= : a egalite, l'element de a passe d'abord (tri stable)
            resultat.append(a[i])
            i += 1
        else:
            resultat.append(b[j])
            j += 1
    resultat.extend(a[i:])            # une des deux listes est epuisee : on recopie le reste de l'autre
    resultat.extend(b[j:])
    return resultat


# --- Ex 6 : supprimer pendant le parcours -------------------------------------------------------

def retirer_sous_la_moyenne_piege(notes):
    """LE PIEGE : retirer les notes sous 10 pendant qu'on parcourt la liste.

    remove() decale tous les elements suivants d'une case vers la gauche, mais la boucle for
    avance quand meme d'un indice : l'element qui suivait la note retiree n'est jamais examine.
    Aucune erreur n'est levee. Et avec des valeurs repetees, remove() retire la PREMIERE valeur egale :
    pas forcement celle que la boucle regarde.
    """
    for note in notes:
        if note < 10:
            notes.remove(note)
    return notes


def retirer_sous_la_moyenne(notes):
    """La correction : construire une nouvelle liste avec les notes a garder."""
    return [note for note in notes if note >= 10]


def retirer_en_parcourant_une_copie(notes):
    """Autre correction : parcourir une copie (la tranche notes[:]) et retirer dans l'original.

    La boucle avance dans la copie, qui ne bouge pas : aucune note n'est sautee.
    """
    for note in notes[:]:
        if note < 10:
            notes.remove(note)
    return notes


# --- Ex 7 : copies et listes de listes ----------------------------------------------------------

def grille_piege(lignes, colonnes):
    """LE PIEGE : [[0] * colonnes] * lignes repete la MEME liste interieure `lignes` fois."""
    return [[0] * colonnes] * lignes


def grille(lignes, colonnes):
    """La correction : une nouvelle liste interieure a chaque tour de la comprehension."""
    return [[0] * colonnes for _ in range(lignes)]


def copie_superficielle_et_profonde(classes):
    """Renvoie (alias, copie superficielle, copie profonde) d'une liste de listes."""
    return classes, classes.copy(), copy.deepcopy(classes)


# --- Ex 8 : dictionnaires et tuples -------------------------------------------------------------

def compter_mots(phrase):
    """Le nombre d'apparitions de chaque mot, en minuscules.

    Seuls les signes , . ; : ! ? sont retires (ceux de la phrase de l'exercice) : une apostrophe ou des
    guillemets resteraient colles aux mots.
    """
    for signe in ",.;:!?":
        phrase = phrase.replace(signe, " ")
    return compter_occurrences(phrase.lower().split())


def classement(eleves):
    """Trie des tuples (nom, note) par note decroissante ; a egalite, par nom.

    La cle renvoie un tuple : Python compare les tuples element par element.
    """
    return sorted(eleves, key=lambda eleve: (-eleve[1], eleve[0]))
