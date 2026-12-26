# Module 3 — Mobile cross-platform (Flutter & Dart)

## Pourquoi Flutter ?
Un seul code Dart → Android + iOS (+ web/desktop). Widgets = tout est un widget, l'UI est une
fonction de l'état : `setState()` reconstruit l'écran.

## Les bases à maîtriser
- **Dart** : typage fort, `null safety` (`?`, `!` à utiliser avec discernement), `async/await`.
- **Widgets** : `StatelessWidget` (affichage) vs `StatefulWidget` (état local) ; `Column/Row`, `ListView.builder` (performant pour de longues listes).
- **Navigation** : `Navigator.push/pop`, routes nommées.
- **API** : `http.get` (ou Dio), décodage JSON, gestion loading/erreur — exactement comme en React.
- **État global** : commence simple (`setState`), puis Provider/Riverpod quand l'arbre grandit.

## Bonnes pratiques
- Séparer : écrans / widgets réutilisables / services API / modèles.
- Tester les widgets critiques (un test qui échoue si le bouton principal disparaît).
- Images adaptées aux densités, texte qui ne déborde pas, zones tactiles ≥ 48 dp.

## TP du module
- [ ] Un écran liste + détail avec navigation.
- [ ] Appel à ton API FastAPI (TP 2.2) et affichage réel.
- [ ] Expliquer : Stateless vs Stateful, `ListView.builder` vs `Column`, `setState` et le rebuild.
