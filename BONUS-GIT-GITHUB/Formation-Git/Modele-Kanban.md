# Modèle Kanban / Scrum — tableau prêt à copier (Trello / Notion / GitHub Projects)

## Le tableau (4 colonnes suffisent)
| À faire | En cours | En revue | Terminé |
|---|---|---|---|
| Tâche la plus importante EN HAUT | **1 seule tâche à la fois** | Tests + revue effectués | Preuve jointe (PR, démo, lien) |

## Règles du jeu
- **WIP limit** : « En cours » ne dépasse jamais le nombre de personnes (solo = 1). Finir avant de commencer.
- Chaque carte = **verbe + résultat mesurable** (« Ajouter la recherche produits + test », pas « travailler sur la recherche »).
- « Terminé » exige une **preuve** : PR mergée, test vert, capture, lien démo. Sans preuve, la carte reste en « En revue ».

## Rituels (version solo réaliste)
- **Démarrage de journée (5 min)** : déplacer aujourd'hui dans « En cours », relire la carte du haut.
- **Fin de journée (5 min)** : mise à jour de l'avancement de la carte en cours + journal d'erreurs si blocage.
- **Hebdo (30 min)** : rétrospective écrite — 1 chose à garder, 1 à arrêter, 1 à commencer.

## Gabarit de carte (à copier dans Trello/Notion)
```
[Titre — verbe + résultat]
Objectif :
Critères d'acceptation :
- [ ] …
- [ ] Tests verts
- [ ] Documentation mise à jour
Liens : PR #__ · Leçon du pack : __ · Fiche projet : __
Notes / blocages :
```

## Exemple rempli (pour AcademyShop)
```
[Ajouter la recherche produits + test]
Objectif : filtrer le catalogue React par nom en < 100 ms côté client.
Critères :
- [ ] Champ de recherche lié à l'état (calcul dérivé, pas de state supplémentaire)
- [ ] Test Vitest : « taper "souris" n'affiche que la souris »
- [ ] État vide géré (« Aucun produit… Élargissez la recherche »)
Liens : PR #14 · Leçon React 01 · Fiche Talent Engine (recherche expliquée)
Blocage : aucun
```

## Lien avec ton quotidien d'équipe
C'est exactement la discipline de ton `TODO.md` Talent Engine (tranches cochées au fur et à mesure, PR liées) : le Kanban n'est que sa version visuelle. En entretien, montre ce parallèle.
