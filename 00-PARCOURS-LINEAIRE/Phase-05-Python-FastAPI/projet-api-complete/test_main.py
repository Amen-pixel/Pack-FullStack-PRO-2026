"""Tests de l’API produits (TestClient, base isolée dans tmp_path)."""

import importlib
import os

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client(tmp_path, monkeypatch):
    db = tmp_path / "test_produits.db"
    monkeypatch.setenv("PRODUITS_DB", str(db))
    import main

    importlib.reload(main)  # recharge avec la nouvelle base temporaire
    return TestClient(main.app)


def produit_valide(**remplacements):
    donnees = {
        "nom": "Clavier mécanique",
        "prix_centimes": 4_500_000,
        "stock": 10,
        "categorie": "Informatique",
    }
    donnees.update(remplacements)
    return donnees


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_creation_et_lecture(client):
    r = client.post("/produits", json=produit_valide())
    assert r.status_code == 201
    cree = r.json()
    assert cree["nom"] == "Clavier mécanique"
    assert cree["id"] >= 1

    r2 = client.get(f"/produits/{cree['id']}")
    assert r2.status_code == 200
    assert r2.json()["prix_centimes"] == 4_500_000


def test_validation_prix_negatif(client):
    r = client.post("/produits", json=produit_valide(prix_centimes=-1))
    assert r.status_code == 422


def test_produit_introuvable(client):
    r = client.get("/produits/999999")
    assert r.status_code == 404


def test_modification_partielle_et_suppression(client):
    cree = client.post("/produits", json=produit_valide()).json()
    r = client.patch(f"/produits/{cree['id']}", json={"stock": 7})
    assert r.status_code == 200
    assert r.json()["stock"] == 7
    assert r.json()["nom"] == cree["nom"]  # inchangé

    r2 = client.delete(f"/produits/{cree['id']}")
    assert r2.status_code == 200
    assert client.get(f"/produits/{cree['id']}").status_code == 404
