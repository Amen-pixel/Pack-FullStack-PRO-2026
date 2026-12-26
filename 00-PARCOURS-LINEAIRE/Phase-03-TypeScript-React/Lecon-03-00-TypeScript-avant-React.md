# Phase 3 — Leçon 03.0 : TypeScript AVANT React (les types qui évitent les bugs)

## 🎯 Objectif
Comprendre pourquoi React moderne s’écrit en TypeScript, et typer tes premières données sans recopier.

## 🧱 Prérequis
HTML/CSS/JS (Phase 2) validée. Tu sais écrire des fonctions, des tableaux et des objets en JavaScript.

## 📚 Vocabulaire
- **Type** : nature attendue d’une donnée (`string`, `number`, `boolean`, objet…).
- **Interface / type alias** : nom réutilisable décrivant la forme d’un objet.
- **Inférence** : TypeScript devine le type quand il est évident (`const x = 5` → `number`).
- **Strict (`strictNullChecks`)** : `undefined`/`null` doivent être traités explicitement.
- **Compilation** : traduction TypeScript → JavaScript. Le navigateur n’exécute que du JS.

## 👨‍🏫 Explication du professeur

JavaScript accepte presque tout : `'5' + 1`, un objet sans le champ attendu, une fonction appelée avec le mauvais nombre d’arguments. Le programme « tourne »… jusqu’au bug différé.

TypeScript ajoute un filet **au moment d’écrire le code** : si tu promets un `Produit` avec `prixCentimes: number` et que tu passes une chaîne, la compilation échoue immédiatement, avec le fichier et la ligne.

Ce n’est pas de la bureaucratie : c’est la même idée que Pydantic côté serveur (leçon FastAPI), mais côté client.

## 💻 Les 4 réflexes à apprendre

### 1) Typer une fonction
```ts
function formatPrix(prixCentimes: number): string {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'XOF' })
    .format(prixCentimes / 100);
}
// formatPrix("45000") → erreur de compilation immédiate. C’est le but.
```

### 2) Nommer la forme d’un objet (interface)
```ts
interface Produit {
  id: string;
  nom: string;
  prixCentimes: number;
  stock: number;
  categorie: string;
}
```
Une fois nommé, partout où tu écris `Produit`, l’éditeur connaît les champs. Un champ manquant (`categorie` oubliée) = erreur soulignée avant l’exécution.

### 3) Traiter l’incertain (`undefined`, réponses API)
```ts
const produit = produits.find(p => p.id === '999'); // type : Produit | undefined
console.log(produit?.nom ?? 'Produit introuvable');
// ?. = accès optionnel, ?? = valeur par défaut si null/undefined.
```
C’est la version typée du garde-fou de la leçon Débogage (Phase 0.3). TypeScript t’oblige à décider ce qui se passe quand la donnée n’existe pas.

### 4) Typer les props React
```tsx
interface CarteProps { produit: Produit; onAjouter: (id: string) => void; }
function CarteProduit({ produit, onAjouter }: CarteProps) { /* … */ }
```
Le parent ne peut pas oublier `onAjouter`, l’enfant ne peut pas inventer un champ. C’est le contrat entre composants.

## 🔍 Lecture guidée (dans `projet-catalogue/src/App.tsx`)
Retrouve et explique à voix haute :
1. `interface Produit` : les 5 champs et pourquoi `prixCentimes` est un `number` entier.
2. `useState<Produit[]>([])` : le `<Produit[]>` dit « tableau de produits ».
3. `useState<StatutChargement>('chargement')` : union de littéraux, pas une chaîne libre.
4. `produits.find(...)` puis `?.`/`??` : le cas absent est-il géré ?

## ✏️ À toi (20 min, sans IA)
Écris en TypeScript :
```ts
interface Utilisateur { id: string; email: string; role: 'client' | 'admin'; }
function nomAffiche(u: Utilisateur): string { /* retourne l’email, ou "Visiteur" si null */ }
```
Puis casse volontairement les types (passe un `number` comme `id`) et lis le message du compilateur avant de corriger.

## 🏋️ Exercice sans IA (30 min)
Dans le projet catalogue : ajoute `stock` à l’interface si absent, gère « rupture » dans la carte (badge + bouton désactivé), et écris un test qui vérifie l’affichage rupture. Critère : `pnpm typecheck` ou `tsc --noEmit` vert, test vert.

## ✅ Questions de contrôle
1. Pourquoi TypeScript plutôt que JavaScript seul pour React ?
2. Que signifie `Produit | undefined` ?
3. À quoi servent `?.` et `??` ?
4. Pourquoi le compilateur attrape-t-il des bugs que le navigateur ne verrait qu’à l’exécution ?
5. Quelle est la différence entre un type d’entrée (props/formulaire) et un type de sortie (réponse API) ?

Réponses : 1) erreurs détectées à l’écriture, refactoring sûr ; 2) soit un produit, soit absent ; 3) accès défensif et défaut explicite ; 4) il connaît les formes attendues avant l’exécution ; 5) l’entrée est ce que l’utilisateur envoie (à valider), la sortie est ce que le serveur garantit (à typer pour consommer).

## 🚪 Porte de validation — 03.0 (avant React 01)
Tu types une fonction, une interface, un état `useState`, des props, et tu gères `undefined` proprement. Sans cela, les leçons React suivantes resteront de la copie. Reviens-y avant d’avancer.
