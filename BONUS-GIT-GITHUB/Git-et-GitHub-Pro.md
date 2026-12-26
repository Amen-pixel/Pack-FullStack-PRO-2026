# Bonus — Git & GitHub comme en entreprise

## Les commandes quotidiennes (à savoir expliquer)
```bash
git status            # où en suis-je ?
git add -fichier      # préparer les changements
git commit -m "feat: ..."   # enregistrer (message clair, en anglais de préférence)
git log --oneline     # historique lisible
git switch -c feat/ma-fonctionnalite   # branche de travail
git pull / git push   # synchroniser
```

## Le workflow d'équipe (celui de Talent Engine)
- `develop` = branche d'intégration ; `main` = production.
- On ne pousse **jamais** directement sur `develop`/`main` : branche `<type>/<issue>-<slug>` → Pull Request → CI verte → merge.
- Un `TODO.md` mis à jour dans la même PR ; aucun secret, aucun `.env`, aucune donnée réelle dans Git.

## Le `.gitignore` (protection de tes données)
Jamais commiter : `.env`, bases (`.db`), vidéos/captures, modèles (`.pt/.onnx`), `node_modules/`, `.next/`, `__pycache__/`.

## En entretien, on te demandera
- « Ta stratégie de branches ? » → Git Flow adapté (develop + PR).
- « Un conflit de merge ? » → `git merge`/`rebase`, résoudre fichier par fichier, re-tester.
- « Comment annuler un commit merged ? » → `git revert` (jamais réécrire l'historique partagé).

## TP du module
- [ ] Créer une branche, un commit propre, une PR avec description complète.
- [ ] Provoquer et résoudre un conflit volontairement.
- [ ] Relire ton `.gitignore` : aucun secret ni fichier lourd ne peut partir.
