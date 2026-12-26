# Code Library — Leçon 06 : C++ STL, Rust ownership, API REST complète (expliquée ligne par ligne)

Fichiers : `13-Cpp-Avance/stl_templates.cpp`, `14-Rust-Avance/ownership.rs`, `15-API-REST-Complete-Python/api_complete.py`.

## 1. C++ et la STL : utiliser le standard au lieu de réinventer

**Lecture du fichier, morceau par morceau.**

`std::vector<Produit>` : tableau dynamique contigu. C’est le conteneur par défaut (accès O(1) par indice, mémoire cache-friendly).

`std::sort` avec lambda de comparaison :
```cpp
std::sort(copies.begin(), copies.end(),
          [](const Produit& a, const Produit& b) { return a.prix_centimes > b.prix_centimes; });
```
- On trie une **copie** quand l’ordre d’origine doit être conservé : `sort` mute son conteneur, c’est documenté et assumé.
- La lambda capture rien (`[]`) : elle ne dépend que de ses arguments, donc testable et prédictible.

`std::find_if` + garde `it != end()` : l’itérateur de fin signifie « absent ». Ne jamais déréférencer sans ce test — c’est l’équivalent C++ du garde-fou `produit?.nom` en JS.

`std::accumulate` : la réduction standard. La valeur initiale `0L` (long) évite le débordement d’un `int` sur de gros montants en centimes.

`std::map<std::string, int>` : arbre équilibré, clés triées. À choisir quand l’ordre des clés compte ou qu’on cherche par clé ; `unordered_map` irait plus vite en recherche pure, au prix d’un ordre non déterministe.

**Piège d’entretien.** « Pourquoi pas uniquement des boucles `for` manuelles ? » → lisibilité, moins d’occasions d’erreur d’indice, et les algorithmes standards sont testés par toute la communauté. La boucle manuelle reste utile quand elle exprime une règle métier (validation, effet de bord) — pas pour trier.

## 2. Rust : ownership, emprunts, `Result`

**Les trois règles, avec l’exemple `ownership.rs`.**
1. Chaque valeur a **exactement un propriétaire**. Déplacer (`let b = a`) invalide `a`.
2. **Emprunts** : soit plusieurs lectures partagées (`&T`), soit une seule écriture (`&mut T`), jamais les deux en même temps.
3. La durée de vie est vérifiée à la compilation : pas de référence pendante possible.

**Pourquoi c’est utile en entretien.** Rust remplace le garbage collector (Java/Python) et la discipline manuelle (`malloc/free` en C) par des garanties du compilateur : pas de fuite, pas de double libération, pas d’accès après libération — vérifiés avant l’exécution.

**`Result<T, E>` et `?`.** L’erreur fait partie du type. `?` propage l’erreur proprement au lieu de `panic`. Dans `main`, on retourne `Result` : un échec s’affiche sans stack trace illisible.

**Clone assumé.** `clone()` copie explicitement : coûteux et visible dans le code, donc décision consciente plutôt qu’héritage de références partagées.

## 3. API REST complète en Python standard (`api_complete.py`)

**Pourquoi ce fichier existe.** FastAPI/Laravel/Express font exactement ces quatre choses ; les voir une fois à nu permet de comprendre ce que le framework automatise ensuite.

**Routage manuel explicite.**
- `GET /health` → preuve de vie, `200`.
- `GET /produits` et `GET /produits/{id}` → lecture ; id absent → `404` propre, jamais une exception 500.
- `POST /produits` → corps lu (`Content-Length`), JSON parsé, validé, inséré ; succès → `201` avec la ressource créée.

**Validation à la frontière (`valider_produit`).**
- Refuse les types surprises : `True` est un `int` en Python (`isinstance(True, int)` vaut vrai) — le garde explicite n’est pas du zèle, c’est un piège réel.
- Prix en centimes entiers, jamais flottant pour l’argent.
- SQL paramétré (`?`) partout : la démo ne concatène jamais une saisie dans une requête.

**HTTP honnête.**
- `400` : JSON illisible.
- `422` : données lues mais invalides métier (avec la liste des erreurs).
- `404` : ressource ou route absente.
- `201` : création réussie (pas `200` paresseux).

**Tests intégrés.** Le fichier démarre son propre serveur éphémère (port système) et s’interroge en HTTP réel : health, création, payload invalide → 422, id absent → 404. C’est le même patron que le `TestClient` FastAPI, en version minimale.

## 4. Ce que les frameworks ajoutent ensuite (à réciter)
- **Validation/décorateurs** : Pydantic (FastAPI), `validate()` (Laravel), Zod (Node) — même idée, moins de boilerplate.
- **Routage typé et documentation** : OpenAPI généré depuis les schémas.
- **Auth** : middleware JWT/session, hachage des mots de passe par le framework.
- **Erreurs structurées** : format commun (RFC 9457 ici), journalisation sans secrets.

## Exercices (sans IA)
1. C++ : trie par stock décroissant puis prix croissant (comparateur composite), vérifie avec `assert`.
2. Rust : ajoute `CompteCourant` avec frais via un trait, applique les frais, teste.
3. API : ajoute `DELETE /produits/{id}` (succès → ressource renvoyée ou 204 selon ton contrat, absent → 404) + son test dans `executer_tests()`.
