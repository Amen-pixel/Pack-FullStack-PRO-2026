# Leçon 07 — Asynchrone & fetch : parler à une API sans planter l'écran

## Objectif
Savoir appeler une API avec `fetch` + `async/await`, gérer les trois états (chargement / succès / erreur) et annuler les requêtes obsolètes.

## 1. Pourquoi asynchrone ?
Un appel réseau prend du temps (100 ms à plusieurs secondes). Si on bloquait le thread, l'écran se figerait.
`fetch()` part en arrière-plan et rend une **promesse** ; `await` la « déballe » quand elle se résout.

```js
async function charger() {
  const reponse = await fetch('/api/produits');   // 1) envoi + attente de la réponse HTTP
  if (!reponse.ok) throw new Error('HTTP ' + reponse.status); // 404/500 : ok=false, pas d'exception auto !
  const donnees = await reponse.json();           // 2) lecture du corps JSON (encore un await)
  return donnees;
}
```
Piège n°1 : `fetch` ne rejette PAS sur 404/500 — vérifie toujours `reponse.ok`.

## 2. Le patron complet (à réutiliser partout)
```js
async function chargerProduits() {
  setStatut('chargement');
  try {
    const produits = await charger();
    afficher(produits);          // succès
  } catch (erreur) {
    afficherErreur(erreur);      // échec réseau ou HTTP : message clair + bouton Réessayer
  } finally {
    setStatut('termine');        // toujours exécuté :600 éteindre le spinner
  }
}
```
Les 4 états d'écran sont un critère d'entretien : chargement, erreur, vide, contenu. Jamais d'écran blanc.

## 3. Annuler une requête devenue inutile (AbortController)
Si l'utilisateur tape vite dans une recherche, 10 requêtes partent ; les réponses peuvent arriver dans le désordre.
La dernière envoyée doit gagner : annule les précédentes.
```js
let controleur;
async function rechercher(q) {
  controleur?.abort();                       // annule la requête précédente
  controleur = new AbortController();
  const r = await fetch(url + '?q=' + encodeURIComponent(q), { signal: controleur.signal });
  // si aborté, fetch lève AbortError : on l'attrape et on ignore silencieusement
}
```

## 4. Sécurité des appels
- Jamais de clé API secrète dans le front (visible de tous) : elle vit côté serveur, le serveur relaie.
- `encodeURIComponent` sur toute valeur utilisateur injectée dans l'URL.
- Les erreurs serveur (détail) ne servent pas telles quelles à l'utilisateur en production : message clair, détail journalisé côté serveur.

## 5. Ouvrir les démos
- `demos/03-api-meteo.html` (déjà fournie leçon 07 initiale) : géocodage + météo, états gérés.
- `demos/07-fetch-etats.html` : bouton « Recharger » avec spinner, erreur simulable, annulation à chaque clic.

## À toi (15 min)
1. Dans la démo météo, ajoute l'affichage du vent.
2. Dans `07-fetch-etats.html`, force une erreur (mode erreur) et vérifie que le bouton Réessayer réessaie vraiment.
3. Clique « Recharger » 5 fois vite : une seule réponse doit s'afficher (annulation).

## Exercice (30 min, sans IA)
Écran « Produits » : charge depuis un JSON local (`fetch` sur un fichier), recherche filtrante avec annulation,
4 états gérés, compteur de résultats. C'est le même patron que ton projet catalogue React (leçon suivante) — en vanilla d'abord.

## Pièges
- Oublier `if (!reponse.ok)` → on affiche « undefined » au lieu d'une erreur.
- Pas de `finally` → spinner bloqué à vie sur erreur.
- Réponses désordonnées ignorées → l'écran affiche d'anciennes données. Annule ou horodate les requêtes.
