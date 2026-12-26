# Leçon 02 — CSS : Flexbox, Grid et responsive mobile-first

## Objectif
Mettre en page une page propre sur mobile (360 px) ET desktop, sans framework, en sachant choisir Flexbox ou Grid.

## 1. Les deux outils de mise en page (à ne pas confondre)
- **Flexbox** = 1 dimension (une ligne OU une colonne). Parfait pour : barres de navigation, boutons alignés, cartes en rangée.
- **Grid** = 2 dimensions (lignes ET colonnes). Parfait pour : grilles de produits, dashboards.

```css
/* Flex : les enfants se répartissent sur l'axe principal */
.barre { display: flex; gap: 1rem; justify-content: space-between; align-items: center; }

/* Grid : colonnes qui s'adaptent toutes seules (le secret du responsive produit) */
.grille { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 1rem; }
```
`repeat(auto-fill, minmax(220px, 1fr))` : « autant de colonnes de 220 px minimum que possible » → sur mobile 1 colonne, sur desktop 3–4, sans aucun media query pour la grille elle-même.

## 2. Mobile-first : la méthode
1. Écris d'abord les styles de base = mobile (1 colonne, gros boutons tactiles).
2. Ensuite seulement, `@media (min-width: 768px) { … }` pour tablette/desktop.
Pourquoi ? Le mobile est le cas le plus contraint ; agrandir est plus facile que rétrécir. En Afrique, la majorité du trafic est mobile : c'est un choix produit autant que technique.

## 3. Variables et cohérence
```css
:root {
  --brand: #2563eb;        /* couleur d'action : UN seul endroit à changer */
  --surface: #ffffff;
  --texte: #111827;
  --rayon: 0.75rem;
}
.bouton { background: var(--brand); color: #fff; border-radius: var(--rayon); min-height: 44px; }
```
Cibles tactiles ≥ 44 px, `:focus-visible` toujours visible, contrastes ≥ 4.5:1. Ce sont des critères d'accessibilité, pas du « beau ».

## 4. Ouvrir la démo
`demos/02-page-responsive.html` : même contenu que la leçon 01, mais mis en page.
Redimensionne la fenêtre de 360 px à 1200 px et observe : navigation qui se réorganise, grille produits qui passe de 1 à 3 colonnes.

## À toi (15 min)
1. Change `--brand` et observe toute la page changer (boutons + liens).
2. Passe la grille à `minmax(280px, 1fr)` : combien de colonnes sur desktop ?
3. Ajoute un media query pour passer le titre en plus grand à partir de 900 px.

## Exercice (30 min, sans IA)
Reprends ta page portfolio de la leçon 01 : mets-la en page (navigation horizontale sur desktop, verticale sur mobile ; projets en grille responsive). Critère : lisible à 360 px sans scroll horizontal.

## Pièges
- `width` fixe en px sur les conteneurs → scroll horizontal sur mobile. Utilise `max-width` + `margin: auto`.
- Marges négatives et `position: absolute` partout → page fragile. D'abord le flux normal, puis Flex/Grid.
- Couleurs au hasard à chaque élément → variables, toujours.
