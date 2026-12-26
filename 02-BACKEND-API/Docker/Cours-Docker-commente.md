# Conteneurisation — Docker propre, de l'installation au débogage

## Concepts (30 secondes)
- **Image** = recette immuable (ex. `php:8.2-apache`). **Conteneur** = instance en cours.
- **Volume** = disque persistant (les données survivent aux redémarrages du conteneur).
- **docker-compose** = décrire plusieurs conteneurs (app + base + …) dans un seul fichier.

## Installation
- **Linux** : Docker Engine + plugin Compose (`docker compose version` doit répondre).
- **Windows** : Docker Desktop (WSL2 recommandé).
- Vérification : `docker run --rm hello-world`.

## Dockerfile propre (principes)
1. Base **légère et épinglée** (`php:8.2-cli` plutôt que `latest`).
2. Dépendances **avant** le code source : la layer Composer/npm ne se réinstalle que si les dépendances changent.
3. Un seul processus principal (`CMD`), pas de `sleep infinity` en production.
4. Utilisateur non-root quand c'est possible.

## docker-compose.yml (voir le fichier de ce dossier)
- `build:` construit l'image locale ; `ports:` expose `8000:8000` (hôte:conteneur).
- `environment:` lit les secrets depuis `.env` — **jamais** de mot de passe commité.
- `volumes:` base de données persistante (`db_data:/var/lib/mysql`).
- `healthcheck:` attend que la base réponde avant de démarrer l'app.

## Commandes essentielles de débogage
```bash
docker compose ps            # états des conteneurs
docker compose logs -f api   # logs en direct (Ctrl+C pour quitter)
docker compose exec api bash # ouvrir un shell dans le conteneur
docker compose down          # arrêter (garde les volumes)
docker compose down -v       # arrêter ET effacer les volumes (données perdues !)
docker system df             # espace occupé
docker builder prune -f      # libérer le cache de build (régénérable)
docker image prune -f        # supprimer les images pendantes (jamais les volumes nommés)
```

## Piège vécu (à retenir)
Sur un disque presque plein, un build PyTorch échoue en *timeout réseau* alors que la vraie cause
est l'espace. Avant de déboguer le réseau : `df -h /` et libère du **régénérable uniquement**
(caches, build cache, `.next`, images mortes) — jamais les volumes nommés ni les fichiers perso.
