# Phase 5 — Leçon 05.1 : API REST, HTTP et authentification JWT (les concepts avant FastAPI)

## 🎯 Objectif
Comprendre ce qu’est une API REST avant d’écrire une seule ligne FastAPI. Tu sauras concevoir des routes avant de les coder.

## 🧱 Prérequis
Phases 0, 1 et 2 validées. Tu sais ce qu’est une requête HTTP, un statut et du JSON.

## 📚 Vocabulaire
- **Ressource** : objet métier exposé (produit, commande, utilisateur).
- **Endpoint / route** : une combinaison méthode + chemin, par exemple `POST /produits`.
- **Méthode HTTP** : GET = lire, POST = créer, PATCH = modifier partiellement, DELETE = supprimer.
- **Statut HTTP** : code retourné par le serveur (200, 201, 400, 401, 403, 404, 409, 422, 500).
- **En-tête (header)** : métadonnée de la requête ou de la réponse.
- **JWT** : jeton signé en trois parties (en-tête, payload, signature) servant de preuve d’identité.
- **Hash** : empreinte irréversible d’une donnée ; un mot de passe se stocke haché, jamais en clair.

## 👨‍🏫 Explication du professeur

Une API REST, c’est une convention :

| Besoin métier | Méthode | Chemin | Statut de succès |
|---|---|---|---|
| Lister les produits | GET | `/produits` | 200 |
| Lire un produit | GET | `/produits/42` | 200 |
| Créer un produit | POST | `/produits` | 201 |
| Modifier partiellement | PATCH | `/produits/42` | 200 |
| Supprimer | DELETE | `/produits/42` | 200 ou 204 selon le contrat |

Le code HTTP fait partie du contrat. Créer sans répondre `201`, ou répondre `200` avec `{success:false}` en cas d’erreur, est une faute professionnelle : tes clients (React, Flutter) s’appuient sur ces codes.

## Le JWT en 30 secondes

Un JWT ressemble à ceci :

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjMifQ.signature
```

Trois parties séparées par des points :
1. **en-tête** : algorithme de signature ;
2. **payload** : informations (identifiant utilisateur, expiration) ;
3. **signature** : preuve que le serveur a émotré le jeton et qu’il n’a pas été modifié.

Point essentiel : le payload d’un JWT classique **n’est pas chiffré**. N’y mets jamais de mot de passe ni de secret. On protège les routes en vérifiant la signature et l’expiration à chaque requête.

## Le flux d’authentification complet

```text
1. L’utilisateur envoie email + mot de passe à POST /login (HTTPS obligatoire).
2. Le serveur vérifie l’email et compare le mot de passe au hash stocké.
3. Succès : le serveur émet un JWT à durée limitée.
4. Le client stocke le jeton prudemment et l’envoie ensuite dans Authorization: Bearer <token>.
5. Le serveur vérifie signature + expiration avant d’exécuter la route protégée.
6. Mot de passe ou email faux : même message générique “Identifiants invalides” (ne pas révéler lequel est faux).
```

## Erreurs à distinguer absolument
- `401 Unauthorized` : identité absente, invalide ou expirée.
- `403 Forbidden` : identité connue, mais action interdite pour ce rôle.
- `404 Not Found` : ressource inexistante.
- `409 Conflict` : doublon ou conflit d’état (email déjà utilisé, stock insuffisant).
- `422 Unprocessable Entity` : format ou règles de validation non respectées.

## ✏️ À toi
Conçois sur papier les routes de `produits` et de `commandes` : pour chaque endpoint, écris méthode, chemin, données entrantes, statut de succès, erreurs possibles.

## 🏋️ Exercice sans IA
Dessine (texte ou papier) le flux login complet avec les 6 étapes ci-dessus, puis ajoute le cas « token expiré pendant l’utilisation de l’app » : que doit faire le client ? (Réponse attendue : revenir à l’écran de connexion proprement, pas afficher un écran blanc.)

## ✅ Questions de contrôle
1. Pourquoi créer une ressource répond-elle 201 plutôt que 200 ?
2. Que vérifie le serveur à chaque requête protégée ?
3. Pourquoi le message d’échec de connexion doit-il rester générique ?
4. Quelle est la différence entre 401, 403, 404 et 422 ?
5. Peut-on mettre un mot de passe dans le payload d’un JWT classique ?

Réponses : 1) parce qu’une nouvelle ressource vient d’être créée ; 2) signature, expiration et droits ; 3) pour ne pas révéler si l’email existe ; 4) voir le tableau ci-dessus ; 5) non, le payload n’est pas chiffré.

## 🚪 Porte de validation — 05.1
Tu sais concevoir les routes REST d’une ressource et expliquer JWT sans réciter. Tu peux maintenant écrire l’API FastAPI de la leçon 05.2.
