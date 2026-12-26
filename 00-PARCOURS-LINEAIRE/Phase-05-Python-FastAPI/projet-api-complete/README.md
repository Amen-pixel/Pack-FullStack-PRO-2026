# API Produits — Phase 5 (FastAPI)

## Lancer
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
# Documentation interactive : http://127.0.0.1:8000/docs
```

## Tester
```bash
pytest -q
curl -s http://127.0.0.1:8000/health
```

## Ce que tu dois savoir expliquer
- Pourquoi Pydantic valide avant d’entrer dans la route.
- Pourquoi une création répond 201 et un payload invalide 422.
- Comment le TestClient évite de lancer un vrai serveur réseau.
- Pourquoi SQL paramétré (`?`) protège contre l’injection SQL.
