<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

/**
 * Une migration = l'historique versionné du schéma.
 * `php artisan migrate` rejoue les migrations dans l'ordre ;
 * `php artisan migrate:rollback` les défait (méthode down()).
 */
return new class extends Migration
{
    public function up(): void
    {
        Schema::create('produits', function (Blueprint $table) {
            $table->id();                                  // PK auto-incrémentée
            $table->string('nom', 120);
            $table->decimal('prix', 12, 2);                // argent : DECIMAL, jamais float
            $table->unsignedInteger('stock')->default(0);
            $table->string('categorie', 80);
            $table->timestamps();                          // created_at + updated_at
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('produits');
    }
};
