"""Données & ML minimal mais honnête — pandas, nettoyage, modèle, métriques.

Lancer : python3 data_ml.py
Objectif : montrer le workflow complet d’un mini-projet data, avec l’honnêteté
qui compte en entretien (train/test, pas de fuite, limites des données synthétiques).
Bibliothèques utilisées : pandas + un modèle linéaire maison en numpy
(pas de scikit-learn requis pour cette démo pédagogique).
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def creer_dataset_pedagogique() -> pd.DataFrame:
    """Petit jeu synthétique : prix immobilier simplifié (surface + pièces -> prix).

    Généré avec une vraie relation + bruit, pour pouvoir vérifier que le modèle
    retrouve bien le signal. En projet réel (Cotonou Immo), on documenterait
    précisément la part réelle vs synthétique — jamais mélanger sans le dire.
    """
    rng = np.random.default_rng(42)
    n = 200
    surface = rng.uniform(30, 250, size=n)          # m²
    pieces = rng.integers(1, 7, size=n)             # nb de pièces
    bruit = rng.normal(0, 8000, size=n)             # bruit réaliste
    prix = 250_000 + surface * 1_800 + pieces * 12_000 + bruit
    return pd.DataFrame({"surface_m2": surface, "pieces": pieces, "prix_fcfa": prix})


def nettoyer(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoyage explicite : doublons, valeurs manquantes, types numériques."""
    propre = df.drop_duplicates().copy()
    propre["surface_m2"] = pd.to_numeric(propre["surface_m2"], errors="coerce")
    propre["pieces"] = pd.to_numeric(propre["pieces"], errors="coerce")
    propre["prix_fcfa"] = pd.to_numeric(propre["prix_fcfa"], errors="coerce")
    propre = propre.dropna(subset=["surface_m2", "pieces", "prix_fcfa"])
    propre = propre[propre["prix_fcfa"] >= 0]
    return propre.reset_index(drop=True)


def regression_lineaire_simple(X: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, float]:
    """Moindres carrés via numpy : y ≈ X·w + b. On ajoute l’intercept en colonne de 1.

    C’est le modèle pédagogique : en production, on évaluerait plusieurs algorithmes
    (arbre, gradient boosting…) avec validation croisée et on garderait le meilleur sur métrique métier.
    """
    X_aug = np.column_stack([X, np.ones(len(X))])
    w, *_ = np.linalg.lstsq(X_aug, y, rcond=None)
    return w[:-1], float(w[-1])


def metriques(y_vrai: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    erreurs = y_vrai - y_pred
    mae = float(np.mean(np.abs(erreurs)))
    ss_res = float(np.sum(erreurs**2))
    ss_tot = float(np.sum((y_vrai - np.mean(y_vrai)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot else 0.0
    return {"mae": mae, "r2": r2}


def executer_tests() -> None:
    df = nettoyer(creer_dataset_pedagogique())
    assert set(["surface_m2", "pieces", "prix_fcfa"]).issubset(df.columns)
    assert len(df) > 150

    # Split train/test reproductible (seed 42) : on évalue sur des données NON vues.
    train = df.sample(frac=0.8, random_state=42)
    test = df.drop(index=train.index)
    X_train = train[["surface_m2", "pieces"]].to_numpy()
    y_train = train["prix_fcfa"].to_numpy()
    X_test = test[["surface_m2", "pieces"]].to_numpy()
    y_test = test["prix_fcfa"].to_numpy()

    coef, biais = regression_lineaire_simple(X_train, y_train)
    pred_train = X_train @ coef + biais
    pred_test = X_test @ coef + biais
    m_train, m_test = metriques(y_train, pred_train), metriques(y_test, pred_test)

    print(f"Coefficients : surface={coef[0]:.1f} FCFA/m², pièce={coef[1]:.1f} FCFA, biais={biais:.0f}")
    print(f"Train -> MAE={m_train['mae']:.0f}, R²={m_train['r2']:.3f}")
    print(f"Test  -> MAE={m_test['mae']:.0f}, R²={m_test['r2']:.3f}")

    # Le modèle doit retrouver le signal (R² élevé sur test) sans tricher (pas de fuite train/test mélangés par hasard).
    assert m_test["r2"] > 0.60
    assert coef[0] > 1000  # la surface compte positivement, comme dans la génération
    print("data_ml.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
