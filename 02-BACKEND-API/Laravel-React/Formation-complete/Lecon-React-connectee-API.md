# React connecté à l'API Laravel — le client typé et la page CRUD

## Objectif
Brancher ton React (Leçon React 01–02) sur l'API Laravel (Leçon Laravel 02) : token, chargement, erreur, création, suppression.

## 1. Le client API unique (`api.ts`) — un seul endroit pour le réseau
Principes (déjà appliqués dans `react-exemple/api.ts` fourni) :
- Base URL depuis `VITE_API_URL` (variable d'environnement Vite), jamais codée en dur par environnement.
- En-tête `Authorization: Bearer …` ajouté à chaque appel si un token existe.
- Toute réponse non-2xx devient une `Error` lisible (message Laravel si présent) : l'écran n'a pas à connaître HTTP.

## 2. La page CRUD : les 5 états à gérer
1. **Chargement** initial (message/skeleton, jamais écran blanc).
2. **Erreur** de chargement (message + bouton « Réessayer » qui relance vraiment).
3. **Liste vide** (message qui guide : « Créez votre premier produit »).
4. **Création** : formulaire validé côté client (confort), revérifié côté serveur (sécurité) ; après succès, on recharge depuis le serveur (source de vérité).
5. **Suppression** : confirmation si destructive ; après succès, même rechargement.

## 3. Le flux complet d'une création (à réciter en entretien)
```
Saisie utilisateur → validation client (longueur, formats)
→ POST /api/produits + Bearer → Laravel validate() → Produit::create($validated)
→ 201 + produit JSON → React met à jour l'écran (rechargement) → message de confirmation
```
Si le serveur répond 422 : les erreurs par champ remontent dans le formulaire (même format que la validation client).

## 4. Fichiers de référence (dans ce pack)
- Backend : `../laravel-exemple/` (contrôleur, modèle, migration, routes commentés).
- Frontend : `../react-exemple/api.ts` + `ProduitsPage.tsx` (page complète commentée).
- Projet fil rouge catalogue (données locales) : `../../Frameworks-React/projet-catalogue/`.

## Exercice (60–90 min, sans IA)
1. Branche `ProduitsPage` sur TON Laravel local (Leçon 02) : login → token → liste réelle.
2. Ajoute la modification (PATCH) avec pré-remplissage du formulaire.
3. Ajoute la pagination (le serveur paginate déjà : consomme `data` + `meta`).
Critère : déconnexion → les appels échouent en 401 gérés (écran de connexion), reconnexion → tout repart.

## Pièges
- `prix` DECIMAL arrive en **string** depuis Laravel : convertis (`Number(prix)`) avant tout calcul.
- Optimistic update aveugle (afficher « créé » avant la réponse serveur) : si 422, l'écran ment. Recharge après succès.
- Token dans le code source / commité : jamais. `.env` local, `.gitignore` dessus.
