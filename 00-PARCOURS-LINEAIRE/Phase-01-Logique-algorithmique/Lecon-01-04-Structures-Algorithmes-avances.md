# Phase 1 (approfondissement) — Leçon 01.4 : structures de données et algorithmes classiques

> Cette leçon est longue exprès : elle explique **chaque bloc** du fichier `07-CODE-LIBRARY/01-Algorithmique-Structures/algorithmes.py`.
> Ouvre les deux fichiers l’un à côté de l’autre, lis ligne par ligne, exécute `python3 algorithmes.py` après chaque section.

## 🎯 Objectif
Savoir choisir et expliquer : recherche dichotomique, tris insertion/fusion, BFS/DFS et plus court chemin, programmation dynamique (Fibonacci mémoïsé, sac à dos 0/1).
À la fin, tu diras pour chacun : **idée, complexité en temps, mémoire, cas qui casse, alternative**.

## Prérequis
Phases 0 et 1.1→1.3 validées. Tu sais écrire fonctions, boucles, listes et dictionnaires en Python.

## 1. Recherche dichotomique — diviser pour régner sur une liste triée

**Idée en français.** La liste est triée. Je regarde le milieu. Si la valeur du milieu est la cible : fini. Si elle est plus petite, la cible ne peut être qu’à droite ; sinon, qu’à gauche. Je recommence sur la moitié restante.

**Complexité.** Chaque étape divise l’intervalle par deux : O(log n) comparaisons, O(1) mémoire. Prérequis absolu : liste triée. Sans tri, l’algorithme est faux.

**Lecture du code, bloc par bloc.**
- `bas, haut = 0, len(valeurs) - 1` : bornes incluses de la zone possible. En entretien, dessine-les.
- `milieu = (bas + haut) // 2` : la division entière évite les indices flottants.
- `if valeur == cible: return milieu` : succès, on sort immédiatement.
- `bas = milieu + 1` / `haut = milieu - 1` : **le +1/-1 est le piège n°1**. Sans lui, boucle infinie quand l’intervalle ne rétrécit plus.
- `return -1` hors boucle : l’intervalle est vide (`bas > haut`), la cible est absente. En API, ce `-1` devient un `404` propre.

**Cas à tester toi-même :** liste vide, un élément trouvé/absent, cible aux_extremités, liste avec doublons (l’indice retourné peut être n’importe quel doublon — dis-le).

**Comparaison honnête.** `in` / `list.index` de Python est linéaire en pire cas mais ultra-optimisé en C. La dichotomie manuelle sert à **comprendre** et à travailler sur de grosses données triées/configurées ; en production, tu utiliseras souvent un index de base de données, qui fait la même chose à grande échelle.

## 2. Tri par insertion — simple, lent, mais instructif

**Idée.** Comme trier des cartes à la main : prends la carte suivante, insère-la à sa place dans la partie déjà triée.

**Complexité.** O(n²) au pire (liste inversée), proche de O(n) si déjà quasi triée, O(1) mémoire supplémentaire. C’est le tri à citer pour les petites listes — et à éviter pour les grandes.

**Pièges dans le code.**
- `resultat = list(valeurs)` : **copie d’abord**. Muter l’entrée de l’appelant est un bug classique d’entretien.
- La boucle interne décale vers la droite seulement les éléments **strictement plus grands** : les égaux gardent leur ordre (stabilité).

## 3. Tri fusion — la garantie O(n log n)

**Idée.** Coupe en deux, trie récursivement chaque moitié, puis fusionne en comparant toujours les deux têtes.

**Complexité.** O(n log n) dans tous les cas, O(n) de mémoire. C’est l’algorithme « assurance » : jamais catastrophique, contrairement au tri rapide malchanceux.

**Point d’entretien.** Le `<=` dans la fusion conserve l’ordre d’origine des égaux : le tri est **stable**. Les bibliothèques standard (Python `sorted`) sont stables — sache expliquer pourquoi c’est utile (trier par prix puis par nom sans perdre le premier tri).

## 4. BFS et DFS — deux façons de visiter un graphe

Imagine un graphe de villes reliées par des routes.

**BFS (largeur, file FIFO).**
- Tu explores d’abord tous les voisins directs, puis leurs voisins, etc. : par **couches de distance**.
- Tu obtiens donc les distances minimales en nombre de pas : c’est pour ça qu’on l’utilise pour le **plus court chemin non pondéré**.
- Piège n°1 : marquer « vu » **avant** d’enfiler, sinon un nœud entre plusieurs fois et explose en boucles.
- Complexité : O(V + E).

**DFS (profondeur, pile LIFO ou récursion).**
- Tu fonces au bout d’une branche, tu reviens, tu prends l’autre branche.
- Utile pour : composantes connexes, détection de cycles, résolution de labyrinthes.

**Plus court chemin BFS avec reconstruction.**
Le code mémorise pour chaque nœud son **parent**. Arrivé à la cible, on remonte parent par parent, puis on inverse. En entretien, dessine la file à chaque étape : c’est là qu’on voit si tu as compris ou récité.

## 5. Programmation dynamique — ne calcule jamais deux fois la même chose

**Fibonacci mémoïsé.** Naïf : fib(5) recalcule fib(3) des dizaines de fois (arbre exponentiel). Avec un dictionnaire `memo`, chaque `fib(k)` est calculé une fois : O(n). C’est l’idée que tu réutiliseras partout (cache API, requêtes répétées, DP).

**Sac à dos 0/1.** `dp[c]` = meilleure valeur avec capacité `c` et les objets déjà traités. Pour chaque objet, parcours des capacités **en descendant** : sinon, le même objet serait réutilisé plusieurs fois (variante « illimitée » involontaire — piège n°1, dessine la boucle).
Complexité O(n × capacité) : polynomiale en la capacité numérique, pas en la taille de l’entrée — on dit **pseudo-polynomiale**, nuance que les recruteurs adorent tester.

## Exercice (sans IA, 60 min)
1. Réécris la recherche dichotomique de mémoire, puis teste les 5 cas de la démo.
2. Ajoute à `tri_fusion` un comptage des comparaisons ; compare insertion vs fusion sur 10 000 éléments inversés (mesure, ne devine pas).
3. Sur un graphe de 6 nœuds, prédis l’ordre BFS/DFS **avant** de lancer le code, puis vérifie.

## Questions de recruteur (réponses attendues, à voix haute)
- « Complexité du tri fusion ? » → O(n log n) temps, O(n) mémoire, stable, garanti.
- « Quand préfères-tu le tri par insertion ? » → petites listes, données presque triées, streaming.
- « BFS ou DFS pour le plus court chemin ? » → BFS si arêtes non pondérées ; Dijkstra si pondérées positives.
- « Pourquoi la DP descend-elle dans le sac à dos ? » → pour ne jamais réutiliser l’objet courant dans la même itération.

## 🚪 Porte de validation
Tu réécris dichotomie + un parcours BFS de mémoire, tu donnes les complexités, tu prédis un ordre de visite. Sinon, reste sur cette leçon : c’est une des questions techniques les plus fréquentes en entretien junior.
