# Phase 5 — Leçon 05.2 : FastAPI CRUD, validation Pydantic et tests

## 🎯 Objectif
Construire une API FastAPI complète et testée : produits en CRUD, validation stricte, codes HTTP corrects, tests automatiques.

## 🧱 Prérequis
Leçon 05.1 validée. Python de Phase 1 acquis. Tu sais lancer un serveur avec `uvicorn`.

## 📚 Vocabulaire
- **Pydantic** : bibliothèque de validation de données et de sérialisation.
- **Schéma d’entrée** : forme attendue des données envoyées.
- **Schéma de sortie** : forme exacte renvoyée au client.
- **Dépendance** : fonction exécutée avant ta route (connexion DB, utilisateur courant…).
- **TestClient** : client FastAPI pour tester sans lancer un vrai serveur réseau.

## 👨‍🏫 Explication du professeur

FastAPI brille par trois choses :
1. Tu décris les données avec Pydantic ; FastAPI valide automatiquement.
2. Tu obtiens une documentation interactive `/docs` gratuitement.
3. Les types Python servent à la fois au code, à la validation et à la documentation.

Architecture cible de cette leçon :

```text
projet-api-complete/
├── main.py          # app FastAPI + routes (seul fichier à lancer pour démarrer)
├── test_main.py     # tests TestClient
└── requirements.txt
```

Pour un vrai projet plus grand, tu sépareras ensuite `models.py`, `routes/`, `db.py`. Ici, un fichier lisible d’abord : tu dois pouvoir expliquer chaque ligne du CRUD.

## 💻 Code complet commenté

Voir `projet-api-complete/main.py` dans ce dossier. Points à retenir en le lisant :

```python
class ProduitCreate(BaseModel):
    nom: str = Field(..., min_length=1, max_length=120)
    prix_centimes: int = Field(..., ge=0)
    stock: int = Field(default=0, ge=0)
    categorie: str = Field(..., min_length=1, max_length=80)
```

- `...` signifie « obligatoire » dans Pydantic v1/v2 selon le contexte du projet ; dans le code fourni, utilise la syntaxe du fichier généré et vérifie-la en l’exécutant ;
- `ge=0` interdit les prix négatifs dès la frontière ;
- le client ne peut pas injecter un champ inattendu sans que la validation le signale selon la configuration ;
- les schémas de sortie séparent ce que l’utilisateur envoie de ce que le serveur répond (notamment l’`id` généré).

Routes attendues :
- `GET /health` → `{"status": "ok"}` ;
- `GET /produits` → liste paginée simple ;
- `GET /produits/{id}` → produit ou `404` ;
- `POST /produits` → `201` si valide, `422` sinon ;
- `PATCH /produits/{id}` → modification partielle validée ;
- `DELETE /produits/{id}` → suppression ou `404`.

Persistance de démonstration : SQLite via `sqlite3` (simple, zéro installation). En production, tu utiliserais SQLAlchemy/modèle relationnel et une vraie base — même routes, même tests.

## 💻 Lancer et tester

```bash
cd 00-PARCOURS-LINEAIRE/Phase-05-Python-FastAPI/projet-api-complete
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
Puis dans un autre terminal :
```bash
curl -s http://127.0.0.1:8000/health
curl -s http://127.0.0.1:8000/produits
curl -s -X POST http://127.0.0.1:8000/produits -H 'Content-Type: application/json' \
  -d '{"nom":"Clavier","prix_centimes":4500000,"stock":10,"categorie":"Informatique"}'
pytest -q
```

## ✏️ À toi
1. Ajoute un filtre `?q=` sur le nom dans `GET /produits`.
2. Ajoute un test : création avec prix négatif → `422`.
3. Ajoute un test : produit inexistant → `404`.

## 🏋️ Exercice sans IA (90 minutes)
Construis la ressource `commandes` :
- créer une commande relie un client et des lignes simples (produit, quantité, prix unitaire figé au moment de l’achat) ;
- refuser quantité ≤ 0 ;
- refuser si le stock est insuffisant (`409`) ;
- décrémenter le stock dans la même transaction logique que la création ;
- tester nominal, stock insuffisant et produit inexistant.

## ✅ Questions de contrôle
1. Où se fait la validation dans FastAPI, et pourquoi est-ce précieux ?
2. Pourquoi séparer schéma d’entrée et schéma de sortie ?
3. Que répond une création réussie en REST ?
4. Pourquoi tester le 404 et le 422, pas seulement le succès ?
5. Quelle est la différence entre `GET`, `POST`, `PATCH` et `DELETE` ?

Réponses : 1) dans les modèles Pydantic à la frontière HTTP ; 2) le client ne contrôle pas l’`id` ni les champs calculés ; 3) `201` ; 4) parce que les erreurs font partie du contrat ; 5) lire, créer, modifier partiellement, supprimer.

## 🚪 Porte de validation — Phase 5
Tu passes la suite si :
- l’API répond à `/health`, liste et crée un produit ;
- un payload invalide est refusé en `422` ;
- un id inexistant répond `404` ;
- `pytest -q` est vert ;
- tu expliques Pydantic, JWT/sécurité conceptuelle et les codes HTTP sans regarder.
