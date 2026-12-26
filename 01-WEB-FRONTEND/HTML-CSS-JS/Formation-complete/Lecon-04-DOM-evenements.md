# Leçon 04 — DOM & événements : rendre la page interactive

## Objectif
Lire et modifier le HTML depuis JavaScript, réagir aux clics/saisies, sans jamais exposer de faille XSS.

## 1. Le DOM en une phrase
Le navigateur transforme ton HTML en **arbre d'objets** (le DOM). JavaScript manipule cet arbre :
`document.querySelector('#titre')` trouve un élément, `.textContent` lit/écrit son texte, `.append()` ajoute un enfant.

## 2. Sélectionner (les 3 méthodes à connaître)
```js
document.getElementById('saisie');          // par id (unique)
document.querySelector('.carte');           // premier match (sélecteur CSS)
document.querySelectorAll('.carte');        // TOUTES les cartes → NodeList (convertis avec [...x] si besoin)
```

## 3. Événements : écouter, déléguer
```js
// Écouteur direct : simple.
bouton.addEventListener('click', () => { /* … */ });

// Délégation : UN écouteur sur le parent, pour N enfants (même créés après coup).
liste.addEventListener('click', (event) => {
  const bouton = event.target.closest('[data-action="supprimer"]');
  if (!bouton) return;                    // clic ailleurs : on ignore
  const id = bouton.dataset.id;           // data-* côté HTML → dataset côté JS
  supprimer(id);
});
```
La délégation est le patron à retenir pour les listes dynamiques (to-do, catalogue) : sinon, chaque nouvel élément exige un nouvel écouteur.

## 4. Sécurité : textContent, jamais innerHTML avec des données utilisateur
`innerHTML = '<b>' + saisieUtilisateur + '</b>'` exécute du HTML injecté → faille XSS (vol de session).
Toujours construire des éléments (`createElement` + `textContent`) ou échapper les données.
Si tu affiches des données qui viennent d'une API : même règle, `textContent` d'abord.

## 5. Formulaires
- `submit` + `event.preventDefault()` : intercepter l'envoi sans recharger la page.
- Lire les valeurs au moment de l'envoi (`form.elements` ou `new FormData(form)`).
- Valider côté client pour le confort, **mais le serveur revérifiera toujours** (le client est contournable).

## 6. Ouvrir la démo
`demos/04-dom-evenements.html` : liste de tâches avec délégation complète commentée.
Teste : ajoute des tâches, coche, supprime — tout fonctionne par UN seul écouteur sur la liste.

## À toi (15 min)
1. Ajoute un bouton « Tout sélectionner » (coche toutes les cases).
2. Ajoute le compteur « X tâches restantes » mis à jour à chaque action.
3. Tente l'injection : tape `<script>alert(1)</script>` comme tâche → elle doit s'afficher comme du texte, rien ne s'exécute. Si ça s'exécute, tu as utilisé `innerHTML` quelque part — corrige.

## Exercice (30 min, sans IA)
Mini panier : liste de produits (bouton « + » / « − » par ligne, quantité minimale 0), total recalculé à chaque clic, un seul écouteur délégué. Correction : même patron que la démo, données différentes.

## Pièges
- `innerHTML` avec données utilisateur/API → XSS. `textContent` par défaut.
- Écouteurs ajoutés dans une boucle à chaque rendu → doublons. Délégue ou nettoie.
- Oublier `preventDefault()` sur un formulaire → rechargement intempestif (et perte d'état).
