"""Démo exécutable Phase 1 — à taper/relire après les leçons.

Exécution : python3 algorithmique.py
Objectif : montrer fonctions pures, validations, collections et mini-tests.
"""

from __future__ import annotations


def appliquer_remise(prix_centimes: int, pourcentage: int) -> int:
    """Prix après remise, en centimes entiers."""
    if prix_centimes < 0:
        raise ValueError("Prix négatif interdit")
    if not 0 <= pourcentage <= 100:
        raise ValueError("Pourcentage hors limites")
    return round(prix_centimes * (100 - pourcentage) / 100)


def analyser_commandes(commandes: list[dict]) -> dict:
    """Retourne CA livré, comptages par statut et meilleur client."""
    if not commandes:
        return {"ca_livre_centimes": 0, "par_statut": {}, "meilleur_client": None}

    ca_livre = 0
    par_statut: dict[str, int] = {}
    totaux_par_client: dict[str, int] = {}

    for commande in commandes:
        statut = commande.get("statut", "inconnu")
        total = commande.get("totalCentimes", 0)
        if total < 0:
            raise ValueError("Total de commande négatif interdit")
        par_statut[statut] = par_statut.get(statut, 0) + 1
        if statut == "livree":
            ca_livre += total
        client = commande.get("client", "Inconnu")
        totaux_par_client[client] = totaux_par_client.get(client, 0) + total

    meilleur_client = max(totaux_par_client, key=totaux_par_client.get) if totaux_par_client else None
    return {
        "ca_livre_centimes": ca_livre,
        "par_statut": par_statut,
        "meilleur_client": meilleur_client,
    }


def executer_tests() -> None:
    assert appliquer_remise(10_000, 10) == 9_000
    assert appliquer_remise(10_000, 0) == 10_000
    assert appliquer_remise(10_000, 100) == 0
    assert analyser_commandes([]) == {
        "ca_livre_centimes": 0,
        "par_statut": {},
        "meilleur_client": None,
    }
    resultat = analyser_commandes([
        {"id": 1, "client": "Awa", "totalCentimes": 5000, "statut": "livree"},
        {"id": 2, "client": "Jean", "totalCentimes": 9000, "statut": "livree"},
        {"id": 3, "client": "Awa", "totalCentimes": 2000, "statut": "en_attente"},
    ])
    assert resultat["ca_livre_centimes"] == 14000
    assert resultat["meilleur_client"] == "Jean"
    assert resultat["par_statut"] == {"livree": 2, "en_attente": 1}
    print("Tests Phase 1 : OK")


if __name__ == "__main__":
    executer_tests()
