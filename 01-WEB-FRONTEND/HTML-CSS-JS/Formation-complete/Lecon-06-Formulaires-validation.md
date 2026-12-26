# Leçon 06 — Formulaires & validation (client + serveur)

## Objectif
Construire un formulaire accessible, valider proprement côté client, et surtout comprendre pourquoi le serveur revérifie TOUT.

## 1. Anatomie d'un bon formulaire
- `<label for>` sur chaque champ, `name` présent (sinon la donnée n'est pas envoyée), `autocomplete` adapté.
- Bouton `type="submit"` dans un `<form>` : `Entrée` déclenche l'envoi naturellement.
- Messages d'erreur **expliqués** (« Mot de passe : 8 caractères minimum »), jamais juste « invalide », liés au champ via `aria-describedby`.

## 2. Valider côté client (confort, pas sécurité)
```js
// Validation native (required, type=email, minlength…) + JS pour les règles métier :
form.addEventListener('submit', (event) => {
  event.preventDefault();
  const erreurs = [];
  if (motDePasse.length < 8) erreurs.push('Mot de passe : 8 caractères minimum.');
  if (confirmation !== motDePasse) erreurs.push('Les mots de passe ne correspondent pas.');
  if (erreurs.length) { afficher(erreurs); return; }
  // … envoi uniquement si tout est valide
});
```
Le client est **contournable** (DevTools, curl) : cette validation sert à guider l'utilisateur honnête, pas à protéger. La vraie barrière est le serveur.

## 3. Valider côté serveur (le réflexe à retenir de Laravel/FastAPI)
Même règles, re-vérifiées : présence, types, plages, unicité. Réponse d'erreur structurée
(422 avec le détail par champ) affichée telle quelle dans l'UI. En entretien, cite
« validation en profondeur : client pour le confort, serveur pour la sécurité ».

## 4. Lire les valeurs proprement
`new FormData(form)` + `Object.fromEntries(...)` : récupère tous les champs nommés d'un coup,
sans `getElementById` partout. Les nombres arrivent en chaînes : convertis (`Number(v)`), vérifie `Number.isFinite`.

## 5. Ouvrir la démo
`demos/06-formulaire-validation.html` : inscription avec validation complète commentée
(longueur, correspondance, e-mail, conditions) + simulation d'envoi serveur (réponse 422 traitée comme une vraie API).

## À toi (15 min)
1. Ajoute la règle « confirm doit contenir email » et son message.
2. Montre les erreurs en ligne (sous chaque champ) ET un résumé en haut — les deux.
3. Simule une erreur serveur 409 (« e-mail déjà utilisé ») : ton UI doit l'afficher sans planter.

## Exercice (30 min, sans IA)
Formulaire de commande : nom, téléphone béninois (préfixe +229, 10 chiffres), adresse, mode de paiement (radio).
Valide chaque règle avec un message clair ; simule l'envoi avec une promesse (`setTimeout`) puis affiche « Commande reçue ».

## Pièges
- Valider uniquement côté client → faille assurée. Le serveur est l'autorité.
- Messages d'erreur vagues (« Erreur ») → l'utilisateur abandonne. Explique quoi corriger.
- `type="number"` pour les téléphones → perd le `+`, les zéros, et casse sur mobile. Utilise `type="tel"`.
