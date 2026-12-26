"""SQL avancé exécutable sur SQLite en mémoire — CTE, fenêtres, transactions, index.

Lancer : python3 sql_avance.py
SQLite est utilisé ici parce qu’il est dans la bibliothèque standard Python :
zéro installation, mêmes concepts que MySQL/PostgreSQL (CTE WITH, fonctions de fenêtre).
Sur MySQL, remplace ENGINE et quelques détails de syntaxe ; les idées restent identiques.
"""
from __future__ import annotations

import sqlite3


def connexion_demo() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript(
        """
        CREATE TABLE categories (id INTEGER PRIMARY KEY, nom TEXT NOT NULL UNIQUE);
        CREATE TABLE produits (
            id INTEGER PRIMARY KEY,
            nom TEXT NOT NULL,
            prix_centimes INTEGER NOT NULL CHECK (prix_centimes >= 0),
            stock INTEGER NOT NULL DEFAULT 0,
            categorie_id INTEGER NOT NULL REFERENCES categories(id)
        );
        CREATE TABLE commandes (
            id INTEGER PRIMARY KEY,
            client_id INTEGER NOT NULL,
            total_centimes INTEGER NOT NULL,
            statut TEXT NOT NULL
        );
        INSERT INTO categories VALUES (1, 'Informatique'), (2, 'Papeterie');
        INSERT INTO produits VALUES
            (1, 'Clavier', 4500000, 3, 1),
            (2, 'Souris', 1500000, 0, 1),
            (3, 'Cahier', 150000, 40, 2);
        INSERT INTO commandes VALUES
            (1, 10, 9000000, 'livree'),
            (2, 10, 3000000, 'livree'),
            (3, 11, 1500000, 'en_attente');
        """
    )
    return con


def executer_tests() -> None:
    con = connexion_demo()

    # 1) CTE (WITH) : nommer une étape intermédiaire lisible — le « sous-programme » du SQL.
    lignes = con.execute(
        """
        WITH ca_par_client AS (
            SELECT client_id, SUM(total_centimes) AS ca
            FROM commandes
            WHERE statut = 'livree'
            GROUP BY client_id
        )
        SELECT client_id, ca FROM ca_par_client ORDER BY ca DESC;
        """
    ).fetchall()
    assert lignes[0]["client_id"] == 10 and lignes[0]["ca"] == 12_000_000

    # 2) Fonction de fenêtre : rang dans chaque catégorie (ROW_NUMBER) sans perdre les lignes.
    lignes = con.execute(
        """
        SELECT nom, categorie_id,
               ROW_NUMBER() OVER (PARTITION BY categorie_id ORDER BY prix_centimes DESC) AS rang
        FROM produits ORDER BY categorie_id, rang;
        """
    ).fetchall()
    # Ligne la plus chère de chaque catégorie a rang 1.
    assert lignes[0]["nom"] == "Clavier" and lignes[0]["rang"] == 1
    assert lignes[-1]["nom"] == "Cahier" and lignes[-1]["rang"] == 1

    # 3) Transaction : tout ou rien. Ici on met à jour le stock seulement si la quantité suffit.
    stock_avant = con.execute("SELECT stock FROM produits WHERE id = 1").fetchone()[0]
    with con:  # commit automatique si pas d’exception, rollback sinon
        curseur = con.execute(
            "UPDATE produits SET stock = stock - 1 WHERE id = 1 AND stock >= 1"
        )
        assert curseur.rowcount == 1  # une ligne touchée = stock suffisant et décrémenté
    stock_apres = con.execute("SELECT stock FROM produits WHERE id = 1").fetchone()[0]
    assert stock_apres == stock_avant - 1

    # 4) Index : accélère WHERE/JOIN fréquents ; EXPLAIN montre le plan sans tout déballer.
    con.execute("CREATE INDEX IF NOT EXISTS idx_produits_categorie ON produits(categorie_id)")
    plan = con.execute(
        "EXPLAIN QUERY PLAN SELECT * FROM produits WHERE categorie_id = 1"
    ).fetchall()
    requete_plan = " ".join(str(dict(ligne).get("detail", "")) for ligne in plan)
    assert "produits" in requete_plan.lower()

    # 5) Anti-jointure sur une vraie table de lignes (créée pour la démo, données cohérentes).
    con.execute(
        """
        CREATE TABLE lignes_commande (
            commande_id INTEGER NOT NULL,
            produit_id INTEGER NOT NULL,
            quantite INTEGER NOT NULL
        )
        """
    )
    con.execute("INSERT INTO lignes_commande VALUES (1, 1, 2), (1, 3, 1)")
    sans_vente = con.execute(
        """
        SELECT p.nom FROM produits p
        WHERE NOT EXISTS (SELECT 1 FROM lignes_commande l WHERE l.produit_id = p.id)
        ORDER BY p.nom;
        """
    ).fetchall()
    assert [l["nom"] for l in sans_vente] == ["Souris"]  # seul produit jamais vendu

    con.close()
    print("sql_avance.py : CTE, fenêtres, transaction, index OK ✓")


if __name__ == "__main__":
    executer_tests()
