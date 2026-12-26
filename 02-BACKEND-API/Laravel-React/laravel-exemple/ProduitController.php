<?php

namespace App\Http\Controllers;

use App\Models\Produit;
use Illuminate\Http\Request;
use Illuminate\Http\JsonResponse;

/**
 * CRUD produits — à lire comme le flux d'une requête :
 * route -> validation -> modèle -> réponse JSON.
 *
 * Codes HTTP utilisés : 200 (ok), 201 (créé), 404 (introuvable, via findOrFail),
 * 422 (validation échouée, géré automatiquement par Laravel).
 */
class ProduitController extends Controller
{
    /** GET /api/produits — liste paginée (10 par page, triée par nom). */
    public function index(): JsonResponse
    {
        $produits = Produit::query()
            ->orderBy('nom')
            ->paginate(10); // ->meta inclut total, page courante, etc.

        return response()->json($produits);
    }

    /** POST /api/produits — création après validation stricte. */
    public function store(Request $request): JsonResponse
    {
        // validate() rejette avec 422 si invalide : le front ne peut pas tricher.
        $donnees = $request->validate([
            'nom'       => ['required', 'string', 'max:120'],
            'prix'      => ['required', 'numeric', 'min:0'],
            'stock'     => ['sometimes', 'integer', 'min:0'],
            'categorie' => ['required', 'string', 'max:80'],
        ]);

        // create() n'accepte que les champs $fillable du modèle (anti sur-affectation).
        $produit = Produit::create($donnees);

        return response()->json($produit, 201); // 201 = ressource créée
    }

    /** GET /api/produits/{id} — findOrFail répond 404 automatiquement si absent. */
    public function show(Produit $produit): JsonResponse
    {
        return response()->json($produit);
    }

    /** PATCH /api/produits/{id} — mise à jour partielle validée. */
    public function update(Request $request, Produit $produit): JsonResponse
    {
        $donnees = $request->validate([
            'nom'       => ['sometimes', 'string', 'max:120'],
            'prix'      => ['sometimes', 'numeric', 'min:0'],
            'stock'     => ['sometimes', 'integer', 'min:0'],
            'categorie' => ['sometimes', 'string', 'max:80'],
        ]);

        $produit->update($donnees);

        return response()->json($produit);
    }

    /** DELETE /api/produits/{id} */
    public function destroy(Produit $produit): JsonResponse
    {
        $produit->delete();

        return response()->json(['message' => 'Produit supprimé']);
    }
}
