# Architecture Full-Stack — API Laravel + frontend React (CRUD complet)

## Vue d'ensemble
```
React (fetch + token) ──HTTP/JSON──► Laravel API ──► Eloquent ──► MySQL/PostgreSQL
  pages, formulaires     Bearer      routes/api.php   modèles      migrations
  erreurs affichées      Sanctum     contrôleurs      validation   seeders
```

## Laravel en 5 pièces (à savoir retrouver dans un dépôt)
1. **Routes** `routes/api.php` : `Route::apiResource('produits', ProduitController::class)` crée les 5 routes REST standard.
2. **Contrôleur** : reçoit la requête, valide, appelle le modèle, répond en JSON avec le bon code HTTP.
3. **Modèle Eloquent** : `ProduitDAL`… pardon, `Produit` = la table ; relations (`belongsTo`, `hasMany`), `$fillable` (anti sur-affectation).
4. **Validation** : `request->validate([...])` — côté serveur, toujours.
5. **Auth Sanctum** : `auth:sanctum` protège les routes ; le token est envoyé en `Authorization: Bearer …`.

## React côté client
- Un `api.ts` unique : base URL, header token, gestion d'erreur commune (Problem Details).
- Chaque écran gère chargement / erreur / vide / contenu.
- Après une écriture (POST/PATCH/DELETE) : recharger ou mettre à jour l'état local, jamais mentir à l'utilisateur.

## Fichiers fournis (à lire comme du code réel)
- `laravel-exemple/routes-api.php` — routes commentées.
- `laravel-exemple/ProduitController.php` — CRUD complet commenté.
- `laravel-exemple/Produit.php` — modèle Eloquent commenté.
- `laravel-exemple/migration-produits.php` — migration commentée.
- `react-exemple/api.ts` + `react-exemple/ProduitsPage.tsx` — client typé + page complète.

## Commandes essentielles
```bash
php artisan make:model Produit -mcr   # modèle + migration + contrôleur + resource... (vérifie les options de ta version)
php artisan migrate                   # applique les migrations
php artisan serve --port=8000         # serveur de dev
php artisan test                      # tests
```
