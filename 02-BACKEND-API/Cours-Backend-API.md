# Module 2 — Back-End, APIs & Infrastructure

## 1. SQL & bases de données relationnelles
- Modéliser : tables, clés primaires/étrangères, relations 1-N et N-M (table de jonction).
- Requêtes essenciais : `SELECT … WHERE … ORDER BY`, `JOIN`, `GROUP BY … HAVING`, sous-requêtes.
- Index : accélèrent les lectures, coûtent de l'espace et ralentissent les écritures.
- **Toujours** des requêtes préparées / ORM paramétré → jamais de concaténation de chaîne (injection SQL).

## 2. API REST
- Ressources + verbes : `GET` lire, `POST` créer, `PATCH` modifier, `DELETE` supprimer.
- Codes HTTP justes : 200, 201 (créé), 400 (validation), 401 (non connecté), 403 (sans droit), 404, 409 (conflit), 422/500.
- Format d'erreur cohérent (ex. RFC 9457 Problem Details, utilisé dans Talent Engine).
- Validation côté **serveur** toujours (le front ne protège de rien).
- Authentification : sessions/cookies HttpOnly ou jetons ; hachage des mots de secrets (jamais en clair, jamais dans le front ni dans Git).

## 3. Python & FastAPI (ton stack Vidéo-Verbalisation)
- Pydantic : modélise et valide les entrées/sorties.
- Structure : routes → services → dépôt (DB). Teste les routes avec `TestClient`.
- Config externe : `config.yaml` / variables d'environnement — jamais de secrets ni de chemins codés en dur.

## 4. Laravel (un de tes projets)
- MVC : routes → contrôleurs → modèles Eloquent → vues/API.
- Migrations = l'historique versionné du schéma ; seeders = données de démo.
- Savoir expliquer **une** route de CareHub de bout en bout (URL → contrôleur → modèle → réponse).

## 5. Docker
- Image = recette figée ; conteneur = instance ; volume = données persistantes.
- `docker compose up` démarre API + base + front en une commande.
- Règle d'or : les secrets vivent dans `.env` (jamais commité), les données dans des volumes nommés.
- Sur disque presque plein : `docker builder prune` / `docker image prune` (régénérables uniquement).

## 6. Sécurité minimale (questions d'entretien fréquentes)
- Isolation multi-tenant (RLS / filtres par organisation) — explique le principe avec Talent Engine.
- Rate limiting anti-abus, anti-virus sur les uploads, URLs signées temporaires.
- Journaliser les accès sensibles, **sans jamais logger de secrets ni de données personnelles**.
