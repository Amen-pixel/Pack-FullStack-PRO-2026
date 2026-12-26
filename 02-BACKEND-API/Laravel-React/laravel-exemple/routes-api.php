<?php

use App\Http\Controllers\ProduitController;
use Illuminate\Support\Facades\Route;

/*
 * Routes API — fichier `routes/api.php`.
 * - apiResource crée : GET index, POST store, GET show, PUT/PATCH update, DELETE destroy.
 * - Le groupe auth:sanctum exige un token Bearer valide (sinon 401).
 * - En production, préfixe /api automatique : les routes sont sous /api/produits.
 */
Route::middleware('auth:sanctum')->group(function () {
    Route::apiResource('produits', ProduitController::class);
});

// Santé publique (monitoring, tests de déploiement)
Route::get('/health', fn () => response()->json(['status' => 'ok']));
