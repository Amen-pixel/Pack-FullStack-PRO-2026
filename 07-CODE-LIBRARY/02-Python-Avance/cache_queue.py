"""Cache et files de tâches — les deux mécanismes qui évitent de recalculer/rejouer.

Lancer : python3 cache_queue.py
- Cache LRU maison : on garde les résultats récents, on évince le moins récemment utilisé.
- File en mémoire : producteur -> file -> consommateur (modèle des jobs/outbox de tes projets).
En production : Redis pour le cache partagé, Celery/RQ/bullmq pour les jobs durables —
les idées restent exactement celles-ci.
"""
from __future__ import annotations

import queue
import threading
import time
from collections import OrderedDict
from typing import Callable, Hashable, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class CacheLRU:
    """Cache à capacité fixe : hit = résultat instantané, miss = calcul + insertion.

    OrderedDict conserve l’ordre d’usage : à chaque accès réussi, la clé remonte en tête ;
    quand on dépasse la capacité, on évince la queue (least recently used).
    """

    def __init__(self, capacite: int) -> None:
        if capacite <= 0:
            raise ValueError("capacité positive requise")
        self.capacite = capacite
        self._cache: OrderedDict[K, V] = OrderedDict()
        self.hits = 0
        self.misses = 0

    def obtenir_ou_calculer(self, cle: K, calculer: Callable[[], V]) -> V:
        if cle in self._cache:
            self.hits += 1
            self._cache.move_to_end(cle)  # devient la plus récemment utilisée
            return self._cache[cle]
        self.misses += 1
        valeur = calculer()
        self._cache[cle] = valeur
        if len(self._cache) > self.capacite:
            self._cache.popitem(last=False)  # évince la moins récemment utilisée
        return valeur


def traiter_jobs_dans_thread() -> list[str]:
    """Producteur -> Queue -> consommateur dans un thread séparé (patron des workers)."""
    file_jobs: queue.Queue[str] = queue.Queue()
    resultats: list[str] = []

    def consommateur() -> None:
        while True:
            tache = file_jobs.get()
            if tache is None:  # sentinelle de fin
                file_jobs.task_done()
                break
            resultats.append(f"traité: {tache}")
            file_jobs.task_done()

    worker = threading.Thread(target=consommateur, daemon=True)
    worker.start()
    for numero in range(1, 4):
        file_jobs.put(f"job-{numero}")
    file_jobs.join()          # attend que chaque tâche soit marquée terminée
    file_jobs.put(None)       # sentinelle
    worker.join(timeout=2)
    return resultats


def executer_tests() -> None:
    appels = {"n": 0}

    def calculer_carre(x: int) -> int:
        appels["n"] += 1
        return x * x

    cache: CacheLRU[int, int] = CacheLRU(capacite=2)
    assert cache.obtenir_ou_calculer(3, lambda: calculer_carre(3)) == 9   # miss
    assert cache.obtenir_ou_calculer(3, lambda: calculer_carre(3)) == 9   # hit : pas de recalcul
    assert appels["n"] == 1 and cache.hits == 1 and cache.misses == 1

    # Éviction LRU : capacité 2, on touche 3 puis 4 -> 5 évince... on vérifie la politique.
    cache.obtenir_ou_calculer(4, lambda: calculer_carre(4))
    cache.obtenir_ou_calculer(5, lambda: calculer_carre(5))  # dépasse -> évince la moins récente (3)
    assert cache.obtenir_ou_calculer(3, lambda: calculer_carre(3)) == 9  # miss à nouveau
    assert appels["n"] == 4

    resultats = traiter_jobs_dans_thread()
    assert resultats == ["traité: job-1", "traité: job-2", "traité: job-3"]

    print("cache_queue.py : cache LRU + file/thread OK ✓ (en prod : Redis + worker durable)")


if __name__ == "__main__":
    executer_tests()
