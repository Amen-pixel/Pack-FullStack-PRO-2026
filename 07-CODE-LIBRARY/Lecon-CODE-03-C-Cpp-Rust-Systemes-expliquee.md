# Code Library — Leçon 03 : C, C++, Rust et structures système

Fichiers : `04-C-Cpp-Rust-Systemes/banque.c`, `banque.cpp`, `structures.c`, `banque.rs`.

## Pourquoi encore du C/C++/Rust dans un pack web/mobile ?
Parce que les entretiens techniques, les systèmes embarqués, la vision (Vidéo-Verbalisation), les bases de données et les runtimes sont écrits dans ces langages. Comprendre pointeurs, mémoire et propriété rend tes programmes Python/JS plus sûrs, pas moins.

## C (`banque.c`, `structures.c`)
- **Struct + fonctions** : pas de classes ; encapsulation par convention (fonctions qui valident avant de muter).
- **Pointeurs et `malloc/free`** : chaque allocation a un propriétaire et une libération. `structures.c` libère liste et arbre explicitement — imbalance = fuite ou crash.
- **Erreurs** : codes de retour (`-1/0`) documentés, jamais d’échec silencieux.
- **Structures couvertes** : liste chaînée, pile LIFO (tableau borné), arbre binaire de recherche (insertion/recherche/libération récursive).
- Pièges d’entretien : déréférencer `NULL`, oublier de libérer les nœuds enfants, confondre `>` et `>=` dans un BST (doublons).

## C++ (`banque.cpp`)
- **RAII et pointeurs uniques** (`unique_ptr`) : la ressource est libérée automatiquement, pas de double suppression.
- **Destructeur virtuel** sur la base : indispensable pour détruire proprement via un pointeur de base.
- **Exceptions typées** (`std::invalid_argument`) et validation dans le constructeur.
- Limite pédagogique assumée dans le commentaire : emprunter un pointeur après `move` est dangereux — en vrai code, on garde des références stables ou on restructure. Savoir le dire vaut mieux que le cacher.

## Rust (`banque.rs`)
- **Ownership** : chaque valeur a un propriétaire unique ; le déplacer invalide l’ancien accès (vérifié à la compilation).
- **Borrow checker** : lecture partagée ou écriture exclusive, jamais les deux en même temps — c’est ce qui remplace le GC par des garanties statiques.
- **`Result<T, E>`** : l’erreur fait partie du type de retour ; `?` propage proprement sans `panic`.
- En entretien : « Rust donne la sécurité mémoire de Java/C++ moderne avec le contrôle du C, au prix de règles d’emprunt strictes. »

## Exercices
1. C : ajoute une fonction `supprimer_valeur` sur la liste chaînée (cas tête, milieu, absent) + tests `assert`.
2. C++ : remplace les pointeurs bruts conservés après `move` par une conception sans emprunt périmé (retourne les comptes ou utilise des ids).
3. Rust : ajoute `CompteCourant::frais_mensuels` via un trait, applique les frais, teste.

## Questions de contrôle
- Qui libère la mémoire dans chaque langage, et comment le sais-tu ?
- Pourquoi un destructeur virtuel est-il requis ?
- Que garantit le borrow checker que le compilateur C ne garantit pas ?
- Quelle est la différence entre pile (structure) et pile d’appels ?
