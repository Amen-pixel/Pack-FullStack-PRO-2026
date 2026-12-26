# Bonus 1 — Aide-mémoire Git & Agile (Scrum / Kanban)

## Commandes Git essentielles (init → push)
```bash
git init                              # créer un dépôt local
git status                            # état (modifiés, ajoutés, non suivis)
git add fichier.py                    # préparer (index/staging)
git commit -m "feat: ajouter le CRUD produits"   # enregistrer
git log --oneline -10                 # historique court
git branch                            # branches locales
git switch -c feat/12-catalogue-produits   # nouvelle branche depuis la principale
git switch develop                    # revenir à develop
git merge feat/12-catalogue-produits  # fusionner dans la branche courante
git pull                              # récupérer + fusionner le distant
git push                              # envoyer
git fetch                             # récupérer sans fusionner (voir avant de toucher)
```

## Résolution de conflits (méthode sûre)
1. `git status` : lis les fichiers en conflit (`UU`).
2. Ouvre chaque fichier : marqueurs `<<<<<<<`, `=======`, `>>>>>>>`.
3. Choisis le bon contenu (le tien, le leur, ou les deux fusionnés proprement), supprime les marqueurs.
4. `git add fichier` puis `git commit` (ou `git merge --continue`).
5. **Re-teste** avant de pousser. Sur du code déjà partagé/mergé : `git revert <sha>` plutôt que réécrire l'historique.

## Convention de commits (lisible par un humain)
```
feat: nouvelle fonctionnalité      fix: correction de bug
docs: documentation               test: tests
refactor: restructuration         chore: outillage
```
Ex. : `feat(api): ajouter la pagination des produits` — impératif, court, expliqué dans le corps si besoin.

## Kanban / Scrum (modelo simple, applicable dès demain)
| À faire | En cours | En revue | Terminé |
|---|---|---|---|
| (tâche la plus importante en haut) | 1 seule tâche à la fois | Tests + relecture | Preuve : lien PR / démo |

- **Daily (10 min)** : fait hier / en cours / blocage.
- **Sprint (1–2 sem.)** : objectif unique mesurable.
- **Rétrospective** : 1 chose à garder, 1 à arrêter, 1 à commencer.
Outils : Trello ou Notion — l'outil compte moins que la discipline.

## Checklist de revue de code (à utiliser en PR)
- [ ] Le code fait ce que la description annonce (périmètre respecté).
- [ ] Tests pertinents ajoutés/mis à jour et verts en CI.
- [ ] Aucun secret, aucune donnée réelle, aucun fichier lourd (`.env`, `node_modules`, `.db`…).
- [ ] Nommage clair ; pas de code mort commenté « au cas où ».
- [ ] Erreurs gérées côté serveur ; messages utilisateur clairs côté front.
- [ ] `TODO.md` / documentation mis à jour si le comportement change.
