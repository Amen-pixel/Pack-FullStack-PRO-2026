# Flutter — Leçon 02 : appels API, JSON, token persistant, état simple

## Objectif
Brancher ton app sur l'API Laravel du Module 2 : connexion, token stocké, liste réelle, erreurs gérées.

## 1. Le client API (voir `lib/api_client.dart`, déjà commenté)
Points à savoir réciter :
- **URL de base selon la cible** : émulateur Android `http://10.0.2.2:8000/api` (10.0.2.2 = le PC hôte vu depuis l'émulateur) ; appareil réel = IP locale du PC sur le même Wi-Fi. `localhost` depuis le téléphone = le téléphone lui-même : piège n°1.
- **Token** : stocké dans `shared_preferences` après login, jamais en dur ; header `Authorization: Bearer …` ajouté à chaque requête.
- **Décodage défensif** : `(json['vitesse_kmh'] as num?)?.toDouble() ?? 0` — un champ absent ne doit pas planter l'app.
- **Erreurs** : statut non-2xx → exception lisible, affichée dans l'écran (pas un écran blanc).

## 2. État : setState d'abord, Provider ensuite
- Un écran, un état local → `setState` suffit (liste, chargement, erreur).
- État **partagé** (session, panier, favoris globaux) → **Provider** (`ChangeNotifier` + `notifyListeners()`) : les widgets à l'écoute se reconstruisent, sans « prop-drilling ».
Justification à donner en entretien : « je commence simple, je monte en abstraction quand l'arbre grandit » — pas l'inverse.

## 3. Les 4 états d'écran (même exigence qu'en web)
chargement (spinner/skeleton) · erreur (message + réessayer) · vide (message qui guide) · contenu.
Après chaque `await` : `if (!mounted) return;` avant `setState` (l'écran peut avoir été fermé entre-temps).

## 4. Flux complet à réciter
```
Login (POST /api/login) → token reçu → shared_preferences
→ GET /passages + Bearer → JSON décodé en objets Passage
→ ListView.builder → tap → EcranDetail(passage)
```

## Exercice (60 min, sans IA)
1. Branche `ApiClient.passages()` sur ton Laravel local ; affiche la liste réelle.
2. Ajoute l'écran de connexion : email/password → token persisté → navigation vers la liste.
3. Redémarre l'app : la session doit toujours être valide (token relu au démarrage).
Critère : coupe le réseau (mode avion) → l'écran affiche une erreur claire, pas un crash.

## Pièges
- Mauvais host (localhost sur téléphone) → `SocketException`, 100 % des débutants.
- `jsonDecode` sur un corps vide/non-JSON (erreur 500 HTML) → vérifie le statut AVANT de décoder.
- Fragments de token dans le code source commité : jamais. `.env`/config locale uniquement.
