# React — Leçon 02 : tests, erreurs, qualité (ce qui distingue un pro)

## 1. Tester le comportement, pas l'implémentation
```tsx
// BON : on cherche ce que voit l'utilisateur
expect(await screen.findByText('Clavier mécanique')).toBeTruthy();
// MAUVAIS : on teste un détail interne (classe CSS, nom de variable) qui cassera au moindre refactor.
```
Outils de ton projet catalogue : Vitest + Testing Library. Trois familles de tests à écrire :
1. **Calculs purs** (fonctions utilitaires) — rapides, sans DOM.
2. **Composants** (rendu + interaction : clic, saisie) — avec `fireEvent`/`user-event`.
3. **États** (chargement → contenu, erreur affichée) — en simulant `fetch`.

## 2. Simuler le réseau proprement
```tsx
vi.stubGlobal('fetch', vi.fn(async () => ({
  ok: true,
  json: async () => produits,   // données de test déterministes
})));
```
Ne dépends jamais du réseau réel dans un test : lent, instable, impossible en CI hors-ligne.

## 3. Erreurs : les 4 états, toujours
chargement (skeleton/message) · erreur (message clair + réessayer) · vide (message qui guide) · contenu.
Un écran blanc sans explication = faute professionnelle (et question d'entretien classique).

## 4. Qualité continue (ce que fait ta CI Talent Engine, en miniature)
- `tsc --noEmit` (types) + linter (Biome/Ruff selon l'écosystème) + tests verts à chaque PR.
- Messages de commit clairs, périmètre d'une PR = une fonctionnalité.
- OpenAPI/types générés régénérés et commités si le contrat change.

## 5. Lire le projet catalogue comme un recruteur
Ouvre `projet-catalogue/src/App.test.tsx` : chaque test raconte un comportement utilisateur.
Question à te poser en le relisant : « Si je casse ce comportement, quel test échoue, et est-ce le bon ? »

## Exercice (45 min, sans IA)
Ajoute au catalogue : (a) un test « erreur réseau → message + bouton réessayer fonctionnel »,
(b) un test « recherche vide → tous les produits », (c) un test du calcul du total panier avec quantités > 1.
Les trois doivent passer ; casse volontairement le code pour vérifier qu'ils échouent (un test qui ne peut pas échouer ne teste rien).
