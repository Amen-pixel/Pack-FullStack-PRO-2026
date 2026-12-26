# Phase 8 — Leçon 08.1 : déployer une API et un frontend (le vrai monde)

## 🎯 Objectif
À la fin, tu mets en ligne l’API FastAPI de la Phase 5 et un frontend, avec des variables d’environnement, un healthcheck et une vérification réelle par `curl`. Tu sauras expliquer ce qui tourne où, et ce que tu ne dois jamais exposer.

## 🧱 Prérequis
- Phase 5 validée : ton API répond en local et `pytest -q` est vert.
- Un compte Render, Railway, Fly.io ou équivalent **créé par toi** (jamais de secret partagé en chat).
- Git : un dépôt contenant l’API, avec `.gitignore` (`.venv/`, `__pycache__/`, `*.db`, `.env`).

## 📚 Vocabulaire
- **Environnement** : contexte d’exécution (local, test, production).
- **Variable d’environnement** : valeur de configuration injectée au démarrage (URL de base, secret, port).
- **Build** : étape qui transforme ton code en artefact exécutable.
- **Démarrage** : commande qui lance le serveur en production.
- **Healthcheck** : endpoint simple (`/health`) qui prouve que l’app répond.
- **Reverse proxy / TLS** : la plateforme termine le HTTPS et route le trafic vers ton conteneur/processus.

## 👨‍🏫 Explication du professeur

« Ça marche sur mon PC » ne veut rien dire en production. En déploiement, quatre choses changent :

1. **L’ordinateur n’est plus le tien** : fichiers, ports et variables sont différents.
2. **Le port est imposé** par la plateforme (souvent injecté via `$PORT`). Ton code doit l’écouter, pas coder `8000` en dur.
3. **Les secrets vivent dans l’environnement**, jamais dans Git, jamais dans le frontend.
4. **Le processus doit rester en vie** : pas de `uvicorn --reload` en production (rechargement = dev uniquement), pas de base SQLite éphémère pour de vraies données sans volume persistant.

## 💻 Le contrat minimal d’une API déployable

Dans `projet-api-complete/main.py` (Phase 5), vérifie ces trois points avant tout déploiement :

```python
import os

PORT = int(os.environ.get("PORT", "8000"))   # la plateforme impose le port
```

```bash
# Démarrage production (adapter au fournisseur) :
uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}
```

- `GET /health` → `{"status": "ok"}` : c’est ce que la plateforme et `curl` appellent pour vérifier.
- Base de données de démo SQLite : **acceptable pour apprendre**, pas pour des données réelles persistantes. Pour la production, utilise un PostgreSQL hébergé (Neon, Supabase, base du fournisseur) via une URL dans les variables d’environnement.
- `requirements.txt` à jour ; aucun import local `../` fragile.

## 💻 Déploiement type sur un PaaS (Render/Railway/Fly, principes identiques)

1. Pousse le code sur GitHub (branche propre, tests verts).
2. Crée un service « Web Service » connecté au dépôt.
3. Build command :
   ```bash
   pip install -r requirements.txt
   ```
4. Start command :
   ```bash
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
5. Variables d’environnement dans le tableau de bord du fournisseur (jamais dans le chat, jamais dans Git) :
   - `PORT` (souvent auto-fournie, ne la redéfinis pas si la plateforme la fournit)
   - `DATABASE_URL` si tu passes à PostgreSQL
   - toute clé API nécessaire, côté serveur uniquement
6. Déploie, puis vérifie depuis ton terminal :
   ```bash
   curl -i https://TON-APP/health
   curl -s https://TON-APP/produits
   ```

## 💻 Frontend : build statique ou service séparé

Deux cas fréquents :
- **Vite/React buildé** : `npm run build` produit `dist/` ; soit servi par le même service, soit déployé sur un hébergeur statique (GitHub Pages, Netlify, Vercel) avec l’URL de l’API en variable `VITE_API_URL` (publique : ce n’est pas un secret).
- **Next.js** : laisse la plateforme détecter et lancer son serveur ; garde tes variables serveur côté serveur uniquement.

Règle d’or : **une clé secrète ne doit jamais porter le préfixe frontend** (`VITE_`, `NEXT_PUBLIC_`). Tout ce qui est dans le bundle est public.

## 🔍 Vérifier comme un pro (pas seulement « la page s’ouvre »)

```bash
# 1) Santé
curl -i https://TON-APP/health
# 2) Lecture
curl -s https://TON-APP/produits | head -40
# 3) Validation (doit répondre 422)
curl -s -X POST https://TON-APP/produits -H 'Content-Type: application/json' \
  -d '{"nom":"","prix_centimes":-1,"stock":0,"categorie":"Test"}'
# 4) 404 propre
curl -i https://TON-APP/produits/999999
# 5) Logs du fournisseur : aucune stack visible côté utilisateur en production
```

## 🏋️ Exercice sans IA (90 minutes)
1. Déploie l’API Phase 5 sur le fournisseur de ton choix.
2. Prouve les 5 vérifications ci-dessus et colle les statuts obtenus dans ton journal (sans secret).
3. Modifie une variable d’environnement innocente (ex. un nom d’app) et redéploie pour prouver que la config vient bien de l’environnement.

## Pièges classiques
- Coder le port `8000` en dur → la plateforme répond sur un autre port → **502 facile** à diagnostiquer en lisant les logs.
- SQLite sur disque éphémère → données perdues au redémarrage. Volume persistant ou base hébergée.
- `--reload` en production → rechargements intempestifs et processus fragile.
- Mettre la clé API dans le frontend → elle est publique, donc compromise.
- Déployer sans healthcheck → tu ne sais pas si c’est « lent » ou « mort ».

## ✅ Questions de contrôle
1. Pourquoi la plateforme impose-t-elle souvent le port ?
2. À quoi sert `/health` ?
3. Quand SQLite suffit-il, et quand dois-tu passer à PostgreSQL hébergé ?
4. Pourquoi une variable `VITE_...` ne doit-elle jamais contenir un secret ?
5. Quelle commande prouve que ta validation serveur fonctionne en production ?

Réponses : 1) routage/équilibrage du fournisseur ; 2) preuve de vie simple pour la plateforme et pour toi ; 3) démo jetable vs données durables partagées ; 4) elle est embarquée dans le JS public ; 5) le `curl` POST invalide doit répondre `422`.

## 🚪 Porte de validation — 08.1
Ton API répond en HTTPS public sur `/health`, `/produits`, un `422` propre et un `404` propre. Tu expliques build, start, port, variables et persistance. Sans cela, « déployé » n’est qu’un mot.
