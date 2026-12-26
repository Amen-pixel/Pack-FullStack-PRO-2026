# Mini-API FastAPI — passages vidéo-verbalisés (inspirée de Vidéo-Verbalisation).
# Lire ce fichier en entier, puis lance : uvicorn main:app --reload --port 8008

import sqlite3

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Mini API passages")
DB = "passages.db"


def connexion():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute(
        "CREATE TABLE IF NOT EXISTS passages("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, date_heure TEXT, track_id INTEGER,"
        "type_vehicule TEXT, vitesse_kmh REAL, vitesse_moy REAL, infraction INTEGER,"
        "limite_kmh REAL DEFAULT 50, plaque TEXT, image_name TEXT)"
    )
    return con


class Passage(BaseModel):
    date_heure: str
    track_id: int
    type_vehicule: str
    vitesse_kmh: float
    vitesse_moy: float
    infraction: bool = False
    limite_kmh: float = 50
    plaque: str = ""
    image_name: str = ""


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/api/passages")
def ajouter(p: Passage):
    with connexion() as con:
        con.execute(
            "INSERT INTO passages(date_heure,track_id,type_vehicule,vitesse_kmh,vitesse_moy,"
            "infraction,limite_kmh,plaque,image_name) VALUES(?,?,?,?,?,?,?,?,?)",
            (p.date_heure, p.track_id, p.type_vehicule, p.vitesse_kmh, p.vitesse_moy,
             int(p.infraction), p.limite_kmh, p.plaque, p.image_name),
        )
    return {"ok": True}


@app.get("/api/passages")
def lister():
    with connexion() as con:
        return [dict(r) for r in con.execute("SELECT * FROM passages ORDER BY id DESC")]
