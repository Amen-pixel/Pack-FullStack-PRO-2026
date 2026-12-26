"""Patrons de conception utiles en backend — singleton, repository, factory, observateur.

Lancer : python3 patrons.py
Chaque patron est présenté avec : intention, quand l’utiliser, piège classique.
En entretien, on attend moins de réciter les noms que de justifier le choix.
"""
from __future__ import annotations

from typing import Callable, Protocol


# ---------------------------------------------------------------------------
# 1) Singleton : une seule instance de configuration
# ---------------------------------------------------------------------------
class Configuration:
    """Singleton paresseux et thread-safe en pratique mono-thread démo.

    Intérêt réel : une configuration partagée (base, seuils) lue partout.
    Piège : en tester le comportement quand un état global pollue les tests.
    Alternative moderne : injection de dépendances (passer la config en paramètre).
    """
    _instance: "Configuration | None" = None

    def __new__(cls) -> "Configuration":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.seuil_kmh = 50
        return cls._instance


# ---------------------------------------------------------------------------
# 2) Repository : isoler l’accès aux données derrière une interface
# ---------------------------------------------------------------------------
class DepotProduits(Protocol):
    def tous(self) -> list[dict]:
        ...
    def par_id(self, identifiant: int) -> dict | None:
        ...


class DepotMemoire:
    """Implémentation mémoire (tests/démo). En production : même interface, vraie base SQL."""

    def __init__(self, produits: list[dict]) -> None:
        self._produits = {p["id"]: p for p in produits}

    def tous(self) -> list[dict]:
        return list(self._produits.values())

    def par_id(self, identifiant: int) -> dict | None:
        return self._produits.get(identifiant)


def produit_le_plus_cher(depot: DepotProduits) -> dict | None:
    """Le service ne connaît que l’interface du dépôt, jamais le SQL."""
    produits = depot.tous()
    return max(produits, key=lambda p: p["prix_centimes"]) if produits else None


# ---------------------------------------------------------------------------
# 3) Factory : créer le bon objet sans coupler le reste du code à la classe concrète
# ---------------------------------------------------------------------------
def creer_notifieur(canal: str) -> Callable[[str], str]:
    """Retourne une fonction d’envoi selon le canal demandé.

    En production : classes Email/SMS/WhatsApp derrière la même interface,
    choisies par configuration — les appelants ne changent pas quand on ajoute un canal.
    """
    if canal == "email":
        return lambda message: f"Email envoyé : {message}"
    if canal == "sms":
        return lambda message: f"SMS envoyé : {message}"
    raise ValueError(f"Canal inconnu : {canal}")


# ---------------------------------------------------------------------------
# 4) Observateur (Observer) : publier un événement, plusieurs abonnés réagissent
# ---------------------------------------------------------------------------
class MaisonModerne:
    """Sujet : quand l’état change, les observateurs sont notifiés."""

    def __init__(self) -> None:
        self._observateurs: list[Callable[[str], None]] = []
        self._temperature = 24.0

    def abonner(self, observateur: Callable[[str], None]) -> None:
        self._observateurs.append(observateur)

    def definir_temperature(self, valeur: float) -> None:
        self._temperature = valeur
        message = f"Température mise à jour : {valeur:.1f} °C"
        for observateur in list(self._observateurs):
            observateur(message)


def executer_tests() -> None:
    # Singleton : même instance, configuration partagée.
    assert Configuration() is Configuration()

    # Repository : le service fonctionne avec n’importe quelle implémentation du protocole.
    depot = DepotMemoire([
        {"id": 1, "nom": "Clavier", "prix_centimes": 4500000},
        {"id": 2, "nom": "Souris", "prix_centimes": 1500000},
    ])
    assert produit_le_plus_cher(depot)["nom"] == "Clavier"
    assert depot.par_id(999) is None

    # Factory : deux canaux, même interface d’appel.
    assert creer_notifieur("email")("Bonjour").startswith("Email envoyé")
    assert creer_notifieur("sms")("Bonjour").startswith("SMS envoyé")

    # Observateur : deux abonnés reçoivent le même événement.
    maison = MaisonModerne()
    recus: list[str] = []
    maison.abonner(lambda m: recus.append(f"A:{m}"))
    maison.abonner(lambda m: recus.append(f"B:{m}"))
    maison.definir_temperature(26.5)
    assert len(recus) == 2 and "26.5" in recus[0]

    print("patrons.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
