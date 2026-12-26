# Docker — Leçon 01 : de zéro à `docker compose up` (API + base)

## Objectif
Lancer ton API Laravel + MySQL en une commande, comprendre chaque ligne du `Dockerfile` et du `docker-compose.yml`, et déboguer sans panique.

## 1. Installer (une fois)
```bash
docker --version            # moteur
docker compose version      # générateur de services (plugin moderne, sans tiret)
docker run --rm hello-world # test : doit afficher un message de succès
```
Sur Linux : Docker Engine. Sur Windows : Docker Desktop (WSL2). Si la commande `docker` est inconnue : relis l'installation, ne bricole pas le code.

## 2. Les concepts en 30 secondes
- **Image** = recette immuable (code + dépendances figés). **Conteneur** = instance en cours d'exécution.
- **Volume** = disque persistant : les données survivent à l'arrêt du conteneur. **Ne supprime jamais un volume nommé sans savoir ce qu'il contient.**
- **Réseau Compose** : les services se parlent par leur **nom de service** (`db:3306`), pas par `localhost` depuis l'intérieur d'un conteneur (localhost = le conteneur lui-même : piège n°1).

## 3. Le Dockerfile (lu ligne par ligne — voir `../Dockerfile`)
1. `FROM php:8.2-cli` : base épinglée (pas `latest` : reproductibilité).
2. Extensions PHP (`pdo_mysql`) : sans elles, la connexion MySQL échoue.
3. Composer copié depuis l'image officielle.
4. **Dépendances AVANT le code source** : `COPY composer.json composer.lock` + `composer install`, PUIS `COPY . .`
   → si seul le code change, la grosse layer dépendances est réutilisée (cache de build). C'est LE réflexe performance.
5. `CMD` : un seul processus principal (`php artisan serve …`).

## 4. Le docker-compose.yml (voir `../docker-compose.yml`)
- `api` : build local, port `8000:8000`, variables d'environnement (secrets via `.env`, jamais en dur).
- `db` : `mysql:8.0`, volume nommé `db_data`, **healthcheck** `mysqladmin ping` : l'API attend que la base réponde (`depends_on: condition: service_healthy`) au lieu d'échouer au démarrage.
- `volumes: db_data:` : déclaré une fois, réutilisé.

## 5. Lancer, vérifier, arrêter
```bash
cp .env.example .env        # remplis DB_PASSWORD et DB_ROOT_PASSWORD (secrets locaux uniquement)
docker compose up --build   # build + démarrage (premier build = long : normal)
docker compose ps           # api et db doivent être "running" (+ healthy pour db)
curl -s http://127.0.0.1:8000/api/health
docker compose logs -f api  # logs en direct (Ctrl+C quitte les logs, pas les conteneurs)
docker compose down         # arrête (GARDE les volumes/données)
docker compose down -v      # arrête ET efface les volumes — DESTRUCTIF pour les données
```

## 6. Déboguer (méthode, pas de panique)
```bash
docker compose ps                          # un service est-il arrêté ? (colonne STATUS)
docker compose logs db                     # la base démarre-t-elle ? (mot de passe, volume corrompu…)
docker compose exec api bash               # shell dans le conteneur : php -v, ls, cat .env
docker compose exec db mysql -u root -p    # SQL direct dans la base
docker system df                           # espace (images, volumes, build cache)
```

## 7. Piège vécu à connaître (disque plein)
Un build peut échouer avec une apparente « erreur réseau » (timeout pip) alors que la vraie cause est un disque saturé.
Avant de déboguer le réseau : `df -h /`, puis libère **du régénérable uniquement** :
```bash
docker builder prune -f   # cache de build (régénérable)
docker image prune -f     # images pendantes (jamais les volumes nommés !)
rm -rf <projet>/.next ~/.cache/pip
```
Ce qui ne se supprime JAMAIS à la légère : volumes nommés (`db_data`, `*_pgdata`, `portainer_data`), fichiers perso, dépôts.

## Exercice (60 min, sans IA)
1. Monte le compose API+MySQL fourni, vérifie `/api/health`.
2. Modifie une ligne de code PHP : vérifie que le changement est pris en compte (volume monté en dev) OU reconstruis (`--build`) selon le mode.
3. Arrête avec `down`, relance : les données sont toujours là (volume). Explique pourquoi.
Critère : tu sais réciter les 3 couches (image/conteneur/volume) avec ton exemple.
