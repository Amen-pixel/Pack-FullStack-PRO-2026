# Projet API — FastAPI + SQLite

## Démarrer
```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8008
# puis : http://127.0.0.1:8008/docs
pytest -q
```

## À faire pour t'approprier le projet
1. Lis main.py route par route ; explique Pydantic et les codes HTTP.
2. Ajoute un filtre par infraction + son test.
3. Ajoute une suppression par id + le test du cas introuvable (404).
