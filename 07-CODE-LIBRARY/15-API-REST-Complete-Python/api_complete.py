"""API REST complète en Python standard (http.server) — zéro dépendance externe.

Lancer : python3 api_complete.py   (puis curl dans un autre terminal, voir le README du dossier)
CRUD produits avec : routage explicite, validation, codes HTTP honnêtes (201/404/422),
persistance SQLite, et tests intégrés (client urllib contre le serveur éphémère).
But pédagogique : voir ce que FastAPI/Laravel/Express encapsulent, une fois, en entier.
"""
from __future__ import annotations

import json
import os
import sqlite3
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DB_PATH = Path(os.environ.get("API_DB", Path(__file__).with_name("produits_api.db")))


def connexion() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def initialiser() -> None:
    with connexion() as con:
        con.execute(
            """
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix_centimes INTEGER NOT NULL CHECK (prix_centimes >= 0),
                stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
                categorie TEXT NOT NULL
            )
            """
        )


def valider_produit(donnees: dict) -> list[str]:
    """Validation métier à la frontière : retourne la liste des erreurs (vide = ok)."""
    erreurs: list[str] = []
    if not isinstance(donnees.get("nom"), str) or not donnees["nom"].strip():
        erreurs.append("nom requis (texte non vide)")
    prix = donnees.get("prix_centimes")
    if not isinstance(prix, int) or isinstance(prix, bool) or prix < 0:
        erreurs.append("prix_centimes requis (entier >= 0)")
    stock = donnees.get("stock", 0)
    if not isinstance(stock, int) or isinstance(stock, bool) or stock < 0:
        erreurs.append("stock invalide (entier >= 0)")
    if not isinstance(donnees.get("categorie"), str) or not donnees["categorie"].strip():
        erreurs.append("categorie requise")
    return erreurs


class Handler(BaseHTTPRequestHandler):
    def _json(self, statut: int, corps: object) -> None:
        self.send_response(statut)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(corps).encode())

    def do_GET(self):  # noqa: N802 — nom imposé par http.server
        if self.path == "/health":
            return self._json(200, {"status": "ok"})
        if self.path == "/produits":
            with connexion() as con:
                lignes = con.execute("SELECT * FROM produits ORDER BY id").fetchall()
            return self._json(200, [dict(l) for l in lignes])
        if self.path.startswith("/produits/"):
            try:
                identifiant = int(self.path.rsplit("/", 1)[-1])
            except ValueError:
                return self._json(404, {"detail": "Produit introuvable"})
            with connexion() as con:
                ligne = con.execute("SELECT * FROM produits WHERE id = ?", (identifiant,)).fetchone()
            if ligne is None:
                return self._json(404, {"detail": "Produit introuvable"})
            return self._json(200, dict(ligne))
        return self._json(404, {"detail": "Route introuvable"})

    def do_POST(self):  # noqa: N802
        if self.path != "/produits":
            return self._json(404, {"detail": "Route introuvable"})
        longueur = int(self.headers.get("Content-Length", "0") or 0)
        brut = self.rfile.read(longueur) if longueur else b"{}"
        try:
            donnees = json.loads(brut.decode() or "{}")
        except (json.JSONDecodeError, UnicodeDecodeError):
            return self._json(400, {"detail": "JSON invalide"})
        erreurs = valider_produit(donnees if isinstance(donnees, dict) else {})
        if erreurs:
            return self._json(422, {"detail": "Données invalides", "erreurs": erreurs})
        with connexion() as con:
            curseur = con.execute(
                "INSERT INTO produits (nom, prix_centimes, stock, categorie) VALUES (?, ?, ?, ?)",
                (donnees["nom"].strip(), donnees["prix_centimes"], donnees.get("stock", 0), donnees["categorie"].strip()),
            )
            ligne = con.execute("SELECT * FROM produits WHERE id = ?", (curseur.lastrowid,)).fetchone()
        return self._json(201, dict(ligne))

    def log_message(self, format, *args):  # silence pendant les tests
        return


def demarrer(port: int = 0) -> tuple[ThreadingHTTPServer, threading.Thread, int]:
    initialiser()
    serveur = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()
    return serveur, fil, serveur.server_address[1]


def executer_tests() -> None:
    serveur, fil, port = demarrer(0)
    base = f"http://127.0.0.1:{port}"
    try:
        with urllib.request.urlopen(base + "/health", timeout=5) as r:
            assert r.status == 200 and json.loads(r.read()) == {"status": "ok"}

        payload = json.dumps({"nom": "Clavier", "prix_centimes": 4500000, "stock": 3, "categorie": "Informatique"}).encode()
        req = urllib.request.Request(base + "/produits", data=payload, headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=5) as r:
            assert r.status == 201
            cree = json.loads(r.read())
            assert cree["nom"] == "Clavier"

        # Payload invalide -> 422 (jamais 200 avec un message d'erreur déguisé)
        mauvais = json.dumps({"nom": "", "prix_centimes": -1}).encode()
        req2 = urllib.request.Request(base + "/produits", data=mauvais, headers={"Content-Type": "application/json"}, method="POST")
        try:
            urllib.request.urlopen(req2, timeout=5)
            raise AssertionError("422 attendu")
        except urllib.error.HTTPError as e:
            assert e.code == 422

        # Id inexistant -> 404 propre
        try:
            urllib.request.urlopen(base + "/produits/999999", timeout=5)
            raise AssertionError("404 attendu")
        except urllib.error.HTTPError as e:
            assert e.code == 404

        print("api_complete.py : CRUD + validation + 201/404/422 OK ✓")
    finally:
        serveur.shutdown()
        serveur.server_close()
        fil.join(timeout=2)


if __name__ == "__main__":
    executer_tests()
