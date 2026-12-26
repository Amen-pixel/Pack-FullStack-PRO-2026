# Projet 2 — Application de gestion Laravel + React (CRUD complet)

Code de référence : voir le dossier `02-BACKEND-API/Laravel-React/` de ce pack
(contrôleur, modèle, migration, routes, client React, page). Ce projet les assemble en une app démontrable.

## Prérequis
- PHP 8.2+, Composer, Node 18+, MySQL ou PostgreSQL.

## Installation (backend)
```bash
composer create-project laravel/laravel mon-app
cd mon-app
php artisan install:api          # installe Sanctum + routes/api.php (Laravel récent)
# Copie les fichiers laravel-exemple/ du pack aux bons endroits, puis :
php artisan migrate
php artisan serve --port=8000    # http://127.0.0.1:8000/api/health
```

## Installation (frontend)
```bash
npm create vite@latest mon-front -- --template react-ts
cd mon-front
npm install
# Copie react-exemple/api.ts et ProduitsPage.tsx dans src/, branche-les dans App.tsx
echo "VITE_API_URL=http://127.0.0.1:8000/api" > .env
npm run dev                      # http://localhost:5173
```

## Pièges fréquents (et leurs causes)
| Symptôme | Cause probable | Correction |
|---|---|---|
| 401 sur toutes les routes | token absent/expiré | Vérifier `Authorization: Bearer …` et l'utilisateur en base |
| 422 à chaque création | validation trop stricte | Lire le JSON `errors` renvoyé par Laravel |
| CORS bloqué dans le navigateur | API sans headers CORS | Publier `config/cors.php` adaptée au dev uniquement |
| Decimals en string côté React | `decimal:2` cast Laravel | Convertir avant calcul (`Number(prix)`) |

## Validation de fin de projet
- [ ] CRUD complet depuis l'interface React.
- [ ] Un test PHPUnit par endpoint principal + un test du parcours React critique.
- [ ] Expliquer le flux d'une création en 2 min (route → validation → modèle → réponse → état React).
