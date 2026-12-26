# Code Library — Leçon 02 : Python avancé, JavaBean/POO Java, Node asynchrone

Fichiers : `02-Python-Avance/python_avance.py`, `03-Java-Node-Concurrence/Banque.java`, `node_async.mjs`.

## Python avancé — ce qu’un recruteur veut entendre
1. **Décorateurs** (`@chronometrer`) : envelopper sans modifier. Points de vigilance : `@functools.wraps` (nom/doc conservés), transparence (`*args/**kwargs`, retour du résultat), usage réel (logs, retry, cache) — jamais « décorer pour décorer ».
2. **Context managers** (`with`) : `__exit__` est appelé même si le bloc lève une exception. Retourner `False` = laisser l’exception remonter. C’est le patron des fichiers, connexions DB et transactions.
3. **Générateurs** (`yield`) : production paresseuse, mémoire constante sur les gros flux. Piège : un générateur s’épuise ; le relire donne une liste vide.
4. **Dataclasses** : validation dans `__post_init__`, `field(default_factory=list)` obligatoire pour les collections mutables (sinon liste partagée entre instances — bug classique testé en entretien).
5. **Héritage multiple** : uniquement quand chaque parent a une responsabilité claire (`Montant` + `Etiquettable`). Au-delà, composition préférée.

## Java — même domaine, discipline différente
- `private` + validation dans le constructeur/setters : l’objet ne peut pas exister dans un état invalide.
- Argent en `long` centimes : jamais `double` pour la monnaie.
- `equals/hashCode` : à définir dès qu’un objet entre dans `HashSet`/`HashMap`, sinon l’égalité par référence surprend.
- Exceptions typées (`IllegalArgumentException`) plutôt que codes de retour silencieux pour les violations de contrat.

## Node.js asynchrone — le modèle mental à réciter
JavaScript est **mono-thread côté code**, mais les E/S (réseau, disque, timers) sont déportées et rappelées à la fin. Conséquences pratiques de la démo :
- `await` séquentiel additionne les durées ; `Promise.all` attend le plus lent.
- `try/catch` attrape les promesses rejetées comme les exceptions.
- Piège « lire → attendre → écrire » : deux tâches lisent la même valeur, un incrément est perdu. C’est la **section critique** : en vrai système, on verrouille, on met en file, ou on atomise côté base/tests.

## Exercices
1. Python : ajoute un décorateur `@retry(3)` qui réessaie une fonction qui lève une exception, puis teste-le avec un compteur d’essais.
2. Java : ajoute `equals/hashCode` basés sur un identifiant métier, puis prouve le comportement dans un `HashSet` avec une assertion.
3. Node : transforme le compteur concurrent en file séquentielle et montre pourquoi le résultat devient déterministe.

## Questions de contrôle
- Pourquoi `@wraps` est-il obligatoire ?
- Pourquoi `field(default_factory=list)` ?
- Pourquoi l’argent n’est-il jamais un `double`/`float` ?
- Pourquoi `Promise.all` est-il plus rapide que deux `await` ?
- Comment protèges-tu une section critique en Node mono-thread ?
