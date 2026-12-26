# Phase 9 — Leçon 09.2 : sécurité web essentielle (ce qu’un recruteur testera)

## 🎯 Objectif
Comprendre les failles les plus courantes et les parades concrètes utilisées dans tes projets.

## 1. Injection SQL
Faux :
```python
requete = f"SELECT * FROM users WHERE email = '{email}'"
```
Si `email` contient `'` ou une clause forgée, l’attaquant contrôle la requête.
Vrai : requêtes paramétrées.
```python
con.execute("SELECT * FROM users WHERE email = ?", (email,))
```
Le pilote envoie la structure et les données séparément. Retiens-le comme une règle non négociable.

## 2. XSS (cross-site scripting)
Ne jamais insérer de données utilisateur dans le DOM avec `innerHTML`. Toujours `textContent` ou un framework qui échappe par défaut (React échappe les interpolations). Un script injecté peut voler une session.

## 3. Authentification et autorisation
- Authentification = prouver qui tu es. Autorisation = prouver ce que tu as le droit de faire.
- Mots de passe toujours hachés (argon2/bcrypt selon l’écosystème), jamais stockés en clair.
- HTTPS obligatoire dès qu’il y a un token ou un mot de passe.
- Messages d’erreur de connexion génériques.
- Cookies de session : `HttpOnly`, `Secure`, `SameSite` quand le modèle le permet.

## 4. CORS
CORS est un mécanisme du navigateur : le serveur déclare les origines autorisées. Ce n’est pas une authentification. En production, n’autorise pas `*` avec des identifiants sensibles. En développement, autorise précisément ton frontend local.

## 5. Validation et moindre privilège
- Valide tout ce qui entre : types, plages, longueurs, formats.
- Principe du moindre privilège : un rôle ne reçoit que les accès nécessaires.
- Uploads : taille maximale, types réels vérifiés (pas seulement l’extension), antivirus/scan selon le contexte, stockage hors web-root si possible, noms de fichiers générés côté serveur.
- Rate limiting sur les endpoints sensibles (login, recherche, ouverture de fiches).

## 6. Secrets et journaux
- `.env` local, `.gitignore` dessus, `.env.example` sans vraies valeurs.
- Si un secret est commité : rotation immédiate, car il reste dans l’historique Git.
- Logs : jamais de mots de passe, tokens, cartes bancaires ou données personnelles inutiles.

## Questions de contrôle
1. Pourquoi une requête paramétrée protège-t-elle contre l’injection SQL ?
2. Pourquoi `textContent` est-il plus sûr que `innerHTML` ?
3. Quelle est la différence entre 401 et 403 ?
4. Pourquoi ne met-on jamais un secret dans le frontend ?
5. Que fais-tu si un token est commité sur GitHub ?

Réponses : 1) structure et données séparées ; 2) il n’interprète pas le HTML ; 3) non authentifié vs non autorisé ; 4) tout le monde peut le lire ; 5) révoquer/rotater immédiatement et purger selon la procédure du dépôt.

## 🚪 Porte de validation
Tu sais expliquer ces cinq parades avec un exemple de code de ce pack. Sans cela, tu n’es pas prêt pour un poste backend.
