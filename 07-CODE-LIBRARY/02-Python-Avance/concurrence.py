"""Concurrence Python propre : threads (E/S), processus (CPU), verrous et état partagé.

Lancer : python3 concurrence.py
Idée d'entretien à réciter :
- Threads : efficaces pour les E/S (réseau, disque), limités par le GIL pour le calcul pur Python.
- Processus : vraie parallélisation CPU, mais état non partagé par défaut (communication explicite).
- État mutable partagé = danger : on protège par un verrou OU on partitionne le travail (map/reduce).
"""
from __future__ import annotations

import os
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from threading import Lock


def tache_io(nom: str, duree: float) -> str:
    """Simule une E/S lente (réseau/disque) : le thread dort, le GIL est libéré."""
    time.sleep(duree)
    return f"{nom} fait"


def somme_carrees(plage: range) -> int:
    """Calcul CPU pur : à paralléliser en PROCESSUS, pas en threads (GIL)."""
    return sum(i * i for i in plage)


class CompteurProtege:
    """Compteur partagé protégé par un verrou : l'incrément devient atomique."""

    def __init__(self) -> None:
        self._valeur = 0
        self._verrou = Lock()

    def incrementer(self) -> None:
        with self._verrou:  # une seule thread à la fois dans la section critique
            self._valeur += 1

    def valeur(self) -> int:
        with self._verrou:
            return self._valeur


def executer_tests() -> None:
    # 1) Threads pour l'E/S : durée ≈ plus longue tâche, pas la somme.
    debut = time.perf_counter()
    with ThreadPoolExecutor(max_workers=3) as pool:
        resultats = list(pool.map(lambda x: tache_io(*x), [("A", 0.20), ("B", 0.10), ("C", 0.05)]))
    duree_threads = time.perf_counter() - debut
    assert resultats == ["A fait", "B fait", "C fait"]
    assert duree_threads < 0.35, duree_threads

    # 2) Processus pour le CPU : découpe le travail, chaque worker calcule sa part.
    morceaux = [range(0, 250), range(250, 500), range(500, 750), range(750, 1000)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        parts = list(pool.map(somme_carrees, morceaux))
    attendu = sum(i * i for i in range(1000))
    assert sum(parts) == attendu

    # 3) État partagé : sans verrou, des incréments se perdent ; avec verrou, le total est exact.
    compteur = CompteurProtege()
    n_threads, par_thread = 8, 2000

    def boucle() -> None:
        for _ in range(par_thread):
            compteur.incrementer()

    with ThreadPoolExecutor(max_workers=n_threads) as pool:
        list(pool.map(lambda _: boucle(), range(n_threads)))
    assert compteur.valeur() == n_threads * par_thread

    print(f"Threads E/S : {duree_threads:.2f} s (parallèle) OK")
    print(f"Processus CPU : somme des carrés exacte OK (workers max={os.cpu_count()})")
    print("Concurrence Python : threads/processus/verrou OK ✓")


if __name__ == "__main__":
    executer_tests()
