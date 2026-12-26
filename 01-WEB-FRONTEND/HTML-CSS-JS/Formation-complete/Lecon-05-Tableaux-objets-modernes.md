# Leçon 05 — Tableaux, objets et méthodes modernes

## Objectif
Traiter des listes de données comme un professionnel : `map`, `filter`, `find`, `reduce` — sans boucles manuelles hasardeuses.

## 1. Les objets (des données structurées)
```js
const produit = { id: '1', nom: 'Clavier', prixCentimes: 4_500_000, stock: 3 };
// Accès propre + valeur par défaut :
const stock = produit.stock ?? 0;   // ?? : si stock est null/undefined → 0 (pas si 0 !)
const { nom, prixCentimes } = produit; // déstructuration : nommer ce qu'on utilise
```

## 2. Les méthodes qui changent tout
| Méthode | Question à laquelle elle répond | Exemple |
|---|---|---|
| `map(fn)` | « Transforme chaque élément » | noms = produits.map(p => p.nom) |
| `filter(fn)` | « Garde ceux qui… » | enStock = produits.filter(p => p.stock > 0) |
| `find(fn)` | « Le premier qui… » | parId = produits.find(p => p.id === '2') |
| `some/every(fn)` | « Au moins un… ? Tous… ? » | rupture = produits.some(p => p.stock === 0) |
| `reduce(fn, init)` | « Résume en une valeur » | total = produits.reduce((s, p) => s + p.prixCentimes * p.stock, 0) |

Règle mentale : `map` transforme, `filter` sélectionne, `find` cherche un, `reduce` résume.
Chaînées, elles expriment un pipeline de données lisible : `produits.filter(...).map(...)`.

## 3. Immutabilité douce (le réflexe React)
Ne mute pas les tableaux d'état : crée-en de nouveaux (`[...arr, nouvel]`, `arr.filter(...)`).
Pourquoi ? React compare les références pour décider de re-rendre. Même tableau muté = pas de re-render = bug invisible.

## 4. Ouvrir la démo
`demos/05-tableaux-modernes.html` : catalogue en mémoire, recherche + filtre + tri + total,
le tout avec le chaînage `filter → map → reduce`. Ouvre la console pour voir les résultats intermédiaires.

## À toi (15 min)
1. Ajoute le tri par prix décroissant au pipeline (`.sort()` — attention : il mute ! copie d'abord avec `[...x]`).
2. Calcule le panier moyen (`total / nombre de produits`).
3. Trouve le produit le plus cher avec `reduce` (sans `Math.max` sur un tableau vide : gère le vide).

## Exercice (30 min, sans IA)
À partir d'un tableau de commandes `[{id, client, totalCentimes, statut}]` :
- CA total des commandes `livree` uniquement ;
- nombre de commandes par statut ;
- top client (plus gros total).
Correction : pipeline `filter` + `reduce` pour le CA ; boucle `for…of` avec objet accumulateur pour les comptages (même patron que Talent Engine).

## Pièges
- `sort()` mute le tableau d'origine → copie avant (`[...arr].sort(...)`).
- `find` retourne `undefined` si absent → teste avant d'accéder (`?.`).
- Comparaisons flottantes sur les prix → centimes entiers, toujours.
