# Code Library — Leçon 01 : algorithmes et structures, expliqués bloc par bloc

Fichier compagnon : `01-Algorithmique-Structures/algorithmes.py` (exécutable, tests inclus).

## Comment lire cette leçon
Lis une section, ouvre le fichier correspondant, exécute la démo, modifie une valeur, prédis le résultat, puis vérifie. Ne passe pas à la section suivante avant de pouvoir expliquer la précédente à voix haute.

## Recherche dichotomique (`recherche_dichotomique`)
- **Rôle métier** : retrouver un identifiant dans une grande liste triée sans tout parcourir.
- **Invariant** : si la cible existe, elle est dans `[bas, haut]`. Chaque iteration conserve l’invariant en coupant l’intervalle en deux.
- **Piège** : bornes mal mises à jour (`bas = milieu` sans +1) → boucle infinie. Le test « liste vide » et « absent » doit toujours passer.
- **En entretien** : « O(log n), à condition que la liste soit triée ; sinon je trie d’abord ou j’utilise un index. »

## Tris (`tri_insertion`, `tri_fusion`)
- **Insertion** : pédagogique, O(n²). À citer pour les petites listes quasi triées.
- **Fusion** : garantie O(n log n), mémoire O(n), stable si on utilise `<=` dans la fusion.
- **Règle professionnelle** : ne mute jamais l’entrée de l’appelant sans l’avoir documenté ; copie d’abord (`list(valeurs)`).

## Graphes (`bfs`, `dfs`, `plus_court_chemin_bfs`)
- **BFS = file** : couches de distance, plus court chemin en nombre d’arêtes.
- **DFS = pile** : profondeur d’abord, composantes et cycles.
- **Marquage « vu »** : avant d’ajouter à la file/pile pour éviter les doublons.
- **Reconstruction du chemin** : dictionnaire `parents` puis remontée inversée.

## Programmation dynamique (`fibonacci_memo`, `sac_a_dos_valeur_max`)
- **Mémoïsation** : stocker chaque sous-résultat une seule fois (dictionnaire).
- **DP tableau** : `dp[c]` amélioré objet par objet, capacité **descendante** pour du 0/1.
- **Complexité à réciter** : fib O(n) avec mémo ; sac à dos O(n × capacité), pseudo-polynomial.

## Tests fournis
La fonction `executer_tests()` couvre : vide, bornes, doublons, entrée non mutée, graphe inaccessible (`None`), DP complète. Lance `python3 algorithmes.py` : si un seul assert échoue, ton changement a cassé un invariant — c’est exactement le rôle d’une suite de tests.
