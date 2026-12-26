# Design UX/UI & prototypage — règles à connaître (Figma / Adobe XD)

## Hiérarchie visuelle (l'œil doit savoir où aller en 2 secondes)
1. **Un seul élément dominant** par écran (le titre OU le bouton principal, pas les deux).
2. Titres **gras et grands**, texte secondaire **petit et gris**, espacements généreux.
3. **Alignement** : tout s'aligne sur une grille (8 pt). Le désordre se voit immédiatement.
4. **Contraste** : texte ≥ 4.5:1 sur son fond (vérifie avec un outil comme WebAIM Contrast Checker).

## Palettes & typographies (recette simple et professionnelle)
- **60 / 30 / 10** : 60 % couleur neutre de fond, 30 % couleur secondaire, 10 % accent (boutons, liens).
- 1 couleur d'action vive (ex. orange `#C2390F` chez Talent Engine, bleu `#2563eb` ailleurs).
- **2 polices max** : une pour les titres (souvent la même, en gras), une pour le texte. Inter/« système » = valeurs sûres.
- Échelle typo simple : 12 / 14 / 16 / 20 / 24 / 32 px — pas de tailles au hasard.

## Composants réutilisables (design system minimal)
- Button (primary / secondary / ghost), Input+label, Carte, Badge de statut, En-tête de page.
- Dans Figma : crée des **composants** + **variantes** (états : normal, hover, désactivé, erreur, chargement).
- Règle : un composant = un rôle. Si tu copies-colles le même bouton 3 fois, c'est un composant qui manque.

## Maquetter avant de coder (méthode)
1. **Wireframe** (zones grises) : structure et hiérarchie, zéro couleur.
2. **Maquette** (Figma) : couleurs, typo, espacements — desktop **et** mobile (360 px).
3. **Prototype cliquable** : relie les écrans, teste le parcours avec une vraie personne (5 min suffisent).
4. Seulement ensuite : code. Le code suit la maquette, pas l'inverse.

## À produire pour ce module
- [ ] Maquette Figma (ou papier scanné) d'une landing page.
- [ ] Maquette d'un écran mobile (360 px) avec les mêmes composants.
- [ ] Mini-charte écrite : 3 couleurs, 2 polices, 4 composants décrits.
- [ ] Expliquer en entretien : mobile-first, hiérarchie, contraste, composants.

## Tes projets (à citer)
- Talent Engine / CareHub / ScanTrack utilisent des **tokens** (canvas, surface, bordures, texte, action, forêt) : c'est un mini design system. Suis sa logique, ne bricole pas hors système.
