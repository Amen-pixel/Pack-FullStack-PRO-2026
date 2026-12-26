# HTML5 / CSS3 / JavaScript de A à Z — cours commenté

## 1. HTML sémantique
- `<header> <nav> <main> <section> <footer>` décrivent le rôle, pas seulement la forme.
- Tout champ a un `<label for="id">` : accessibilité + clic sur l'étiquette = focus sur le champ.
- Images : `alt` descriptif (ou `alt=""` si purement décoratif).

## 2. CSS responsive mobile-first
- On écrit d'abord pour 360 px, puis `@media (min-width: 768px) { … }` pour agrandir.
- **Flexbox** = 1 dimension (ligne OU colonne) ; **Grid** = 2 dimensions (lignes + colonnes).
- Variables : `:root { --brand: #2563eb; }` puis `color: var(--brand)` — un seul endroit à changer.
- Cibles tactiles ≥ 44 px, `:focus-visible` toujours visible, contrastes ≥ 4.5:1.

## 3. JavaScript ES6+
- `const` par défaut, `let` si la valeur change, jamais `var`.
- Fonctions fléchées, `map/filter/find/reduce`, déstructuration, template strings (`` ` ``).
- Modèle événementiel : `addEventListener`, **délégation** (un écouteur sur le parent).
- `textContent` plutôt que `innerHTML` dès qu'une donnée utilisateur est affichée (anti-XSS).
- `localStorage` : `JSON.parse/stringify`, toujours protégé par `try/catch`.
- Asynchrone : `async/await` + `try/catch/finally` autour de chaque `fetch`.
- **Sécurité** : jamais `eval()` sur du texte utilisateur (voir la calculatrice).

## Exercices corrigés (dans ce dossier)
| Fichier | Notion clé expliquée |
|---|---|
| `01-calculatrice.html` | Parsing sûr (pas d'`eval`), délégation d'événements, division par zéro |
| `02-todo-list.html` | DOM, `localStorage`, reconstruction d'UI, anti-XSS |
| `03-api-meteo.html` | `fetch` + `async/await`, états chargement/erreur, API réelle sans clé |

## À faire sans IA (auto-test)
- [ ] Relis les 3 fichiers à voix haute, ligne par ligne.
- [ ] Modifie la calculatrice : ajoute le bouton `±` (négation).
- [ ] Ajoute « tout effacer » à la to-do + persistance déjà en place.
- [ ] Change la ville par défaut de la météo et explique le flux géocodage → météo.
