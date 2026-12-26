# Projet mobile — Flutter (squelette guidé)

## Démarrer
```bash
flutter create projet-flutter-verso
# puis copie le contenu de lib/main.dart ci-dessous dans lib/main.dart
flutter run
```

## Concepts à retenir
- `MaterialApp` → `Scaffold` (appBar + body) → widgets.
- `StatefulWidget` + `setState` : l'UI se reconstruit quand l'état change.
- `ListView.builder` : efficace pour de longues listes.
- Appel API : remplace l'URL par celle de ton API FastAPI locale (TP 2.2).

## Fichier principal (lib/main.dart)
Voir le fichier `lib/main.dart` généré à côté de ce README : écran liste,
chargement simulé, navigation vers un détail. Lis-le, lance-le, puis branche
de vrais appels API.
