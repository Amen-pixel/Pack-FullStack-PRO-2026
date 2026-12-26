# Figma pas à pas — maquetter une landing page et un écran mobile AVANT de coder

## Pourquoi maquetter d'abord ?
Coder sans maquette = on bricole la mise en page dans le navigateur pendant des heures, avec un résultat incohérent.
5 minutes de wireframe épargnent 1 heure de CSS hasardeux. En entretien : « je maquetter d'abord, je code ensuite ».

## Étape 1 — Le wireframe (zones grises, 15 min)
Dans Figma (figma.com, gratuit) ou sur papier :
1. Crée un frame **Desktop 1440** et un frame **Mobile 390**.
2. Pose des rectangles/texte « lorem » : header (logo + nav), hero (titre + CTA), 3 cartes, témoignage, footer.
3. Un seul élément dominant par écran. Si tout crie, rien ne se voit.

## Étape 2 — La grille & les espacements (8 pt)
- Grille 8 pt : espacements multiples de 8 (8, 16, 24, 32…). Active une grille de mise en page dans Figma (Layout grid).
- Marges de page : 16 px mobile, 24–32 px desktop. Le contenu ne colle jamais aux bords.

## Étape 3 — Couleurs (règle 60/30/10)
- 60 % neutre de fond (blanc/gris très clair), 30 % couleur secondaire, 10 % accent (bouton principal).
- Crée des **styles de couleur** dans Figma (brand, surface, text, border) : mêmes noms que tes variables CSS ensuite.
- Vérifie chaque couple texte/fond avec un contraste ≥ 4.5:1 (outil WebAIM).

## Étape 4 — Typographie
- 2 polices max. Échelle simple : 12 / 14 / 16 / 20 / 24 / 32.
- Titres gras, corps régulier, jamais plus de 3 graisses/titres.
- Interligne 1.5 pour le texte long.

## Étape 5 — Composants réutilisables (le cœur de Figma)
1. Bouton : crée un **composant** avec variantes (primary / secondary / désactivé / chargement).
2. Carte produit, badge de statut, champ de formulaire étiqueté.
3. Place les instances partout : modifier le composant met tout à jour. C'est le **design system** — exactement le rôle des tokens dans tes projets (Talent Engine : accent, forêt, surface…).

## Étape 6 — Prototype cliquable (5 min)
Relie les boutons/links aux écrans (mode Prototype). Fais tester le parcours par une personne :
peut-elle trouver le bouton d'achat en 3 secondes ? Sinon, la maquette ressort plus claire.

## Étape 7 — Passage au code
Exporte les mesures (espacements, tailles), branche les noms de styles sur tes variables CSS (`--brand`, `--surface`…).
La maquette devient la spécification : le code la suit, tu ne « changes d'avis dans le CSS » qu'en mettant à jour la maquette d'abord.

## À produire pour valider le module
- [ ] Wireframe desktop + mobile d'une landing (structure).
- [ ] Maquette complète avec couleurs/typo/composants.
- [ ] Prototype cliquable testé par une personne.
- [ ] Mini-charte écrite (3 couleurs, 2 polices, 4 composants) — c'est ta fiche `Design-UX-UI-Guide.md` à compléter avec TES choix.
