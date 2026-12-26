# Code Library — Leçon 04 : réseaux, sécurité, données/IA et patrons (expliqués bloc par bloc)

Fichiers : `05-Reseaux-API-Temps-reel/*`, `06-Securite-Crypto/*`, `07-IA-Data-Machine-Learning/*`, `08-Patrons-Conception/patrons.py`.

## 1. Réseaux (`reseaux.py`, `socket_tcp.py`, `api_graphql_rest.py`)

### HTTP local réel
Le fichier démarre un serveur éphémère (`ThreadingHTTPServer` sur un port libre choisi par le système, `port=0`), puis l’interroge avec `urllib` : `/health` → 200 JSON, `/produits` → 200 JSON, `/inconnu` → exception `HTTPError` 404.
À retenir : `fetch`/`urllib` ne « lèvent » pas automatiquement sur 404/500 — tu dois tester le statut. C’est pour cela que tes clients vérifient toujours `response.ok`.

### URL
`urlparse` découpe schéma, hôte, port, chemin, query. En entretien, sors la décomposition sans hésiter : c’est la question d’échauffement classique.

### REST vs GraphQL (simulation honnête)
- REST : le serveur décide de la forme ; simple, cacheable, adapté aux CRUD.
- GraphQL : le client demande les champs ; pas de sur-fetch, mais complexité serveur (résolution, N+1, limites de profondeur/requête).
- La démo simule l’exécution GraphQL en fonction pure : lisible, testable, sans prétendre être un serveur.

### Socket TCP
Cycle complet : `socket` → `bind` (port 0 = libre choisi) → `listen` → `accept` → `sendall/recv` → fermeture. TCP ordonne et livre ; UDP supprime ces garanties au profit de la vitesse — choix à justifier selon le besoin (streaming vidéo vs commande bancaire).

### WebSocket
Connexion persistante bidirectionnelle : le serveur peut pousser sans que le client demande. Dans tes projets : Socket.IO (MentorLink) ajoute reconnexion et rooms. La démo vérifie la disponibilité de la librairie sans ouvrir de serveur externe — honnête et suffisante pour comprendre le concept.

## 2. Concurrence (`concurrence.py`, Java)

### Python : threads vs processus
- **Threads** : attente E/S libère le GIL → parallèle utile pour réseau/disque. Durée totale ≈ tâche la plus lente.
- **Processus** : vrai parallélisme CPU, mémoire séparée. On découpe le travail (`map` conserve l’ordre) puis on additionne.
- **Verrou** : protège l’incrément partagé. Sans verrou, les pertes sont silencieuses — `CompteurProtege` rend le total exact.

### Java (`ExecutorServiceDemo`)
`submit()` retourne un `Future` : l’appelant ne bloque pas tant qu’il n’appelle pas `get()`. `shutdown()` propre + `awaitTermination` évite les threads orphelins. C’est le pendant Java du `ThreadPoolExecutor` Python.

## 3. Sécurité (`securite.py`, `token_jwt.py`)

### Mots de passe
`hashlib.pbkdf2_hmac` avec sel unique (16 octets, `secrets.token_bytes`) et 310 000 itérations : deux comptes au même mot de passe ont des empreintes différentes. Vérification via `hmac.compare_digest` (temps constant). En production, utilise le hasher natif du framework (bcrypt/argon2) — ici tu comprends le mécanisme que la librairie applique pour toi.

### Injection SQL
La démo prouve l’attaque : la chaîne `' OR '1'='1` cherchée en **paramétré** ne matche rien. La structure SQL et les données voyagent séparément ; l’attaquant ne peut pas redéfinir la requête. Règle à réciter sans faute.

### JWT HS256 fait main
Header + payload + signature HMAC, encodés base64url sans padding. Le vérificateur contrôle : 3 parties, signature en temps constant, expiration `exp`. Pièges à nommer : payload lisible par tous (jamais de secret), horloge serveur cohérente, secret issu de l’environnement.

## 4. Données & ML (`data_ml.py`, `pandas_analyse.py`)

### Workflow honnête
1. Charger et **documenter la provenance** (synthétique vs réel — jamais mélanger sans le dire, leçon de Cotonou Immo).
2. Nettoyer explicitement : doublons, types, `NaN`, valeurs impossibles. Chaque étape est justifiée.
3. Séparer train/test **avant** tout entraînement (seed reproductible) : évaluer sur des données vues = tricher.
4. Choisir un modèle simple d’abord (régression linéaire), mesurer MAE/R² sur train **et** test.
5. Exporter le résultat nettoyé (CSV vérifié) et raconter les limites.

### Git note
Les artefacts générés (`ventes_nettoyees.csv`, `__pycache__`) sont couverts par `.gitignore` ou à ne pas commiter : en CI, on régénère puis on vérifie.

## 5. Patrons (`patrons.py`)

- **Singleton** : une configuration partagée. Limite : état global complique les tests ; préfère l’injection de dépendances dans les vrais projets.
- **Repository** : le service dépend d’une interface (`tous()`, `par_id()`), pas du SQL. Changer la source (mémoire → SQL) ne touche pas la logique métier. C’est exactement la frontière de tes modules Talent Engine.
- **Factory** : créer le bon notifieur (email/SMS) sans coupler les appelants. Quand un canal est ajouté, seul le factory change.
- **Observer** : publier un événement, plusieurs abonnés réagissent (maison connectée, notifications). Pense à copier la liste d’abonnés avant de notifier si un abonné s’abonne/désabonne pendant l’envoi.

## Exercices (sans IA)
1. Réseaux : ajoute un chemin `/produits/{id}` au serveur local et un test 404.
2. Sécurité : ajoute une rotation de secret à la démo JWT (ancien jeton refusé après rotation) et explique la fenêtre de grâce éventuelle.
3. Data : ajoute une colonne `prix_par_piece` au nettoyage pandas et vérifie le CA recalculé.
4. Patrons : remplace le dépôt mémoire par un dépôt SQLite derrière la même interface, sans toucher le service.
