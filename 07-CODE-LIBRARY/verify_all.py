"""Vérification globale du pack — lance tous les exemples exécutables du dossier 07.

Usage : python3 verify_all.py
Chaque démo doit imprimer son message de succès. Si une démo échoue, ce script
s’arrête avec le nom du fichier fautif : c’est fait exprès (fail fast, comme une vraie CI).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent

DEMOS_PYTHON = [
    "01-Algorithmique-Structures/algorithmes.py",
    "02-Python-Avance/python_avance.py",
    "02-Python-Avance/cache_queue.py",
    "02-Python-Avance/concurrence.py",
    "05-Reseaux-API-Temps-reel/reseaux.py",
    "05-Reseaux-API-Temps-reel/socket_tcp.py",
    "05-Reseaux-API-Temps-reel/api_graphql_rest.py",
    "05-Reseaux-API-Temps-reel/sql_avance.py",
    "06-Securite-Crypto/securite.py",
    "06-Securite-Crypto/token_jwt.py",
    "07-IA-Data-Machine-Learning/data_ml.py",
    "07-IA-Data-Machine-Learning/pandas_analyse.py",
    "08-Patrons-Conception/patrons.py",
    "15-API-REST-Complete-Python/api_complete.py",
]


def main() -> int:
    echecs: list[str] = []
    for relatif in DEMOS_PYTHON:
        chemin = RACINE / relatif
        print(f"\n=== {relatif} ===")
        resultat = subprocess.run([sys.executable, str(chemin)], capture_output=True, text=True)
        print(resultat.stdout.strip().splitlines()[-1] if resultat.stdout.strip() else "(sortie vide)")
        if resultat.returncode != 0:
            echecs.append(relatif)
            print(resultat.stderr[-2000:])
    if echecs:
        print(f"\nÉCHECS : {echecs}")
        return 1
    print(f"\nToutes les démos Python ({len(DEMOS_PYTHON)}) passent ✓")
    print("Démos Java/C/C++/Rust/Node : voir les commandes javac/gcc/g++/rustc/node dans leurs leçons.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
