<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

/**
 * Modèle Eloquent = la table `produits`.
 * - $fillable : seuls ces champs peuvent être affectés en masse (sécurité).
 * - $casts : conversions automatiques (le JSON renvoie de vrais booléens/nombres).
 * - timestamps : Laravel maintient created_at / updated_at automatiquement.
 */
class Produit extends Model
{
    use HasFactory;

    protected $fillable = ['nom', 'prix', 'stock', 'categorie'];

    protected $casts = [
        'prix'  => 'decimal:2',
        'stock' => 'integer',
    ];
}
