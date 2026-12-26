# Phase 8 — Leçon 08.2 : portfolio GitHub qui prouve (pas qui décore)

## 🎯 Objectif
Transformer tes dépôts en preuves lisibles en 2 minutes par un recruteur pressé.

## 👨‍🏫 Explication du professeur

Un recruteur n’a pas le temps de deviner. Pour chaque projet phare, son œil cherche dans cet ordre :

1. **README en 30 secondes** : problème, stack, démarrage en une commande, démo/lien si public.
2. **Structure visible** : `src/`, tests présents, CI verte si possible.
3. **Preuves** : captures ou démo fonctionnelle, tests qui passent, historique de commits lisible.
4. **Limites honnêtes** : ce qui est prototype, ce qui est réel — l’honnêteté crée la confiance.

Un dépôt sans README, avec `.next/`, `node_modules/` ou une base `.db` commités, dit l’inverse de « développeur propre », même si le code est bon.

## 💻 Le README modèle (à appliquer à AcademyShop puis à tes vrais projets)

```markdown
# Nom du projet — une phrase sur le problème résolu

## Démo
- En ligne : <url> (si public)
- Vidéo/captures : docs/

## Stack
- Frontend : …
- Backend/API : …
- Base : …
- Tests/CI : …

## Démarrer en local
```bash
# commandes exactes, copiées-collées sans adaptation
```

## Architecture
<3–5 lignes : couches, flux principal, choix important>

## Limites connues
- … (honnête, précis)

## Ce que j’ai appris
- …
```

## 💻 Checklist dépôt professionnel
- [ ] `.gitignore` couvre `.env`, dépendances, builds, caches, bases, médias lourds.
- [ ] Aucun secret dans l’historique (en cas de doute : rotation, pas seulement suppression du fichier actuel).
- [ ] Branches courtes `<type>/<issue>-<slug>`, PR vers la branche d’intégration, CI verte avant merge.
- [ ] Topics GitHub pertinents (`react`, `laravel`, `flutter`, `fastapi`, `docker`…) — pas de spam.
- [ ] Descriptions de dépôts courtes et factuelles.
- [ ] Au moins un projet avec démo publique fonctionnelle (API `/health` + frontend).

## 💻 Profil GitHub (page racine optionnelle)
Si tu crées le dépôt spécial `Amen-pixel/Amen-pixel`, mets-y :
- ta spécialité en une phrase ;
- 3 projets phares avec liens démo ;
- tes technologies (pas 40 badges : la crédibilité prime sur la quantité).

## 🏋️ Exercice (60 minutes)
1. Réécris le README d’AcademyShop selon le modèle ci-dessus.
2. Passe ton `.gitignore` au peigne fin et vérifie `git status` : aucun artefact ne doit être proposé au commit.
3. Ajoute topics + description sur tes dépôts phares publics.
4. Fais relire la page par quelqu’un d’autre (ou à voix haute) : en 30 secondes, comprend-on ce que tu construis ?

## ✅ Questions de contrôle
1. Que cherche un recruteur dans les 30 premières secondes d’un dépôt ?
2. Pourquoi un `.env` commité reste-t-il dangereux même après suppression ?
3. Que doit contenir la section « Démarrer en local » ?
4. Pourquoi documenter les limites est-il une force ?
5. Quelle est la différence entre un portfolio décoratif et un portfolio preuve ?

Réponses : 1) problème → stack → démarrage → démo ; 2) il reste dans l’historique Git ; 3) les commandes exactes qui marchent chez un tiers ; 4) ça prouve le discernement ; 5) la preuve est vérifiable (tests, démo, historique propre).

## 🚪 Porte de validation — 08.2
Un inconnu peut cloner ton projet capstone, le lancer avec ton README et comprendre ton architecture en 5 minutes. C’est ce niveau qu’un recruteur appelle « professionnel » pour un junior.
