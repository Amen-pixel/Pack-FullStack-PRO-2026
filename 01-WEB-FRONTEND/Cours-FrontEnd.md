# Module 1 — Développement Web Front-End

## 1. HTML5 sémantique
- Balises de structure : `<header>`, `<nav>`, `<main>`, `<section>`, `<footer>` — pas que des `<div>`.
- Formulaires accessibles : toujours un `<label for="...">` lié à l'`id` du champ.
- En entretien, sache répondre : *pourquoi le HTML sémantique ?* (accessibilité, SEO, maintenance).

## 2. CSS moderne & responsive
- **Mobile-first** : on écrit d'abord pour 360 px, puis `@media (min-width: …)` pour agrandir.
- Flexbox (1 dimension) vs Grid (2 dimensions) : sais-tu choisir ?
- Variables CSS (`:root { --color: … }`), unités relatives (`rem`), états (`:hover`, `:focus-visible`).
- Ton projet ScanTrack l'exige : vérifie toujours à 360 px **et** en desktop.

## 3. JavaScript essentiel
- Variables (`const`/`let`, jamais `var` en code moderne), fonctions fléchées, tableaux (`map/filter/find`).
- **Asynchrone** : `async/await`, `fetch()`, gérer les erreurs (`try/catch`), états *loading / success / error*.
- DOM : `querySelector`, `addEventListener`, création d'éléments (pas de `innerHTML` avec données utilisateur = XSS).
- `localStorage` : persister côté client (c'est le cœur de BudgetWise).

## 4. React & TypeScript
- **Composant** = fonction qui retourne du JSX. **Props** = données entrantes. **State** = données internes.
- `useState` (état), `useEffect` (effets : fetch, abonnements — avec nettoyage !), listes avec `key` stable (jamais l'index si la liste change).
- TypeScript : typer les props et les retours d'API ; `undefined` géré explicitement.
- Tests : Vitest + Testing Library — tester le *comportement visible*, pas l'implémentation.

## 5. Qualité front-end (ce qu'un recruteur évalue)
- Accessibilité : focus visible, contrastes, textes alternatifs, navigation au clavier.
- Performance : images dimensionnées, pas de dépendances inutiles.
- Cohérence design : un système de couleurs/polices réutilisé (tes projets utilisent des tokens dédiés).

## TP du module (à faire sans IA)
- [ ] Recoder la landing d'un de tes projets (HTML/CSS pur, responsive).
- [ ] Refactorer BudgetWise : séparer calculs, stockage, affichage.
- [ ] Écrire 3 tests Vitest qui échouent si on casse le calcul du solde.
- [ ] Expliquer en 2 min : `useEffect`, `key`, `localStorage`, responsive.
