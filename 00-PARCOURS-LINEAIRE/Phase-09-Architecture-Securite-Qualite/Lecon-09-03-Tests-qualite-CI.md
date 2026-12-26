# Phase 9 — Leçon 09.3 : tests, qualité et CI (prouver que ça marche)

## 🎯 Objectif
Écrire des tests utiles en Python/FastAPI et comprendre le rôle d’une CI.

## 👨‍🏫 Explication du professeur

Un test n’est pas une cérémonie. C’est une promesse vérifiable :

```text
Étant donné un produit valide
Quand je POST /produits
Alors je reçois 201 et le produit relu contient les mêmes données
```

Tu testes en priorité :
1. les calculs métier (fonctions pures) ;
2. les contrats HTTP (statuts, validation, 404) ;
3. les autorisations (401/403) ;
4. les cas limites (vide, bornes, doublons).

## 🧪 Exemple minimal (déjà présent dans le projet FastAPI)

```python
def test_validation_prix_negatif(client):
    r = client.post("/produits", json={... "prix_centimes": -1 ...})
    assert r.status_code == 422
```

Ce test vaut de l’or : il prouve que la frontière rejette une donnée absurde avant la base.

## La CI en une phrase

À chaque push ou PR, un robot rejoue lint + types + tests + build sur une machine propre. Si c’est rouge, on ne merge pas. C’est la différence entre « ça marche chez moi » et « ça marche ».

Commandes types (adapte au projet) :
```bash
ruff check src tests
pytest -q
pnpm lint && pnpm test
```

## Quand un test échoue après un changement
1. Lis l’assertion en entier.
2. Décide : le nouveau comportement est-il voulu ?
3. Oui → mets à jour le test et explique pourquoi dans la PR.
4. Non → corrige le code. Ne baisse jamais le test pour le faire passer sans comprendre.

## Exercice
Ajoute au projet FastAPI Phase 5 : un test de recherche `?q=`, un test PATCH partiel, un test DELETE puis GET en 404. Lance `pytest -q`. Casse volontairement un statut pour voir le test échouer, puis répare.

## 🚪 Porte de validation
Tu sais lancer les tests, lire un échec, distinguer régression et intention changée, et expliquer pourquoi la CI protège l’équipe.
