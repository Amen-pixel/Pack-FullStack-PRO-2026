"""Bibliothèque d'algorithmes classiques — chaque fonction est commentée et testée.

Lancer : python3 algorithmes.py
Objectif pédagogique : comprendre les compromis (temps, mémoire, lisibilité),
pas seulement recopier une réponse. En entretien, on te demandera :
- quelle est la complexité ?
- que se passe-t-il avec une liste vide / triée / inversée ?
- pourquoi cet algorithme plutôt qu'un autre ?
"""

from __future__ import annotations

from collections import deque
from typing import Hashable, TypeVar

T = TypeVar("T")


# ---------------------------------------------------------------------
# Recherche dichotomique (binary search)
# ---------------------------------------------------------------------
def recherche_dichotomique(valeurs: list[int], cible: int) -> int:
    """Retourne l'indice de `cible` dans une liste TRIÉE, ou -1.

    Idée : à chaque étape, compare la cible à l'élément du milieu.
    - égale -> trouvée ;
    - plus petite -> cherche à gauche ;
    - plus grande -> cherche à droite.
    Complexité : O(log n) comparaisons, O(1) mémoire. Prérequis : liste triée.
    Erreur classique : oublier +1/-1 sur les bornes -> boucle infinie ou indice faux.
    """
    bas, haut = 0, len(valeurs) - 1  # bornes incluses
    while bas <= haut:
        milieu = (bas + haut) // 2
        valeur = valeurs[milieu]
        if valeur == cible:
            return milieu
        if valeur < cible:
            bas = milieu + 1  # la cible est nécessairement à droite
        else:
            haut = milieu - 1  # la cible est nécessairement à gauche
    return -1  # absent : bas > haut, l'intervalle est vide


# ---------------------------------------------------------------------
# Tris : comprendre le compromis, pas seulement l'API intégrée
# ---------------------------------------------------------------------
def tri_insertion(valeurs: list[int]) -> list[int]:
    """Tri par insertion — O(n²) pire cas, excellent sur petites listes presque triées.

    Idée : construire la liste triée élément par élément en insérant chacun
    à sa place dans la partie déjà triée (comme trier des cartes à la main).
    """
    resultat = list(valeurs)  # copie : on ne mute jamais l'entrée de l'appelant
    for i in range(1, len(resultat)):
        courant = resultat[i]
        j = i - 1
        # Décale vers la droite les éléments plus grands que `courant`
        while j >= 0 and resultat[j] > courant:
            resultat[j + 1] = resultat[j]
            j -= 1
        resultat[j + 1] = courant
    return resultat


def tri_fusion(valeurs: list[int]) -> list[int]:
    """Tri fusion — O(n log n) garanti, O(n) mémoire : diviser puis fusionner.

    Idée : couper la liste en deux, trier récursivement, puis fusionner
    en prenant toujours le plus petit des deux premiers éléments restants.
    C'est l'algorithme à citer quand on veut une garantie, quel que soit l'ordre initial.
    """
    if len(valeurs) <= 1:
        return list(valeurs)
    milieu = len(valeurs) // 2
    gauche = tri_fusion(valeurs[:milieu])
    droite = tri_fusion(valeurs[milieu:])

    fusion: list[int] = []
    i = j = 0
    while i < len(gauche) and j < len(droite):
        if gauche[i] <= droite[j]:  # <= garde la stabilité (ordre d'origine conservé)
            fusion.append(gauche[i])
            i += 1
        else:
            fusion.append(droite[j])
            j += 1
    fusion.extend(gauche[i:])
    fusion.extend(droite[j:])
    return fusion


# ---------------------------------------------------------------------
# Parcours de graphes (BFS / DFS)
# ---------------------------------------------------------------------
def bfs(graphe: dict[Hashable, list[Hashable]], depart: Hashable) -> list[Hashable]:
    """Parcours en largeur : explore par couches de distance croissante.

    Idée : une file (deque) — on traite le premier entré d'abord (FIFO).
    Utile pour : plus court chemin non pondéré, niveaux d'un réseau social, crawlers.
    Complexité : O(V + E) où V = sommets, E = arêtes.
    """
    visites: list[Hashable] = []
    vus = {depart}
    file: deque[Hashable] = deque([depart])
    while file:
        noeud = file.popleft()  # premier entré, premier sorti
        visites.append(noeud)
        for voisin in graphe.get(noeud, []):
            if voisin not in vus:
                vus.add(voisin)  # marquer AVANT d'enfiler : évite les doublons/boucles
                file.append(voisin)
    return visites


def dfs(graphe: dict[Hashable, list[Hashable]], depart: Hashable) -> list[Hashable]:
    """Parcours en profondeur : explore une branche jusqu'au bout avant de revenir.

    Idée : une pile (liste utilisée comme pile LIFO) ou la récursion.
    Utile pour : composantes connexes, détection de cycles, résolution de labyrinthes.
    """
    visites: list[Hashable] = []
    vus: set[Hashable] = set()
    pile = [depart]
    while pile:
        noeud = pile.pop()  # dernier entré, premier sorti
        if noeud in vus:
            continue
        vus.add(noeud)
        visites.append(noeud)
        # Empiler en ordre inverse pour visiter dans l'ordre du graphe (lisibilité).
        for voisin in reversed(graphe.get(noeud, [])):
            if voisin not in vus:
                pile.append(voisin)
    return visites


