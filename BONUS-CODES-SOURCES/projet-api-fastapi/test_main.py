# Tests de l'API avec le TestClient de FastAPI (aucun serveur réel).

from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_post_puis_get(monkeypatch, tmp_path):
    monkeypatch.setattr(main, "DB", str(tmp_path / "test.db"))
    payload = {
        "date_heure": "2026-11-23 08:00:01",
        "track_id": 7,
        "type_vehicule": "Voiture",
        "vitesse_kmh": 62.0,
        "vitesse_moy": 58.0,
        "infraction": True,
        "plaque": "AB123CD",
    }
    assert client.post("/api/passages", json=payload).status_code == 200
    lignes = client.get("/api/passages").json()
    assert lignes[0]["plaque"] == "AB123CD"
