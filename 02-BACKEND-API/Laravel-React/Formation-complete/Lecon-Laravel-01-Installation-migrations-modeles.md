# Laravel — Leçon 01 : installation, migrations, modèles Eloquent

## Objectif
Créer une API Laravel de zéro, modéliser une table proprement, et savoir expliquer chaque fichier généré.

## 1. Installation (pas à pas, dans l'ordre — note chaque commande)
```bash
# Prérequis : PHP 8.2+, Composer, une base (MySQL/PostgreSQL/SQLite pour démarrer)
composer create-project laravel/laravel academy-shop
cd academy-shop

# API + authentification par token (Sanctum) — moderne, recommandé :
php artisan install:api

# Fichier .env : configure la connexion base (JAMAIS commité)
#   DB_CONNECTION=mysql  DB_HOST=127.0.0.1  DB_PORT=3306  DB_DATABASE=academy_shop  DB_USERNAME=...  DB_PASSWORD=...
php artisan migrate   # crée les tables de base (users, migrations, personal_access_tokens…)
```

## 2. Les migrations : l'historique versionné du schéma
```bash
php artisan make:model Produit -mcr   # M=Migration, C=Contrôleur, R=Resource (vérifie les options de TA version : php artisan make:model --help)
php artisan migrate                   # rejoue les migrations non appliquées, dans l'ordre
php artisan migrate:rollback          # défait la dernière salve (méthode down())
php artisan migrate:fresh --seed      # repart de zéro + seeders (données de démo)
```
Lis la migration générée (`database/migrations/xxxx_create_produits_table.php`) : `Schema::create` = la définition SQL traduite.
Règle d'or : on **ne modifie jamais** une migration déjà appliquée en équipe — on en crée une nouvelle.

## 3. Le modèle Eloquent : la table devient un objet
```php
<?php
namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Produit extends Model
{
    use HasFactory;

    // $fillable = liste BLANCHE : seuls ces champs peuvent être affectés en masse.
    // Sans elle, Produit::create($request->all()) serait une faille (sur-affectation).
    protected $fillable = ['nom', 'prix', 'stock', 'categorie'];

    // $casts = conversions automatiques à la lecture/écriture JSON.
    protected $casts = [
        'prix'  => 'decimal:2',   // argent : DECIMAL, jamais float
        'stock' => 'integer',
    ];
}
```
Relations utiles à connaître :
```php
// Un produit appartient à une catégorie ; une catégorie a plusieurs produits.
public function categorie() { return $this->belongsTo(Categorie::class); }          // côté produits
public function produits()  { return $this->hasMany(Produit::class); }               // côté catégories
```
Eager loading anti N+1 : `Produit::with('categorie')->paginate(10)` — une seule requête pour la liste + leurs catégories (le N+1 coûte une requête par ligne : piège classique d'entretien).

## 4. Seeders : des données de démo reproductibles
```bash
php artisan make:seeder ProduitSeeder
php artisan db:seed --class=ProduitSeeder
```
Un seeder + `migrate:fresh --seed` = n'importe qui (toi dans 3 mois, un recruteur) reconstruit ta base démo en une commande.

## Exercice (sans IA)
1. Crée le modèle `Produit` avec migration + seeder (5 produits).
2. Ajoute la relation `Categorie` (table + modèle + clé étrangère en migration).
3. Écris une requête Eloquent : produits de la catégorie « Informatique » avec stock > 0, tri par prix.
Critère : tu sais montrer les 3 fichiers (migration, modèle, seeder) et expliquer leur rôle en 30 secondes chacun.

## Pièges
- `float` pour l'argent → erreurs d'arrondi. `decimal`.
- `$request->all()` direct dans `create()` → sur-affectation. Valide puis crée avec `$validated`.
- Modifier une migration jouée en production/équipe → drift de schéma impossible à rattraper.
