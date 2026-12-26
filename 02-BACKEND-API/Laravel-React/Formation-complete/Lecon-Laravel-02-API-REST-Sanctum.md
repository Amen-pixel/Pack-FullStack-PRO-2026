# Laravel — Leçon 02 : API REST complète + validation + Sanctum

## Objectif
Une API CRUD professionnelle : routes REST, validation, codes HTTP justes, authentification par token.

## 1. Les routes (`routes/api.php`) — 5 lignes pour 5 endpoints
```php
use App\Http\Controllers\ProduitController;
use Illuminate\Support\Facades\Route;

// apiResource crée : GET index, POST store, GET show, PUT/PATCH update, DELETE destroy.
Route::middleware('auth:sanctum')->group(function () {
    Route::apiResource('produits', ProduitController::class);
});

Route::get('/health', fn () => ['status' => 'ok']); // santé publique (monitoring/tests)
```
Préfixe `/api` automatique. `auth:sanctum` = middleware : sans token valide → 401 avant même le contrôleur.

## 2. Le contrôleur : valider AVANT de toucher la base
```php
public function store(Request $request): JsonResponse
{
    // validate() : rejette en 422 { message, errors: {champ: [...]}} si invalide.
    $donnees = $request->validate([
        'nom'       => ['required', 'string', 'max:120'],
        'prix'      => ['required', 'numeric', 'min:0'],
        'stock'     => ['sometimes', 'integer', 'min:0'],
        'categorie' => ['required', 'string', 'max:80'],
    ]);
    $produit = Produit::create($donnees); // $fillable protège contre la sur-affectation
    return response()->json($produit, 201);
}
```
Codes HTTP à retenir : 200 ok · 201 créé · 400/422 validation · 401 non connecté · 403 sans droit · 404 introuvable (`findOrFail` le génère) · 409 conflit (ex. e-mail en double) · 500 erreur serveur.

## 3. Sanctum : connexion, token, déconnexion
```php
// POST /api/login { email, password } → { token }
public function login(Request $request)
{
    $identifiants = $request->validate([
        'email'    => ['required', 'email'],
        'password' => ['required', 'string'],
    ]);
    if (!Auth::attempt($identifiants)) {
        return response()->json(['message' => 'Identifiants invalides'], 401);
        // Message GÉNÉRIQUE volontaire : ne révèle jamais si l'e-mail existe.
    }
    $user = Auth::user();
    // createToken('mobile') : nom libre (par appareil). Le clair n'est renvoyé QU'UNE fois !
    return ['token' => $user->createToken('mobile')->plainTextToken, 'user' => $user];
}

// POST /api/logout (auth:sanctum) : révoque le token courant
public function logout(Request $request)
{
    $request->user()->currentAccessToken()->delete();
    return ['message' => 'Déconnecté'];
}
```
Sécurité : mots de passe hachés (bcrypt/argon via `Hash::make` ou le cast `hashed`), token clair jamais stocké en base (seul son hash), côté client : en-tête `Authorization: Bearer <token>`.

## 4. Tester l'API (curl, dans l'ordre)
```bash
php artisan serve --port=8000
curl -s http://127.0.0.1:8000/api/health
curl -s -X POST http://127.0.0.1:8000/api/login -H 'Content-Type: application/json' \
  -d '{"email":"admin@exemple.com","password":"secret123"}'   # → token
curl -s http://127.0.0.1:8000/api/produits -H "Authorization: Bearer TON_TOKEN"
curl -s -X POST http://127.0.0.1:8000/api/produits -H "Authorization: Bearer TON_TOKEN" \
  -H 'Content-Type: application/json' -d '{"nom":"Clavier","prix":45000,"stock":10,"categorie":"Informatique"}'
```
Et les tests automatisés :
```bash
php artisan make:test ProduitApiTest
php artisan test
```
Un test d'API utile couvre : 401 sans token, 422 avec payload invalide, 201 avec payload valide, 404 sur id inexistant.

## Exercice (sans IA)
1. Endpoint `GET /api/produits` paginé + recherche par nom (`?q=`).
2. Test 422 : prix négatif refusé avec message par champ.
3. Test 401 : requête sans token refusée.
Critère : tu montres la route, la validation, le test — en 1 minute.

## Pièges
- Répondre 200 sur une création ratée → le front croit que tout va bien. Codes honnêtes, toujours.
- Renvoyer le message d'erreur « e-mail inconnu » vs « mot de passe faux » → aide l'attaquant à énumérer les comptes. Message générique.
- Stocker le token clair côté client sans protection (localStorage lisible par tout JS) : en démo c'est acceptable et documenté ; en production, cookie HttpOnly sur le web.
