# =====================================================================
# Makefile pédagogique — automatiser les vérifications du pack (lu ligne par ligne)
# Lancer une cible : make <nom>
#   make aide          : affiche cette aide
#   make verify-python : lance toutes les démos Python du pack
#   make test-banque   : rejoue la démo bancaire C (si gcc est présent)
#   make propre        : supprime les artefacts générés (caches, CSV de démo)
# =====================================================================

PYTHON ?= python3

.PHONY: aide verify-python test-banque propre

aide:
	@echo "Cibles disponibles : aide, verify-python, test-banque, propre"

verify-python:
	$(PYTHON) 07-CODE-LIBRARY/verify_all.py

test-banque:
	gcc -std=c11 -Wall -Wextra -o /tmp/banque_pack_test 07-CODE-LIBRARY/04-C-Cpp-Rust-Systemes/banque.c && /tmp/banque_pack_test

propre:
	rm -rf 07-CODE-LIBRARY/07-IA-Data-Machine-Learning/ventes_nettoyees.csv
	find . -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
	@echo "Nettoyage terminé"
