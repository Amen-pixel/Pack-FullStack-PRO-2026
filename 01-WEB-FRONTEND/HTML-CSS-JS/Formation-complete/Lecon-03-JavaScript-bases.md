# Leçon 03 — JavaScript : les bases qui servent partout

## Objectif
Écrire du JavaScript lisible et sûr : variables bien choisies, conditions, boucles, fonctions pures testables.

## 1. Variables : const par défaut
```js
const PRIX_TVA = 0.18;      // ne change jamais → const
let stock = 10;             // change → let
// var : à éviter (portée de fonction piégeuse, hoisting) — tu ne l'utiliseras pas.
```
Règle : `const` sauf nécessité de `let`. Les objets/tableaux déclarés `const` sont modifiables en contenu (leurs propriétés), pas réassignables — c'est voulu.

## 2. Conditions et boucles (le trio de base)
```js
function statutStock(stock) {
  if (stock <= 0) return 'rupture';       // early return : on sort tôt, code plat
  if (stock < 5) return 'stock faible';
  return 'en stock';
}
for (const produit of produits) {          // for...of sur les valeurs (pas d'index à gérer)
  console.log(produit.nom);
}
```

## 3. Fonctions pures = testables (le concept le plus important)
Une fonction **pure** : mêmes entrées → même sortie, aucun effet de bord (pas de DOM, pas de réseau).
```js
// Centimes entiers : fini les erreurs flottantes (0.1 + 0.2 ≠ 0.3 en flottant !)
const totalCentimes = (prixCentimes, quantite) => prixCentimes * quantite;
const formatPrix = (centimes) =>
  new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'XOF' }).format(centimes / 100);
```
En entretien : « sépare le calcul de l'affichage » = c'est exactement ça. Tes tests Vitest testeront ces fonctions.

## 4. Ouvrir la démo
`demos/03-javascript-bases.html` : ouvre la console (`F12` → Console), exécute les exemples, modifie les valeurs, observe.
Astuce pro : `console.table(tableau)` pour voir des données en tableau ; `console.assert(condition, 'message')` pour tester vite fait.

## À toi (15 min)
1. Écris `remise(prixCentimes, pourcentage)` : retourne le prix après remise, en centimes entiers arrondis.
2. Teste-la avec 3 cas dont `pourcentage = 0` et `100`.
3. Ajoute une garde : si `pourcentage < 0` ou `> 100`, retourne le prix inchangé (ou lève une erreur — ton choix, à justifier).

## Exercice (30 min, sans IA)
Écris `analyserPanier(articles)` où `articles = [{nom, prixCentimes, quantite}]` :
retourne `{ totalCentimes, nombreArticles, plusCher }`. Gère le panier vide.
Correction : compare avec la logique de la démo 05 (tableaux) — même esprit, ton code doit être le tien.

## Pièges
- `==` au lieu de `===` : conversions surprises (`'5' == 5` est vrai). Toujours `===`/`!==`.
- Mélanger `Number()` et les chaînes prix « 45 000 » → `NaN`. Parse proprement (`replace(',', '.')` pour les décimales à virgule).
- Oublier `return` → la fonction retourne `undefined` silencieusement.
