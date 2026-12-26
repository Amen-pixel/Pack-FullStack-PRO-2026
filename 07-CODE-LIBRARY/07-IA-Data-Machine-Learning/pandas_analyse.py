"""Analyse pandas complète — charger, nettoyer, grouper, visualiser en texte, exporter.

Lancer : python3 pandas_analyse.py
Ce fichier produit aussi `ventes_nettoyees.csv` dans son dossier : vérifie que tu sais
d’où viennent chaque ligne nettoyée et chaque agrégat avant de le présenter à un recruteur.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def executer_tests() -> None:
    # Données volontairement imparfaites : doublon, prix en texte, catégorie manquante.
    brut = pd.read_csv(
        # on construit en mémoire pour rester autonome (pas de fichier externe requis)
        __import__("io").StringIO(
            "date,produit,prix_quantite,quantite,categorie\n"
            "2026-01-01,Clavier,45000,2,Informatique\n"
            "2026-01-02,Souris,15000,5,Informatique\n"
            "2026-01-02,Souris,15000,5,Informatique\n"
            "2026-01-03,Cahier,1500,10,\n"
        )
    )

    # Supprimer les doublons exacts puis convertir les nombres stockés en texte.
    propre = brut.drop_duplicates().copy()
    propre["prix_quantite"] = pd.to_numeric(propre["prix_quantite"], errors="coerce")
    propre["quantite"] = pd.to_numeric(propre["quantite"], errors="coerce")
    propre = propre.dropna(subset=["prix_quantite", "quantite"])
    propre["categorie"] = propre["categorie"].fillna("Non renseignée")
    propre["total"] = propre["prix_quantite"] * propre["quantite"]

    # Agrégat métier : CA par catégorie.
    ca = propre.groupby("categorie")["total"].sum().sort_values(ascending=False)

    assert len(propre) == 3  # le doublon exact a disparu
    assert ca.loc["Informatique"] == 45000 * 2 + 15000 * 5
    assert ca.loc["Non renseignée"] == 1500 * 10

    sortie = Path(__file__).with_name("ventes_nettoyees.csv")
    propre.to_csv(sortie, index=False)
    print("CA par catégorie :")
    print(ca.to_string())
    print(f"Export vérifié : {sortie.name} ({len(propre)} lignes)")
    print("pandas_analyse.py : nettoyage + groupby + export OK ✓")


if __name__ == "__main__":
    executer_tests()