def plus_court_chemin_bfs(graphe: dict[str, list[str]], depart: str, cible: str) -> list[str] | None:
    """Plus court chemin (en nombre d'arêtes) par BFS avec reconstruction du parent.

    On mémorise d'où vient chaque nœud ; arrivé à la cible, on remonte la chaîne.
    BFS garantit l'optimalité en nombre de pas parce qu'il explore par couches.
    """
    if depart == cible:
        return [depart]
    parents: dict[str, str] = {depart: ""}  # racine : pas de parent
    file: deque[str] = deque([depart])
    while file:
        noeud = file.popleft()
        for voisin in graphe.get(noeud, []):
            if voisin in parents:
                continue
            parents[voisin] = noeud
            if voisin == cible:
                # Reconstruire : cible <- parent <- parent <- … <- départ
                chemin = [cible]
                courant = cible
                while parents[courant]:
                    courant = parents[courant]
                    chemin.append(courant)
                return list(reversed(chemin))
            file.append(voisin)
    return None  # cible inaccessible


# ---------------------------------------------------------------------
# Programmation dynamique (DP) : fibonacci, puis le sac à dos simplifié
# ---------------------------------------------------------------------
def fibonacci_memo(n: int) -> int:
    """Fibonacci avec mémoïsation : O(n) temps/mémoire au lieu de O(2^n) naïf.

    La récursion naïve recalcule sans cesse les mêmes sous-problèmes (arbre exponentiel).
    La mémoïsation stocke chaque résultat dans un dictionnaire : chaque n calculé une fois.
    """
    if n < 0:
        raise ValueError("n doit être >= 0")
    memo: dict[int, int] = {0: 0, 1: 1}

    def fib(k: int) -> int:
        if k in memo:
            return memo[k]
        memo[k] = fib(k - 1) + fib(k - 2)
        return memo[k]

    return fib(n)


def sac_a_dos_valeur_max(poids: list[int], valeurs: list[int], capacite: int) -> int:
    """Sac à dos 0/1 : valeur maximale sans dépasser la capacité (DP classique).

    dp[i][c] = meilleure valeur avec les i premiers objets et capacité c.
    Pour chaque objet : soit on le prend (valeur + dp[i-1][c-poids]), soit on le laisse.
    Complexité O(n × capacité) — pseudo-polynomiale, à savoir expliquer en entretien.
    """
    n = len(poids)
    if len(valeurs) != n:
        raise ValueError("poids et valeurs doivent avoir la même longueur")
    # dp[c] = meilleure valeur pour la capacité c avec les objets déjà traités.
    dp = [0] * (capacite + 1)
    for i in range(n):
        # Parcours descendant pour ne pas réutiliser le même objet plusieurs fois.
        for c in range(capacite, poids[i] - 1, -1):
            dp[c] = max(dp[c], dp[c - poids[i]] + valeurs[i])
    return dp[capacite]


# ---------------------------------------------------------------------
# Tests exécutables (python3 algorithmes.py)
# ---------------------------------------------------------------------
def executer_tests() -> None:
    # Recherche dichotomique : présent, absent, vide, bornes.
    assert recherche_dichotomique([], 1) == -1
    assert recherche_dichotomique([1, 3, 5, 7, 9], 7) == 3
    assert recherche_dichotomique([1, 3, 5, 7, 9], 4) == -1
    assert recherche_dichotomique([1, 3, 5, 7, 9], 1) == 0
    assert recherche_dichotomique([1, 3, 5, 7, 9], 9) == 4

    # Tris : ordre de base, déjà trié, inversé, doublons, vide. Entrée non mutée.
    entree = [5, 2, 9, 1, 5, 6]
    assert tri_insertion(entree) == [1, 2, 5, 5, 6, 9]
    assert tri_fusion(entree) == [1, 2, 5, 5, 6, 9]
    assert entree == [5, 2, 9, 1, 5, 6]  # copie vérifiée
    assert tri_fusion([]) == [] and tri_insertion([]) == []

    # Graphes : BFS par couches, DFS en profondeur, chemin le plus court.
    graphe = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": ["F"],
        "E": ["F"],
        "F": [],
    }
    ordre_bfs = bfs(graphe, "A")
    assert ordre_bfs[0] == "A" and set(ordre_bfs) == {"A", "B", "C", "D", "E", "F"}
    assert ordre_bfs.index("F") > ordre_bfs.index("B")  # F est plus loin que B
    assert set(dfs(graphe, "A")) == {"A", "B", "C", "D", "E", "F"}
    assert plus_court_chemin_bfs(graphe, "A", "F") == ["A", "B", "D", "F"]
    assert plus_court_chemin_bfs(graphe, "F", "A") is None

    # DP : fibonacci et sac à dos.
    assert [fibonacci_memo(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    # Objets : (3kg,60), (4kg,100), (5kg,120) ; capacité 5kg -> meilleur = objet 3 seul (120) ou 1+? -> 120
    assert sac_a_dos_valeur_max([3, 4, 5], [60, 100, 120], 5) == 120
    # Capacité 7 : objets 1+2 = 160 (7kg) contre 120 seul -> 160
    assert sac_a_dos_valeur_max([3, 4, 5], [60, 100, 120], 7) == 160

    print("algorithmes.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
    graphe_demo = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": ["F"], "E": ["F"], "F": []}
    print("BFS :", bfs(graphe_demo, "A"))
    print("DFS :", dfs(graphe_demo, "A"))
    print("Plus court A→F :", plus_court_chemin_bfs(graphe_demo, "A", "F"))
