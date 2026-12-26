# Flutter & Dart — cours commenté (widgets, navigation, API, token)

## Dart en 2 minutes
- Typé, `null safety` (`String?` peut être null, `!` force — à éviter sauf certitude).
- `final`/`const` pour l'immutabilité ; `async/await` comme en JS.
- Tout est un widget ; l'UI est une fonction de l'état.

## Arborescence des widgets
- `StatelessWidget` : affichage pur (props).
- `StatefulWidget` : état local mutable via `setState()` → rebuild.
- `MaterialApp` → `Scaffold(appBar:, body:)` → `Column/Row/ListView.builder`.
- `ListView.builder` : construit les éléments à la demande (performant) — jamais une grosse `Column` de 500 enfants.

## Navigation
```dart
// Push : empile un écran (bouton retour automatique)
Navigator.push(context, MaterialPageRoute(builder: (_) => EcranDetail(passage: p)));
// Pop : revient à l'écran précédent
Navigator.pop(context);
```

## Appels HTTP + JSON + token (le patron complet)
Voir `lib/api_client.dart` : `http` + `shared_preferences` pour stocker le token,
décodage JSON défensif, erreurs converties en exceptions lisibles.

## Gestion d'état simple (sans framework d'abord)
`setState` suffit pour un écran. Quand l'état est partagé (session, panier), passe à **Provider** :
un `ChangeNotifier` notifie les widgets à l'écoute. Sache expliquer *pourquoi* (éviter le prop-drilling).

## Application complète du module
`lib/main.dart` : liste de passages (API simulée puis réelle), détail, favoris en `shared_preferences`.
Objectif : la brancher sur l'API Laravel du Module 2 (même URLs, même token Sanctum).

## Commandes
```bash
flutter create mon_app
flutter pub add http shared_preferences provider
flutter run            # sur émulateur/appareil
flutter analyze        # analyse statique
flutter test           # tests de widgets
```
