# TP Back-End — exercices guidés

## TP 2.1 — SQL à la main (2 h)
Sur une base d'exemple (utilisateurs, commandes, produits) : écris 15 requêtes
(filtre, tri, JOIN, comptage par catégorie, top 5). Explique chaque `JOIN` à voix haute.

## TP 2.2 — API FastAPI CRUD complète (3 h, sans IA)
Ressource « passages » (comme Vidéo-Verbalisation) : POST validé, GET liste, DELETE.
Ajoute : tests Pytest des routes + `ruff` vert. Objectif : comprendre Pydantic et les codes HTTP.

## TP 2.3 — Lire CareHub (1 h)
Retrouve : la route de réservation, le contrôleur, le modèle, la règle anti-chevauchement d'agenda.
Explique le flux complet comme en entretien (5 min chrono, sans regarder).

## TP 2.4 — Docker propre (1 h)
Écris un `docker-compose.yml` API + PostgreSQL. Vérifie qu'un simple `docker compose up`
donne une API qui répond sur `/health`. Explique volumes vs image.
