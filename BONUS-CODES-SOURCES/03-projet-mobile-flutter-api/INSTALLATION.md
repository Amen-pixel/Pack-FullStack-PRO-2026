# Projet 3 — Application mobile Flutter connectée à l'API Laravel

Code de référence : `03-MOBILE-FLUTTER/lib/main.dart` + `lib/api_client.dart` de ce pack.

## Prérequis
- Flutter SDK (`flutter doctor` sans erreur bloquante).
- L'API Laravel du Projet 2 fonctionnelle (`/api/health` OK).

## Installation
```bash
flutter create passages_app
cd passages_app
flutter pub add http shared_preferences provider
# Copie lib/main.dart et lib/api_client.dart dans lib/
# Renseigne baseUrl dans ApiClient :
#   - émulateur Android : http://10.0.2.2:8000/api  (10.0.2.2 = le PC hôte)
#   - appareil réel     : l'IP locale du PC sur le même Wi-Fi
flutter run
```

## Parcours à faire fonctionner dans l'ordre
1. Liste des passages affichée depuis l'API (loading/erreur gérés).
2. Connexion → token stocké en `shared_preferences` → requêtes authentifiées.
3. Détail d'un passage + favori persistant après redémarrage de l'app.

## Pièges fréquents
| Symptôme | Cause | Correction |
|---|---|---|
| `SocketException` / timeout | mauvaise URL (localhost ≠ PC depuis le téléphone) | `10.0.2.2` (émulateur) ou IP LAN (appareil) |
| 401 partout | token non envoyé | Vérifier le header `Authorization` dans `ApiClient._headers()` |
| Écran blanc au chargement | exception JSON non gérée | Décodage défensif + `try/catch` dans l'écran |

## Validation de fin de projet
- [ ] L'app affiche les données de **ton** API (pas les données simulées).
- [ ] Le token survit à un redémarrage de l'app.
- [ ] Expliquer : Stateless vs Stateful, `ListView.builder`, `setState`, `shared_preferences`.
