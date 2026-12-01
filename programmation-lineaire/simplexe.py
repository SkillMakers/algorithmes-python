"""Programmation lineaire : methode graphique et simplexe, sans bibliotheque.

Tous les calculs se font en fractions exactes (`fractions.Fraction`) : un tableau du simplexe
affiche 1/2 et 3/2, comme sur la copie d'examen, jamais 0.49999999.

    python demo.py
    python -m unittest -v test_simplexe
"""
from fractions import Fraction


def _frac(v):
    """Un nombre en fraction exacte ; un decimal passe par son ecriture (0.1 -> 1/10, pas 3602879701896397/...)."""
    return Fraction(str(v)) if isinstance(v, float) else Fraction(v)


# --- La methode du simplexe (tableaux) --------------------------------------------------------

def simplexe(c, A, b, noms=None):
    """Maximise c.x sous A x <= b et x >= 0, avec b >= 0, par la methode des tableaux.

    Renvoie un dictionnaire :
      - statut : "optimal" ou "non borne" ;
      - tableaux : chaque tableau rencontre, avec la colonne entrante et la ligne sortante ;
      - solution : valeur de chaque variable (variables d'ecart comprises) ;
      - z : valeur de l'objectif ;
      - prix_fictifs : gain de z pour une unite de plus de chaque ressource (b_i + 1), tant que
        la base reste optimale.

    La ligne z du tableau contient les coefficients de l'objectif exprime avec les variables
    hors base (z = valeur + somme coef * variable) : une variable entre tant qu'un coefficient
    est positif. Regle de Dantzig : le plus grand coefficient positif ; a egalite, la variable
    la plus a gauche. La ligne qui sort a le plus petit rapport second membre / coefficient,
    calcule seulement sur les coefficients strictement positifs.

    Sur un probleme degenere, la regle de Dantzig peut tourner en rond (exemple de Beale, 1955) :
    si une base revient, on passe a la regle de Bland (la premiere variable a coefficient positif),
    qui garantit l'arret.
    """
    m, n = len(A), len(c)
    if len(b) != m or any(len(ligne) != n for ligne in A):
        raise ValueError(f"dimensions : A doit avoir {len(b)} lignes de {n} coefficients")
    if any(v < 0 for v in b):
        raise ValueError("second membre negatif : il faut la methode en deux phases")
    noms = list(noms) if noms else [f"x{j + 1}" for j in range(n)]
    colonnes = noms + [f"e{i + 1}" for i in range(m)]
    if len(noms) != n or len(set(colonnes)) != len(colonnes):
        raise ValueError(f"il faut {n} noms distincts, differents de e1 a e{m}")
    lignes = [[_frac(v) for v in A[i]] + [Fraction(int(k == i)) for k in range(m)] + [_frac(b[i])]
              for i in range(m)]
    ligne_z = [_frac(v) for v in c] + [Fraction(0)] * m + [Fraction(0)]   # dernier = valeur de z
    base = list(range(n, n + m))
    tableaux = []
    deja_vues, bland = set(), False

    while True:
        if tuple(sorted(base)) in deja_vues:
            bland = True
        deja_vues.add(tuple(sorted(base)))
        if bland:
            entrante = next((j for j in range(n + m) if ligne_z[j] > 0), 0)
        else:
            entrante = max(range(n + m), key=lambda j: (ligne_z[j], -j))
        if ligne_z[entrante] <= 0:
            tableaux.append(_photo(colonnes, lignes, ligne_z, base, None, None, {}))
            statut = "optimal"
            break
        rapports = {i: lignes[i][-1] / lignes[i][entrante] for i in range(m) if lignes[i][entrante] > 0}
        if not rapports:
            tableaux.append(_photo(colonnes, lignes, ligne_z, base, entrante, None, {}))
            statut = "non borne"
            break
        # plus petit rapport ; a egalite, la variable de base la plus a gauche (regle de Bland)
        sortante = min(rapports, key=lambda i: (rapports[i], base[i]))
        tableaux.append(_photo(colonnes, lignes, ligne_z, base, entrante, sortante, rapports))
        _pivoter(lignes, ligne_z, sortante, entrante)
        base[sortante] = entrante

    solution = {nom: Fraction(0) for nom in colonnes}
    for i, j in enumerate(base):
        solution[colonnes[j]] = lignes[i][-1]
    return {
        "statut": statut,
        "tableaux": tableaux,
        "solution": solution,
        "z": ligne_z[-1],
        "prix_fictifs": [-ligne_z[n + i] for i in range(m)],
    }


def _pivoter(lignes, ligne_z, r, s):
    """Pivot sur la case (ligne r, colonne s) : la colonne s devient 0 partout, sauf 1 en ligne r."""
    p = lignes[r][s]
    lignes[r] = [v / p for v in lignes[r]]
    for i, l in enumerate(lignes):
        if i != r and l[s] != 0:
            f = l[s]
            lignes[i] = [a - f * b for a, b in zip(l, lignes[r])]
    f = ligne_z[s]
    # la ligne z suit la meme regle ; sa derniere case est +z (et non -z) : on ajoute au lieu de retrancher
    nouvelle = [a - f * b for a, b in zip(ligne_z[:-1], lignes[r][:-1])]
    ligne_z[:] = nouvelle + [ligne_z[-1] + f * lignes[r][-1]]


def _photo(colonnes, lignes, ligne_z, base, entrante, sortante, rapports):
    return {
        "colonnes": list(colonnes),
        "base": [colonnes[j] for j in base],
        "lignes": [list(l) for l in lignes],
        "z": list(ligne_z),
        "entrante": None if entrante is None else colonnes[entrante],
        "sortante": None if sortante is None else colonnes[base[sortante]],
        "pivot": None if sortante is None else (sortante, entrante),
        "rapports": {colonnes[base[i]]: r for i, r in rapports.items()},
    }


