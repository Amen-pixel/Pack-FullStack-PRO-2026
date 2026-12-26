# API REST complète en Python standard

## Lancer le serveur
```bash
python3 api_complete.py            # lance d'abord la suite de tests intégrée
# Pour servir en continu, utilise plutôt un framework (FastAPI/Laravel/Express) :
# ce fichier est pédagogique : il montre routage + validation + SQLite sans dépendance.
```

## Tester à la main (après avoir démarré un serveur équivalent, ex. FastAPI Phase 5)
```bash
curl -s http://127.0.0.1:8000/health
curl -s http://127.0.0.1:8000/produits
curl -s -X POST http://127.0.0.1:8000/produits -H 'Content-Type: application/json' \
  -d '{"nom":"Clavier","prix_centimes":4500000,"stock":3,"categorie":"Informatique"}'
```

## Ce que tu dois savoir expliquer
- Pourquoi la validation se fait à la frontière (avant la base).
- Pourquoi 201 à la création, 422 aux données invalides, 404 à l’absence.
- Pourquoi les requêtes SQL sont paramétrées (`?`), jamais concaténées.
- Ce que FastAPI (Pydantic) ou Laravel (validate()) automatisent par rapport à ce fichier.
