# Leçon 08 — Organisation du code, localStorage et mini-projet complet

## Objectif
Passer de fichiers uniques à un code organisé (modules), persister des données côté client, et livrer un mini-projet complet et défendable.

## 1. Modules ES (`<script type="module">`)
Un module = un fichier avec ses propres imports/exports. Pas de variables globales qui fuient partout.

```js
// calculs.js — fonctions PURES, testables sans navigateur
export const totalCentimes = (articles) =>
  articles.reduce((s, a) => s + a.prixCentimes * a.quantite, 0);

// app.js — importe ce dont il a besoin
import { totalCentimes } from './calculs.js';
```
Avantages : dépendances explicites, ordre de chargement clair, base pour tes futurs tests Vitest (même logique en React).

## 2. localStorage : persister côté client
```js
const CLE = 'mon-app-v1';
// Écrire :
localStorage.setItem(CLE, JSON.stringify(donnees));
// Lire (protégé : données corrompues ou anciennes versions possibles) :
function charger() {
  try {
    const brut = localStorage.getItem(CLE);
    const valeur = brut ? JSON.parse(brut) : [];
    return [].valueOf.call(valeur) ? valeur : []; // on valide la forme attendue
  } catch { return []; }
}
```
Limites à connaître en entretien : ~5 Mo, synchrone, **par navigateur/appareil** (pas un partage entre utilisateurs), effaçable par l'utilisateur. C'est parfait pour BudgetWise (données locales), insuffisant pour du multi-utilisateur → backend nécessaire.

## 3. Versionner les données locales
Si tu changes la forme (`v1` → `v2`), les anciennes données cassent l'app. Solution : clé versionnée (`mon-app-v2`) ou fonction de migration qui transforme l'ancien format. C'est le même problème que les migrations SQL — retiens le parallèle.

## 4. Mini-projet : « Gestionnaire de stock » (à livrer)
Fonctionnalités :
- Liste de produits (nom, prix, stock) chargée depuis un tableau en dur OU un JSON local.
- Ajout / suppression / ajustement de stock (+/−), total valorisé du stock affiché.
- Persistance `localStorage` (le stock survit au rechargement).
- Recherche par nom (avec annulation si tu utilises fetch).
- Code organisé en 3 modules : `calculs.js` (fonctions pures), `stockage.js` (localStorage), `app.js` (DOM).
- Tests manuels écrits : cas vide, suppression du dernier, prix à 0.

## 5. Démo de référence
`demos/08-gestionnaire-stock.html` : un seul fichier qui montre l'organisation cible
(calculs purs séparés, stockage séparé, affichage séparé). Lis-la, puis refactorise-la en modules dans ton exercice.

## Critères d'auto-validation (avant de passer à React)
- [ ] Je lance le mini-projet, je recharge la page : les données sont toujours là.
- [ ] Je sais expliquer la séparation calculs / stockage / affichage.
- [ ] Je peux ajouter une fonctionnalité (ex. alerte stock < 3) sans toucher aux calculs.
- [ ] Je sais dire les limites de `localStorage` et quand il faut un backend.

## Pièges
- Stocker des secrets/tokens sensibles en `localStorage` : accessibles à tout JS de la page (XSS). Préfère les cookies HttpOnly côté serveur pour les sessions.
- Ne pas gérer l'ancien format après une évolution → crash silencieux ou données perdues.
- Tout mettre dans un seul fichier géant « au début » puis ne jamais refactoriser : les modules dès que ça grandit.
