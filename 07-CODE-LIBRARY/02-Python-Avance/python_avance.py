"""Python avancé utile en entretien et en API — commenté, testé.

Lancer : python3 python_avance.py
Couvre : décorateurs, context managers, générateurs, classes de données,
héritage multiple maîtrisé, typage, et un mini-kit de tests maison.
"""
from __future__ import annotations

import functools
import time
from dataclasses import dataclass, field
from typing import Callable, Iterator, TypeVar

T = TypeVar("T")


def chronometrer(fn: Callable[..., T]) -> Callable[..., T]:
    """Décorateur : mesure et affiche le temps d'exécution d'une fonction.

    Un décorateur est une fonction qui en enveloppe une autre SANS la modifier.
    @wraps recopie nom/docstring/signature lisible (sinon l'aide devient incompréhensible).
    Intérêt réel : journalisation systématique, retry, cache, authentification — toujours aveuglément copier.
    """
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        debut = time.perf_counter()
        resultat = fn(*args, **kwargs)
        duree_ms = (time.perf_counter() - debut) * 1000
        print(f"{fn.__name__}() : {duree_ms:.3f} ms -> {resultat!r}")
        return resultat
    return wrapper


class RessourceFermable:
    """Context manager (__enter__/__exit__) : garantit la libération, même en cas d'erreur."""

    def __init__(self, nom: str) -> None:
        self.nom = nom

    def __enter__(self) -> "RessourceFermable":
        print(f"Ouverture de {self.nom}")
        return self  # ce que reçoit la variable du `as`

    def __exit__(self, type_exc, valeur, trace) -> bool:
        print(f"Fermeture de {self.nom} (erreur={type_exc.__name__ if type_exc else 'aucune'})")
        return False  # False = ne pas avaler l'exception : elle remonte


def generateur_nombres(n: int) -> Iterator[int]:
    """Générateur : produit les valeurs à la demande, sans tout garder en mémoire.

    yield transforme la fonction en générateur : chaque appel à next() reprend là où on s'était arrêté.
    Idéal pour les gros flux (lecture de fichier ligne par ligne, pagination), là où une liste exploserait la RAM.
    """
    for i in range(n):
        yield i


@dataclass
class Produit:
    """dataclass : le boilerplate __init__/__repr__/__eq__ est généré proprement."""
    id: int
    nom: str
    prix_centimes: int
    stock: int = 0
    tags: list[str] = field(default_factory=list)  # JAMAIS [] en valeur par défaut (objet partagé !)

    def __post_init__(self) -> None:
        # Validation à la construction : un objet invalide ne peut pas exister.
        if self.prix_centimes < 0 or self.stock < 0:
            raise ValueError("Prix et stock doivent être >= 0")


class Montant:
    """Exemple d'héritage multiple maîtrisé : une classe, deux responsabilités claires."""

    def __init__(self, centimes: int) -> None:
        if centimes < 0:
            raise ValueError("Montant négatif interdit")
        self.centimes = centimes

    def __str__(self) -> str:
        return f"{self.centimes / 100:.2f} FCFA"


class Etiquettable:
    """Petit mixin : comportement réutilisable sans hiérarchie forcée."""

    def etiquette(self) -> str:
        return f"[{type(self).__name__}]"


class ProduitEtiquete(Montant, Etiquettable):
    """Héritage multiple limité et lisible : Montant donne le prix, Etiquettable l'étiquette."""

    def __init__(self, nom: str, centimes: int) -> None:
        super().__init__(centimes)
        self.nom = nom

    def __str__(self) -> str:
        return f"{self.etiquette()} {self.nom} — {super().__str__()}"


def executer_tests() -> None:
    # Décorateur : la fonction décorée garde son résultat et son nom.
    @chronometrer
    def somme_rapide(n: int) -> int:
        return sum(range(n))

    assert somme_rapide(100) == 4950
    assert somme_rapide.__name__ == "somme_rapide"

    # Context manager : fermeture même si le bloc lève une exception.
    try:
        with RessourceFermable("démo") as ressource:
            print("Dans le bloc, ressource =", ressource.nom)
            raise RuntimeError("erreur simulée")
    except RuntimeError:
        pass  # l'exception a bien remonté après __exit__

    # Générateur paresseux : on peut en reprendre une partie sans tout calculer.
    gen = generateur_nombres(5)
    assert next(gen) == 0 and next(gen) == 1
    assert list(gen) == [2, 3, 4]

    # dataclass validée + champ liste indépendant par instance.
    p1 = Produit(1, "Clavier", 4_500_000, stock=3)
    p2 = Produit(2, "Souris", 1_500_000)
    p1.tags.append("informatique")
    assert p2.tags == []  # field(default_factory=list) : pas de liste partagée

    # Héritage multiple lisible.
    pe = ProduitEtiquete("Clavier", 4_500_000)
    assert str(pe) == "[ProduitEtiquete] Clavier — 45000.00 FCFA"

    print("python_avance.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
