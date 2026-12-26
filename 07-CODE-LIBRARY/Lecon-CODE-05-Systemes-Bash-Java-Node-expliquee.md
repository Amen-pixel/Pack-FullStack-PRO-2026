# Code Library — Leçon 05 : systèmes/Bash, Java moderne, Node asynchrone (expliquée ligne par ligne)

Fichiers : `10-Systemes-Bash-Make/processus_signaux.sh`, `Makefile`, `11-Java-Avance/*`, `12-Node-Avance/*`.

## 1. Bash : processus, signaux et nettoyage propre

**Vocabulaire d’abord.**
- Un **processus** est un programme en cours d’exécution, identifié par un PID.
- Le **processus parent** crée les enfants ; quand on tue un parent sans nettoyer, les enfants deviennent orphelins.
- Un **signal** est une demande adressée à un processus : `TERM` (arrêt propre demandé), `INT` (Ctrl+C), `KILL` (arrêt forcé, **non rattrapable**).

**Lecture du script démo, ligne par ligne.**
- `set -u` : référencer une variable jamais définie devient une erreur immédiate. En production, on veut échouer tôt et bruyamment plutôt que continuer avec une valeur vide.
- `trap nettoyer TERM INT` : dès qu’un de ces signaux arrive, bash exécute `nettoyer()` au lieu de mourir brutalement. C’est le mécanisme qui ferme proprement fichiers, connexions et processus enfants.
- `( … ) &` : le sous-shell tourne en arrière-plan ; `$!` capture son PID.
- `kill -TERM "$pid_enfant"` : on **demande** l’arrêt ; l’enfant peut refuser ou nettoyer. `kill -9` (SIGKILL) ne demande rien : le noyau termine immédiatement, sans nettoyage possible.
- `wait "$pid_enfant"` : le parent attend la fin et récupère le code de retour (`143` = 128 + 15/SIGTERM — lisible et explicable en entretien).
- `sleep` simule un travail long ; en vrai projet, ce serait une requête réseau ou un traitement d’images.

**Piège classique.** Tuer le parent sans tuer les enfants laisse des processus orphelins qui tournent pour toujours.
**Question de contrôle.** Pourquoi `KILL` ne peut-il pas être intercepté par un `trap` ? (Parce qu’il ne transite pas par le processus : le noyau arrête directement, sans lui laisser la parole.)

## 2. Makefile : automatiser sans retenir 20 commandes

**Idée.** Un `Makefile` est une recette : chaque **cible** (nom) dépend de commandes exécutées dans l’ordre.
- `$(PYTHON)` : variable surchargeable (`make verify-python PYTHON=python3.12`) — même philosophie que les variables d’environnement.
- `.PHONY` déclare que les cibles ne sont pas des fichiers : sinon, `make propre` croirait qu’un fichier nommé `propre` est à jour et ne ferait rien.
- Les recettes longues se coupent proprement ; une ligne qui échoue arrête `make` (comportement voulu pour une CI).

**En entretien.** « Pourquoi pas juste un script shell ? » → `make` connaît la notion de cible/dépendances et ne réexécute que ce qui est nécessaire ; parfait pour lint, tests et builds d’un monorepo.

## 3. Java moderne : collections, streams, héritage

**Records** (`record Produit(...)`) : pour des données immuables, le compilateur génère constructeur, accesseurs, `equals/hashCode/toString`. Tu écris la forme, Java écrit la mécanique.

**Streams — le pipeline à réciter.**
```text
source (List) → filter (sélectionner) → map (transformer) → collect/reduce (résultat)
```
- `collect(Collectors.groupingBy(...))` : l’équivalent Java du `GROUP BY` SQL.
- `Optional` : « peut-être absent, proprement ». `orElse(...)` évite le `NullPointerException` déguisé.
- `parallelStream()` : seulement si le travail est indépendant **et** assez gros pour amortir le coût des threads. Sur 4 éléments, il ralentit. Le dire vaut plus de points que l’utiliser partout.

**Collections à choisir.**
- `List` : ordre + doublons autorisés.
- `Set` : unicité (attention : `equals/hashCode` deviennent critiques).
- `Map` : accès par clé ; `LinkedHashMap` conserve l’ordre d’insertion pour un affichage stable.

## 4. Concurrence Java : pool, Future, timeout

**Modèle mental.**
- `ExecutorService` = un pool de threads réutilisés. Créer un thread par requête épuise les ressources ; le pool borne la concurrence.
- `submit()` retourne un `Future` : l’appelant continue pendant que la tâche tourne ; `get()` attend le résultat.
- `get(timeout)` : sans timeout, une tâche bloquée bloque tout le monde.
- `shutdown()` laisse finir les tâches en cours ; `shutdownNow()` interrompt. Toujours appeler l’un des deux, sinon le JVM peut rester ouvert.

**Démonstration.** Trois tâches de durées différentes terminent dans le désordre, mais `Future.get()` dans l’ordre de soumission rend les résultats dans cet ordre — la concurrence ne change pas la sémantique, seulement le temps.

## 5. Node : boucle d’événements (la question n°1 des entretiens JS)

**Ordre vérifié par l’exécution de `event_loop.mjs` :**
1. code synchrone immédiat ;
2. **microtâches** (Promises/`queueMicrotask`), vidées entre chaque macrotâche, dans l’ordre d’enregistrement (FIFO) ;
3. timers/E/S (macrotâches).

**Conséquences pratiques.**
- `await` ne bloque jamais les autres requêtes : pendant l’attente réseau, l’événementiel sert les suivants.
- Une promesse rejetée non attrapée fait échouer le processus : `try/catch` autour de chaque `await` réseau, comme dans `fetch`.
- Piège de la démo `PremiereDecla` : « lire, attendre, écrire » perd des mises à jour concurrentes même en mono-thread, dès qu’un `await` sépare la lecture de l’écriture. En vrai serveur : verrou applicatif, file, ou atomicité côté base.

## Exercices (sans IA)
1. Bash : ajoute un second enfant et tue uniquement le second ; prouve que le premier termine normalement.
2. Java : remplace la boucle de comptage par `groupingBy`, puis supprime `parallelStream` et mesure la différence sur 4 éléments.
3. Node : prédis l’ordre des 5 logs avant de lancer, puis vérifie. Si tu t’es trompé, explique quelle file tu as confondue.
