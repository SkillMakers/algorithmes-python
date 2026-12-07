"""Algorithmique : les exercices corriges de la video, traduits du pseudo-code en Python.

Le pseudo-code de chaque exercice est dans `pseudo/` ; chaque fonction en garde les noms de
variables et la structure, sans bibliotheque (quelques controles d'entree en plus). `demo.py` execute tout et `test_algorithmique.py` verifie chaque resultat
cite dans la video.

    python demo.py
    python -m unittest -v test_algorithmique
"""


# --- Ex 1 : echanger deux variables -----------------------------------------------------------

def echanger_faux(a, b):
    """La version fausse : apres a = b, l'ancienne valeur de a est perdue."""
    a = b
    b = a
    return a, b


def echanger(a, b):
    """L'echange avec une variable temporaire, comme en pseudo-code."""
    temp = a
    a = b
    b = temp
    return a, b


# --- Ex 2 : somme des chiffres et nombre inverse ----------------------------------------------

def somme_chiffres(n):
    """Somme des chiffres d'un entier positif ou nul : n % 10 donne le dernier chiffre,
    n // 10 le retire."""
    if n < 0:
        raise ValueError("n doit etre positif ou nul")
    somme = 0
    while n > 0:
        somme = somme + n % 10
        n = n // 10
    return somme


def inverser_nombre(n):
    """Les chiffres de n dans l'ordre inverse. Les zeros de fin disparaissent : 1200 donne 21."""
    if n < 0:
        raise ValueError("n doit etre positif ou nul")
    inverse = 0
    while n > 0:
        inverse = inverse * 10 + n % 10
        n = n // 10
    return inverse


# --- Ex 3 : PGCD par l'algorithme d'Euclide ---------------------------------------------------

def pgcd(a, b, trace=None):
    """PGCD de deux entiers positifs ou nuls, pas tous les deux nuls, par divisions successives.

    pgcd(a, 0) vaut a, comme dans le pseudo-code (la boucle ne tourne pas). Si `trace` est une
    liste, chaque tour y ajoute le triplet (a, b, reste) : c'est le tableau de suivi.
    """
    if a < 0 or b < 0 or (a == 0 and b == 0):
        raise ValueError("a et b doivent etre positifs ou nuls, et pas tous les deux nuls")
    while b != 0:
        r = a % b
        if trace is not None:
            trace.append((a, b, r))
        a = b
        b = r
    return a


# --- Ex 4 : nombre premier ---------------------------------------------------------------------

def est_premier_naif(n):
    """Essaie tous les diviseurs de 2 a n - 1. Renvoie (premier ?, divisions essayees)."""
    tours = 0
    for d in range(2, n):
        tours = tours + 1
        if n % d == 0:
            return False, tours
    return n >= 2, tours


def est_premier(n):
    """S'arrete a la racine carree : si n = d x e avec d <= e, alors d x d <= n.

    Comme le pseudo-code : deux conditions, on s'arrete au premier diviseur trouve.
    Renvoie (premier ?, divisions essayees). d * d <= n evite la racine en virgule flottante.
    """
    premier = n >= 2
    tours = 0
    d = 2
    while premier and d * d <= n:
        tours = tours + 1
        if n % d == 0:
            premier = False
        d = d + 1
    return premier, tours


# --- Ex 5 : suite de Syracuse -------------------------------------------------------------------

def syracuse(n):
    """Temps de vol (nombre d'etapes pour arriver a 1) et altitude maximale.

    Pair : on divise par deux ; impair : 3n + 1. Que la suite atteigne toujours 1 est la
    conjecture de Syracuse, verifiee par ordinateur tres loin mais jamais demontree.
    """
    if n < 1:
        raise ValueError("n doit etre au moins 1")
    temps = 0
    altitude = n
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        temps = temps + 1
        if n > altitude:
            altitude = n
    return temps, altitude


# --- Ex 6 : boucles imbriquees ------------------------------------------------------------------

def triangle(hauteur):
    """Les lignes d'un triangle d'etoiles : la boucle interieure depend de la ligne i."""
    lignes = []
    for i in range(1, hauteur + 1):
        ligne = ""
        for j in range(1, i + 1):
            ligne = ligne + "*"
        lignes.append(ligne)
    return lignes


def pyramide(hauteur):
    """Pyramide centree : la ligne i a (hauteur - i) espaces puis (2i - 1) etoiles."""
    lignes = []
    for i in range(1, hauteur + 1):
        lignes.append(" " * (hauteur - i) + "*" * (2 * i - 1))
    return lignes


# --- Ex 7 : trouver l'erreur --------------------------------------------------------------------

def compter_pairs_oubli(n, tours_max):
    """Erreur 1 : i n'avance jamais. Le garde-fou tours_max sert seulement a la demo."""
    i = 1
    compte = 0
    tours = 0
    while i <= n:
        tours = tours + 1
        if tours > tours_max:
            raise RuntimeError(f"boucle infinie : arretee apres {tours_max} tours")
        if i % 2 == 0:
            compte = compte + 1
        # i = i + 1 oublie
    return compte


def compter_pairs(n):
    """Les nombres pairs de 1 a n."""
    i = 1
    compte = 0
    while i <= n:
        if i % 2 == 0:
            compte = compte + 1
        i = i + 1
    return compte


def moyenne_faux(notes):
    """Erreur 2 : somme remise a zero a chaque tour, il ne reste que la derniere note.

    La liste ne doit pas etre vide (sinon somme n'est jamais definie)."""
    for note in notes:
        somme = 0
        somme = somme + note
    return somme / len(notes)


def moyenne(notes):
    """La moyenne : somme initialisee une seule fois, avant la boucle."""
    if not notes:
        raise ValueError("la liste de notes est vide")
    somme = 0
    for note in notes:
        somme = somme + note
    return somme / len(notes)


def somme_jusqu_a_faux(n):
    """Erreur 3 : « Pour i de 1 a n » traduit par range(1, n), qui s'arrete a n - 1."""
    somme = 0
    for i in range(1, n):
        somme = somme + i
    return somme


def somme_jusqu_a(n):
    """1 + 2 + ... + n : range(1, n + 1), la borne de fin de range est exclue."""
    somme = 0
    for i in range(1, n + 1):
        somme = somme + i
    return somme


# --- Ex 8 : annee bissextile --------------------------------------------------------------------

def bissextile_naif(annee):
    """La version incomplete : divisible par 4."""
    return annee % 4 == 0


def bissextile(annee):
    """Calendrier gregorien : divisible par 4 mais pas par 100, ou divisible par 400."""
    return (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0
