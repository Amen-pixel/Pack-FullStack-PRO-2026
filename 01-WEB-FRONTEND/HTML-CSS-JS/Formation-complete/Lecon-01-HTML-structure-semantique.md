# Leçon 01 — HTML sémantique : écrire une page que les humains ET les machines comprennent

## Objectif de la leçon
À la fin, tu sais écrire une page complète, valide et accessible, sans CSS ni JS.
Si tu ne sais pas expliquer pourquoi `<main>`, `<nav>`, `<label for>` existent, refais la leçon.

## 1. À quoi sert le HTML ?
Le HTML décrit la **structure et le sens** du contenu. Il ne dit pas « mets du rouge, 24 px » (c'est le CSS).
Un bon HTML doit rester compréhensible **sans CSS** : titres dans l'ordre, liens explicites, formulaires étiquetés.
En entretien, on te demandera : « pourquoi pas que des `<div>` ? » → réponse : accessibilité (lecteurs d'écran),
SEO (les moteurs comprennent le plan de la page), maintenance (on retrouve vite les zones).

## 2. La structure minimale (ligne par ligne)
```html
<!DOCTYPE html>                         <!-- version HTML5 : le navigateur active le mode standards -->
<html lang="fr">                        <!-- lang="fr" : langue du contenu (lecteurs d'écran, SEO) -->
<head>
  <meta charset="UTF-8">                <!-- accents et caractères spéciaux corrects -->
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
                                          <!-- indispensable en mobile : sans ça, la page est zoomée/minuscule -->
  <title>Ma boutique — accueil</title>   <!-- titre de l'onglet + résultat Google -->
</head>
<body>…</body>
</html>
```

## 3. Les balises sémantiques (le squelette)
| Balise | Rôle | Exemple d'usage |
|---|---|---|
| `<header>` | En-tête de page ou de section | Logo + navigation principale |
| `<nav>` | Liens de navigation | Menu principal, fil d'Ariane |
| `<main>` | Contenu principal (UN seul par page) | L'article, la liste de produits |
| `<section>` | Groupe thématique avec titre | « Nos produits », « Avis » |
| `<article>` | Contenu autonome | Une carte produit, un billet |
| `<footer>` | Pied de page/section | Mentions légales, contact |
| `<ul>/<li>` | Liste | Menu, produits, tâches |
| `<a href>` | Lien | Toujours un texte explicite (« Voir nos produits », jamais « cliquez ici ») |
| `<img alt>` | Image | `alt` descriptif ; `alt=""` si décorative |

Hiérarchie des titres : **un seul `<h1>`**, puis `<h2>`, `<h3>`… sans sauter de niveau (h1 → h3 = erreur d'accessibilité).

## 4. Formulaires accessibles
Chaque champ a un `<label for="id-du-champ">`. Le clic sur l'étiquette met le focus sur le champ,
et le lecteur d'écran annonce « Adresse e-mail, champ de saisie ».
Attributs à connaître : `required`, `type="email"` (validation navigateur + clavier mobile adapté),
`inputmode="decimal"` (clavier numérique sur mobile), `autocomplete="email"` (remplissage auto).

## 5. Ouvrir la démo
Ouvre `demos/01-page-semantique.html` dans le navigateur. Vérifie dans l'ordre :
1. Page lisible sans CSS (désactive les styles dans les DevTools si tu veux tester).
2. Onglet par touche `Tab` : l'ordre de navigation est logique, le focus est visible.
3. Titre de l'onglet correct.

## À toi (modifications guidées — 15 min, sans IA)
1. Ajoute une section « Avis clients » avec un `<article>` par avis (nom + texte).
2. Transforme les boutons « en savoir plus » en liens avec un texte explicite.
3. Ajoute un champ e-mail correctement étiqueté dans le pied de page.

## Exercice (30 min, sans regarder la correction)
Crée `exercices/mon-portfolio.html` : en-tête avec navigation, une section « Projets » (3 articles),
une section « Contact » avec formulaire (nom, e-mail, message). Aucun CSS : uniquement la sémantique.
Correction attendue : voir la structure de la démo `01-page-semantique.html` (mêmes balises, contenu différent).
Critère de réussite : un validateur HTML (validator.w3.org) sans erreur + navigation au clavier logique.

## Pièges classiques
- Plusieurs `<h1>` ou sauts de titres → plan de page illisible pour les lecteurs d'écran.
- Placeholder comme seul « label » → disparaît à la frappe, inaccessible. Toujours un vrai `<label>`.
- `<div>` cliquable au lieu d'un `<button>`/`<a>` → invisible au clavier. Un lien navigue, un bouton agit.
