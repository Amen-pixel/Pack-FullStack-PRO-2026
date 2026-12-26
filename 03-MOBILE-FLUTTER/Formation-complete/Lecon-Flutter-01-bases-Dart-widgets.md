# Flutter — Leçon 01 : Dart et les Widgets (Stateless vs Stateful)

## Prérequis : `flutter doctor` sans erreur bloquante.
Objectif : écrire ton premier écran, naviguer, et expliquer l'arbre de widgets sans regarder le code.

## 1. Dart en 5 minutes (ce qui diffère de JS)
- **Typé** : `int`, `String`, `double`, `bool`, `List<Passage>`. Le compilateur attrape les erreurs tôt.
- **Null safety** : `String?` explicite « peut être null » ; `!` force (à éviter sauf certitude absolue).
- `final` (assigné une fois) / `const` (compile-time) : préfère l'immutabilité.
- `async/await` comme en JS pour le réseau.

## 2. Tout est un widget
```dart
// StatelessWidget : affichage pur à partir de props (données entrantes)
class CartePassage extends StatelessWidget {
  const CartePassage({super.key, required this.passage});
  final Passage passage;
  @override
  Widget build(BuildContext context) {
    return ListTile(title: Text('${passage.typeVehicule} — ${passage.vitesseKmh} km/h'));
  }
}

// StatefulWidget : état local mutable + setState() qui reconstruit l'écran
class EcranPassages extends StatefulWidget {
  const EcranPassages({super.key});
  @override
  State<EcranPassages> createState() => _EcranPassagesState();
}

class _EcranPassagesState extends State<EcranPassages> {
  final List<Passage> _passages = [/* … */];
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Passages')),
      body: ListView.builder(          // builder = construit à la demande (performant)
        itemCount: _passages.length,
        itemBuilder: (context, index) => CartePassage(passage: _passages[index]),
      ),
    );
  }
}
```
Règle d'entretien : **Stateless = affichage, Stateful = état**. Tu extrais un `CartePassage` Stateless dès qu'un bloc se répète — même réflexe que les composants React.

## 3. Navigation
```dart
// Push : empile un écran (retour auto via le bouton système)
Navigator.push(context, MaterialPageRoute(builder: (_) => EcranDetail(passage: p)));
// Pop : revient à l'écran précédent
Navigator.pop(context);
```

## 4. Code de référence
`lib/main.dart` (Module 3) : liste + détail + favoris persistés. Lis-le après cette leçon : chaque partie correspond à un paragraphe ci-dessus.

## Exercice (45 min, sans IA)
1. Écran liste (3 passages en dur) avec `ListView.builder`.
2. Extrait `CartePassage` Stateless.
3. Navigation vers un détail qui affiche le véhicule sélectionné.
Critère : tu accompagnes au doigt chaque widget (« celui-ci est un Scaffold, dedans un ListView, dedans des Cartes… »).

## Pièges
- `Column` de 500 enfants : instable et lent → `ListView.builder`.
- `setState` appelé après `dispose` (écran fermé pendant un appel réseau) : vérifie `if (!mounted) return;` après chaque `await` avant `setState`.
- `!` partout sur les nullables : un crash garanti en production. Gère le null proprement.