def texte(v):
    """Une fraction comme sur une copie : 4, -20, 1/2, -3/2."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def afficher(tableau):
    """Le tableau en texte, colonnes alignees ; la case pivot entre crochets."""
    cols = tableau["colonnes"]
    larg = 7
    lignes = ["base " + "".join(f"{c:>{larg}}" for c in cols) + f"{'b':>{larg}}"]
    for i, (nom, l) in enumerate(zip(tableau["base"], tableau["lignes"])):
        cases = []
        for j, v in enumerate(l):
            s = texte(v)
            if tableau["pivot"] == (i, j):
                s = f"[{s}]"
            cases.append(f"{s:>{larg}}")
        lignes.append(f"{nom:<5}" + "".join(cases))
    lignes.append(f"{'z':<5}" + "".join(f"{texte(v):>{larg}}" for v in tableau["z"]))
    return lignes


# --- La methode graphique (deux variables) ----------------------------------------------------

SENS = ("<=", ">=", "=")


def _exactes(contraintes):
    """Les contraintes (a, b, sens, c) en fractions exactes ; un sens inconnu est refuse."""
    res = []
    for a, b, sens, c in contraintes:
        if sens not in SENS:
            raise ValueError(f"sens de contrainte inconnu : {sens!r} (attendu <=, >= ou =)")
        res.append((_frac(a), _frac(b), sens, _frac(c)))
    return res


def _respecte(v, sens, c):
    return v <= c if sens == "<=" else v >= c if sens == ">=" else v == c


def admissible(point, contraintes):
    """Le point (x, y) respecte-t-il x >= 0, y >= 0 et chaque contrainte (a, b, sens, c) ?"""
    x, y = point
    if x < 0 or y < 0:
        return False
    return all(_respecte(a * x + b * y, sens, c) for a, b, sens, c in _exactes(contraintes))


def sommets(contraintes):
    """Les sommets de la region admissible : intersections de deux droites qui respectent tout.

    Chaque contrainte a x + b y (<= ou >=) c donne la droite a x + b y = c ; les axes
    x = 0 et y = 0 en font partie. Deux droites paralleles ne se coupent pas.
    """
    contraintes = _exactes(contraintes)
    droites = [(a, b, c) for a, b, _, c in contraintes]
    droites += [(Fraction(1), Fraction(0), Fraction(0)), (Fraction(0), Fraction(1), Fraction(0))]
    points = set()
    for i in range(len(droites)):
        for j in range(i + 1, len(droites)):
            a1, b1, c1 = droites[i]
            a2, b2, c2 = droites[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            p = ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)
            if admissible(p, contraintes):
                points.add(p)
    return sorted(points)


def methode_graphique(objectif, contraintes, sens="max"):
    """Resout un programme a deux variables par les sommets de la region admissible.

    Renvoie un dictionnaire : statut ("optimal", "impossible" ou "non borne"), sommets avec la
    valeur de z en chacun, optimum (la liste des sommets optimaux : plusieurs si l'objectif est
    parallele a une contrainte) et z.
    """
    if sens not in ("max", "min"):
        raise ValueError(f"sens doit valoir 'max' ou 'min', pas {sens!r}")
    contraintes = _exactes(contraintes)
    cx, cy = (_frac(v) for v in objectif)
    pts = sommets(contraintes)
    if not pts:
        return {"statut": "impossible", "sommets": [], "optimum": [], "z": None}
    valeurs = [(p, cx * p[0] + cy * p[1]) for p in pts]
    signe = 1 if sens == "max" else -1
    # Region non bornee : une direction d >= 0 qu'on peut suivre a l'infini en ameliorant z.
    # En deux dimensions, il suffit d'essayer les axes et la direction de chaque droite.
    for d in _directions(contraintes):
        if _direction_admissible(d, contraintes) and signe * (cx * d[0] + cy * d[1]) > 0:
            return {"statut": "non borne", "sommets": valeurs, "optimum": [], "z": None}
    meilleur = max(signe * z for _, z in valeurs) * signe
    return {
        "statut": "optimal",
        "sommets": valeurs,
        "optimum": [p for p, z in valeurs if z == meilleur],
        "z": meilleur,
    }


def _directions(contraintes):
    ds = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))]
    for a, b, _, _ in contraintes:
        ds += [(Fraction(b), Fraction(-a)), (Fraction(-b), Fraction(a))]
    return ds


def _direction_admissible(d, contraintes):
    """Peut-on avancer sans fin dans la direction d ? (d >= 0, et chaque contrainte reste vraie)"""
    if d[0] < 0 or d[1] < 0:
        return False
    return all(_respecte(a * d[0] + b * d[1], sens, 0) for a, b, sens, _ in contraintes)


# --- Le dual ----------------------------------------------------------------------------------

def dual_de_min(c, A, b):
    """Le dual de « min c.x sous A x >= b, x >= 0 » : « max b.u sous transposee(A) u <= c, u >= 0 ».

    Les deux ont la meme valeur optimale, et les prix fictifs du dual sont la solution x du
    probleme de depart : un probleme de minimisation se resout avec le simplexe des <=.
    Condition : des couts c >= 0, qui deviennent le second membre du dual.
    """
    if not A or any(v < 0 for v in c):
        raise ValueError("le dual se resout ainsi seulement avec au moins une contrainte et des couts >= 0")
    At = [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]
    return list(b), At, list(c)
