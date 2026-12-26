"""REST vs GraphQL — le même besoin, deux philosophies, démo honnête sans dépendance externe.

Lancer : python3 api_graphql_rest.py
- REST : on expose des ressources (/produits, /produits/1) avec des verbes HTTP.
- GraphQL : le client décrit les champs qu’il veut ; le serveur répond exactement ça.
Ici, le « serveur GraphQL » est une fonction pure qui simule l’exécution d’une requête :
pas de bibliothèque à installer, le concept est lisible et testable.

En entretien, la réponse attendue n’est pas « GraphQL est mieux » mais :
« REST pour des APIs CRUD simples et cacheables ; GraphQL quand plusieurs clients
(apps différentes) ont des besoins de champs très différents et qu’on veut éviter le sur-fetch. »
"""
from __future__ import annotations

PRODUITS = [
    {"id": 1, "nom": "Clavier mécanique", "prix_centimes": 4_500_000, "categorie": "Informatique"},
    {"id": 2, "nom": "Souris sans fil", "prix_centimes": 1_500_000, "categorie": "Informatique"},
    {"id": 3, "nom": "Cahier A5", "prix_centimes": 150_000, "categorie": "Papeterie"},
]


# ---------------------------------------------------------------------------
# REST : une ressource = un chemin ; le serveur décide de la forme renvoyée.
# ---------------------------------------------------------------------------
def rest_get_produits() -> list[dict]:
    """GET /produits — toute la ressource, pour tous les clients (simple, cacheable)."""
    return [dict(p) for p in PRODUITS]


def rest_get_produit(identifiant: int) -> dict | None:
    """GET /produits/:id — un produit complet, ou None (-> HTTP 404 côté serveur)."""
    for produit in PRODUITS:
        if produit["id"] == identifiant:
            return dict(produit)
    return None


# ---------------------------------------------------------------------------
# GraphQL simulé : le client demande des champs ; on ne renvoie que ceux-là.
# ---------------------------------------------------------------------------
def graphql_executer(racine: str, champs: list[str]) -> dict:
    """Exécute une mini-requête GraphQL simulée.

    `racine`  : "produits" (liste) ou "produit(id:…)" déjà résolu par l’appelant.
    `champs`  : champs demandés par le client, ex. ["nom", "prix_centimes"].
    Retour : enveloppe {"data": …} comme une vraie réponse GraphQL.
    """
    if racine == "produits":
        data = [{champ: p[champ] for champ in champs} for p in PRODUITS]
        return {"data": {"produits": data}}
    raise ValueError(f"Racine GraphQL inconnue dans cette démo : {racine}")


def graphql_produit(identifiant: int, champs: list[str]) -> dict:
    """produit(id) avec sélection de champs — la promesse GraphQL : pas de sur-fetch."""
    produit = next((p for p in PRODUITS if p["id"] == identifiant), None)
    if produit is None:
        return {"data": {"produit": None}, "errors": [{"message": "Produit introuvable"}]}
    return {"data": {"produit": {champ: produit[champ] for champ in champs}}}


def executer_tests() -> None:
    # REST : forme fixe, complète.
    assert rest_get_produit(1)["nom"] == "Clavier mécanique"
    assert rest_get_produit(999) is None  # -> 404 côté HTTP réel
    assert len(rest_get_produits()) == 3

    # GraphQL : seulement les champs demandés (anti sur-fetch).
    reponse = graphql_executer("produits", ["nom"])
    assert reponse["data"]["produits"][0] == {"nom": "Clavier mécanique"}

    reponse_un = graphql_produit(2, ["nom", "prix_centimes"])
    assert reponse_un["data"]["produit"] == {"nom": "Souris sans fil", "prix_centimes": 1_500_000}
    assert "categorie" not in reponse_un["data"]["produit"]  # non demandé, non renvoyé

    introuvable = graphql_produit(999, ["nom"])
    assert introuvable["data"]["produit"] is None and "errors" in introuvable

    print("REST : formes fixes complètes OK")
    print("GraphQL (simulé) : sélection de champs, pas de sur-fetch OK")
    print("api_graphql_rest.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
