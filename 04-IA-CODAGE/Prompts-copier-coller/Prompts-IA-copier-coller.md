# Prompts IA prêts à copier-coller (programmeurs)

Formulation clé : précise le contexte (langage, version, extrait de code, erreur complète),
demande un **résultat vérifiable**, et impose le format. Remplace les crochets.

## 1) Expliquer et corriger une stack trace
```
Tu es un développeur senior. Voici une erreur complète (ne devine pas le code manquant) :
---
[COLLE LA STACK TRACE ENTIÈRE]
---
Contexte : [langage + version, par ex. Python 3.12 / FastAPI]. Le code concerné :
[COLLE LE FICHIER OU LA FONCTION]
1) Explique la cause en 3 phrases à un débutant.
2) Donne la correction minimale (diff/extraits), sans réécrire tout le fichier.
3) Dis comment vérifier que c'est corrigé (test ou commande).
```

## 2) Refactoriser du code lent ou illisible (sans changer le comportement)
```
Voici une fonction [Python/JS/...]. Objectif : la rendre plus lisible et plus rapide
SANS changer son comportement externe.
1) Liste d'abord les problèmes (complexité, duplication, nommage, requêtes N+1, etc.).
2) Propose la version refactorisée.
3) Liste les tests à exécuter pour prouver l'équivalence.
Code :
[COLLE LE CODE]
```

## 3) Générer une requête SQL complexe (et l'expliquer)
```
Base MySQL, schéma :
[COLLE LE CREATE TABLE]
Écris la requête pour : [DÉCRIS LE BESOIN, ex. "le CA par client sur les 30 derniers jours,
uniquement les clients ayant commandé au moins 3 fois, trié par CA décroissant"].
1) Donne le SQL.
2) Explique chaque clause en 1 ligne (SELECT / FROM / JOIN / WHERE / GROUP BY / HAVING / ORDER BY).
3) Signale les pièges possibles (NULL, jointures, performance) et les index utiles.
```

## 4) Rédiger un README professionnel depuis le code
```
Voici l'arborescence et les fichiers principaux de mon projet :
[COLLE L'ARBORESCENCE + package.json / requirements / la route principale]
Rédige un README.md en français avec :
- titre + 2 phrases de description (problème résolu),
- stack en liste,
- installation (commandes exactes, vérifiées),
- lancement (commandes),
- arborescence commentée,
- limites connues et pistes.
N'invente aucune commande qui ne soit pas justifiée par les fichiers.
```

## 5) Bonus — relire mon code comme un recruteur
```
Relis ce fichier comme un recruteur technique senior.
1) Ce qui est bon (2-3 points précis).
2) Ce qui est fragile ou faux (avec ligne concernée).
3) Les questions que tu poserais en entretien sur CE fichier.
Ne réécris pas le fichier : je veux corriger moi-même.
[COLLE LE FICHIER]
```

## Règles d'or (rappel)
- Toujours vérifier la réponse de l'IA (elle peut inventer une API).
- Réécrire à ta main et tester avant de retenir.
- Aucun secret, aucun `.env`, aucune donnée personnelle dans les prompts.
