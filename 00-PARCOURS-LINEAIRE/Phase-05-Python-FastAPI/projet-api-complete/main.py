"""API FastAPI pédagogique — CRUD produits (Phase 5).

Lancement :
    pip install -r requirements.txt
    uvicorn main:app --reload --port 8000

Lis ce fichier dans l’ordre :
1. schémas Pydantic (validation à la frontière) ;
2. connexion SQLite + création de table ;
3. routes CRUD avec codes HTTP explicites.
"""

from __future__ import annotations

import os
import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("PRODUITS_DB", BASE_DIR / "produits.db"))

app = FastAPI(title="API Produits — Phase 5", version="1.0.0")


def connexion() -> sqlite3.Connection:
    """Connexion SQLite avec lignes lisibles comme des dictionnaires."""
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


initialiser()


class ProduitCreate(BaseModel):
    """Données acceptées à la création. Tout le reste est refusé ou ignoré selon la config."""
    nom: str = Field(..., min_length=1, max_length=120)
    prix_centimes: int = Field(..., ge=0)
    stock: int = Field(default=0, ge=0)
    categorie: str = Field(..., min_length=1, max_length=80)


class ProduitUpdate(BaseModel):
    """PATCH : tous les champs sont optionnels, mais ceux présents sont validés."""
    nom: str | None = Field(default=None, min_length=1, max_length=120)
    prix_centimes: int | None = Field(default=None, ge=0)
    stock: int | None = Field(default=None, ge=0)
    categorie: str | None = Field(default=None, min_length=1, max_length=80)


class ProduitOut(BaseModel):
    """Forme renvoyée au client (inclut l’id généré par le serveur)."""
    id: int
    nom: str
    prix_centimes: int
    stock: int
    categorie: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/produits", response_model=list[ProduitOut])
def lister_produits(q: str | None = Query(default=None, description="Recherche dans le nom")):
    """Liste les produits, éventuellement filtrés par un mot-clé dans le nom."""
    with connexion() as con:
        if q:
            lignes = con.execute(
                "SELECT * FROM produits WHERE nom LIKE ? ORDER BY id",
                (f"%{q}%",),
            ).fetchall()
        else:
            lignes = con.execute("SELECT * FROM produits ORDER BY id").fetchall()
    return [dict(ligne) for ligne in lignes]


@app.get("/produits/{produit_id}", response_model=ProduitOut)
def lire_produit(produit_id: int):
    with connexion() as con:
        ligne = con.execute(
            "SELECT * FROM produits WHERE id = ?", (produit_id,)
        ).fetchone()
    if ligne is None:
        raise HTTPException(status_code=404, detail="Produit introuvable")
    return dict(ligne)


@app.post("/produits", response_model=ProduitOut, status_code=201)
def creer_produit(produit: ProduitCreate):
    """Création : 201 = ressource créée. Validation déjà faite par Pydantic."""
    with connexion() as con:
        curseur = con.execute(
            "INSERT INTO produits (nom, prix_centimes, stock, categorie) VALUES (?, ?, ?, ?)",
            (produit.nom, produit.prix_centimes, produit.stock, produit.categorie),
        )
        produit_id = curseur.lastrowid
        ligne = con.execute(
            "SELECT * FROM produits WHERE id = ?", (produit_id,)
        ).fetchone()
    return dict(ligne)


@app.patch("/produits/{produit_id}", response_model=ProduitOut)
def modifier_produit(produit_id: int, modification: ProduitUpdate):
    """Modification partielle : on ne met à jour que les champs fournis."""
    champs = modification.model_dump(exclude_unset=True)
    if not champs:
        raise HTTPException(status_code=422, detail="Aucun champ à modifier")
    affectations = ", ".join(f"{nom} = ?" for nom in champs)
    valeurs = list(champs.values()) + [produit_id]
    with connexion() as con:
        curseur = con.execute(
            f"UPDATE produits SET {affectations} WHERE id = ?", valeurs
        )
        if curseur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Produit introuvable")
        ligne = con.execute(
            "SELECT * FROM produits WHERE id = ?", (produit_id,)
        ).fetchone()
    return dict(ligne)


@app.delete("/produits/{produit_id}", response_model=ProduitOut)
def supprimer_produit(produit_id: int):
    with connexion() as con:
        ligne = con.execute(
            "SELECT * FROM produits WHERE id = ?", (produit_id,)
        ).fetchone()
        if ligne is None:
            raise HTTPException(status_code=404, detail="Produit introuvable")
        con.execute("DELETE FROM produits WHERE id = ?", (produit_id,))
    return dict(ligne)
