"""Projet bancaire POO — Python (exécutable : python3 banque.py).

Lis ce fichier en entier AVANT de l'exécuter : chaque classe illustre un concept.
Python est dynamique : l'encapsulation y est une convention (_solde) renforcée
par des propriétés (setter validant) — compare avec Java/C++ dans le cours.
"""

from __future__ import annotations


class Compte:
    """Compte de base : encapsulation du solde + validation des opérations."""

    def __init__(self, titulaire: str, solde_initial: float = 0.0) -> None:
        if solde_initial < 0:
            raise ValueError("Solde initial négatif interdit")
        self.titulaire = titulaire
        self._solde = float(solde_initial)  # _ = privé par convention (pas d'accès direct attendu)

    @property
    def solde(self) -> float:
        """Lecture contrôlée du solde (pas de setter public : on passe par deposer/retirer)."""
        return self._solde

    def deposer(self, montant: float) -> None:
        if montant <= 0:
            raise ValueError("Montant de dépôt invalide")
        self._solde += montant

    def retirer(self, montant: float) -> None:
        if montant <= 0 or montant > self._solde:
            raise ValueError("Retrait impossible (montant invalide ou solde insuffisant)")
        self._solde -= montant

    def frais_mensuels(self) -> float:
        """Polymorphisme : chaque sous-classe redéfinit ce calcul."""
        return 0.0

    def __repr__(self) -> str:  # affichage lisible pour le débogage
        return f"{type(self).__name__}({self.titulaire!r}, solde={self._solde:.2f})"


class CompteEpargne(Compte):
    """Héritage : un CompteEpargne EST un Compte, avec en plus des intérêts."""

    TAUX_INTERET = 0.02  # 2 %

    def ajouter_interets(self) -> None:
        self._solde += self._solde * self.TAUX_INTERET

    def frais_mensuels(self) -> float:
        return 0.0  # l'épargne ne paie pas de frais (polymorphisme)


class CompteCourant(Compte):
    """Compte courant : découverts interdits ici, mais frais mensuels."""

    FRAIS = 500.0  # 500 FCFA/mois

    def frais_mensuels(self) -> float:
        return self.FRAIS


class Banque:
    """Composition : une Banque A DES comptes (pas une hérite d'eux)."""

    def __init__(self, nom: str) -> None:
        self.nom = nom
        self.comptes: list[Compte] = []

    def ouvrir(self, compte: Compte) -> None:
        self.comptes.append(compte)

    def transferer(self, source: Compte, dest: Compte, montant: float) -> None:
        """Transfert transactionnel : on vérifie TOUT avant de toucher aux soldes."""
        if source is dest or montant <= 0:
            raise ValueError("Transfert invalide")
        if montant > source.solde:  # vérification AVANT mutation
            raise ValueError("Solde insuffisant : aucun mouvement effectué")
        source.retirer(montant)
        dest.deposer(montant)

    def total_deposits(self) -> float:
        return sum(c.solde for c in self.comptes)

    def appliquer_frais(self) -> None:
        """Appel polymorphe : chaque compte calcule ses propres frais."""
        for compte in self.comptes:
            frais = compte.frais_mensuels()
            if frais and compte.solde >= frais:
                compte.retirer(frais)


def demonstration() -> None:
    banque = Banque("Banque Démo")
    epargne = CompteEpargne("Awa Koné", 100_000)
    courant = CompteCourant("Jean Todjo", 50_000)
    banque.ouvrir(epargne)
    banque.ouvrir(courant)

    epargne.deposer(25_000)
    epargne.ajouter_interets()  # 125 000 × 1,02 = 127 500
    courant.retirer(10_000)

    banque.transferer(courant, epargne, 5_000)

    print(epargne)   # CompteEpargne('Awa Koné', solde=132500.00)
    print(courant)   # CompteCourant('Jean Todjo', solde=35000.00)
    print("Total dépôts :", banque.total_deposits())

    banque.appliquer_frais()  # courant paie 500 FCFA, épargne rien
    print("Après frais :", courant)

    # --- Assertions (tests rapides intégrés) ---
    assert epargne.solde == 132_500.0
    assert courant.solde == 34_500.0
    try:
        epargne.retirer(999_999)
        raise AssertionError("Le retrait impossible aurait dû lever ValueError")
    except ValueError:
        pass  # comportement attendu
    print("Toutes les assertions passent ✓")


if __name__ == "__main__":
    demonstration()
