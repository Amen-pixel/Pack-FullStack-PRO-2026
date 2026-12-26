# Guide de démarrage — Pack Full-Stack PRO 2026

Bienvenue. Tu as déjà construit de vraies applications (BudgetWise, CareHub, ScanTrack,
MentorLink, Talent Engine, Vidéo-Verbalisation). Ce pack sert à **comprendre et défendre**
ce que tu as construit, et à retrouver ton autonomie de code.

## Ce qu'il faut installer (une seule fois)

| Outil | Sert à | Vérification |
|---|---|---|
| Git | versionner ton code | `git --version` |
| Python 3.12 | backend, scripts, IA | `python3 --version` |
| Node.js 22 | React/Next/TypeScript | `node --version` |
| Docker | lancer des bases et services | `docker --version` |
| VS Code (`code`) | éditeur | — |
| Tesseract | OCR plaques (Vidéo-Verbalisation) | `tesseract --version` |

## La méthode « 30-45-10 » (anti-dépendance IA)

Pour chaque exercice :
1. **30 min seul** : lis l'erreur, cherche dans la doc officielle (MDN, React docs, Laravel docs), affiche le code.
2. **45 min pour produire** : écris ton code, teste-le, note ce qui bloque.
3. **10 min d'IA maximum** : demande un *indice* (pas la solution complète), relis, réécris à ta main.
4. **Refaire de mémoire le lendemain** : c'est là que la compétence se fixe.

## Le test de Feynman (le plus important)

Après chaque TP, explique à voix haute, sans regarder : *quoi ? pourquoi ? quelles alternatives ?*
Si tu bloques sur une phrase, c'est exactement le point à retravailler. En entretien, le recruteur
teste exactement ça.

## Plan 90 jours (rythme réaliste, 1–2 h/jour)

| Semaine | Module | Livrable prouvant l'autonomie |
|---|---|---|
| 1 | Démarrage + Git | Un dépôt propre, historique de commits lisible |
| 2 | HTML/CSS | Une landing responsive recodée sans IA |
| 3 | JavaScript | BudgetWise reconstruit à la main (localStorage) |
| 4 | React + TypeScript | Un composant + un test Vitest écrits seul |
| 5 | SQL | Schéma + 20 requêtes sur CareHub/MentorLink |
| 6 | API REST (Python/FastAPI) | CRUD complet + tests |
| 7 | Laravel | Un endpoint + migration + seed relus et expliqués |
| 8 | Docker | Lancer l'API + la base en une commande |
| 9 | Flutter | Un écran qui consomme ton API |
| 10 | IA maîtrisée | Comparer 3 réponses IA, détecter l'erreur |
| 11 | E-commerce | Une boutique démo fonctionnelle |
| 12 | Entretiens | Fiches projets récitées + simulation orale |

## Journal d'erreurs (à tenir)

Pour chaque bug : **message d'erreur exact → cause → correction → leçon**.
Exemple : `Cannot read properties of undefined (reading 'id')` → j'accédais à un objet non chargé
→ j'ai ajouté un état de chargement → toujours vérifier les données avant l'affichage.

## Gestion de l'espace disque (important sur ton PC)

- Supprime régulièrement : `.next/`, `__pycache__/`, caches pip/npm/Docker (`docker builder prune`).
- Ne committe jamais : vidéos, `.env`, bases `.db`, modèles `.pt/.onnx` (déjà dans `.gitignore`).
- Les gros modèles/jeux de données restent en local, jamais sur GitHub.
