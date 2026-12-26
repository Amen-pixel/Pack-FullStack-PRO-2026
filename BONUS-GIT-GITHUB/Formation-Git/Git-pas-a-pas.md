# Git & GitHub pas à pas — du premier commit à la Pull Request professionnelle

## 1. Installer et configurer (une fois)
```bash
git --version
git config --global user.name "Amen QUENUM"
git config --global user.email "ton@email-public-pro"
```
> Utilise un e-mail que tu assumes publiquement sur tes commits — jamais un e-mail personnel sensible si tu ne le veux pas.

## 2. Créer un dépôt et premier commit
```bash
mkdir mon-projet && cd mon-projet
git init                       # crée le dépôt local (.git/)
echo "# Mon projet" > README.md
git status                     # que voit Git ? (fichier non suivi)
git add README.md              # préparer (staging)
git commit -m "docs: README initial"   # enregistrer
git log --oneline              # vérifier l'historique
```

## 3. Protéger avant de pousser (le .gitignore)
Crée `.gitignore` AVANT le premier push de code réel :
```
.env
node_modules/
.next/
__pycache__/
*.pyc
*.db
*.mp4
dist/
.venv/
```
Règle absolue : un secret commité reste dans l'historique même après suppression — il faut **rotation immédiate** du secret. En entretien, cite cette leçon (vécue sur MentorLink).

## 4. Branches et travail quotidien
```bash
git switch -c feat/42-recherche-produits   # branche de fonctionnalité (depuis develop à jour)
# … code, tests verts …
git add -A && git commit -m "feat(produits): recherche par nom avec pagination"
git push -u origin feat/42-recherche-produits
```
Convention de nommage (celle de ton équipe Talent Engine) : `<type>/<issue>-<slug>`, PR vers `develop` uniquement.

## 5. Pull Request (le rituel complet)
1. **Titre clair** au présent : « feat(web): ajouter la recherche produits ».
2. **Description** avec le patron du dépôt : issue fermée, résumé en anglais simple, critères d'acceptation cochés, preuves (commandes + résultats réels), risques.
3. **CI verte** vérifiée (lint + tests + build) AVANT de demander la revue.
4. Revue → corrections → nouveau push sur la même branche → merge squash → suppression de la branche.
5. Sur `develop`/`main` partagées : **jamais** de force-push, jamais de réécriture d'historique. Pour annuler un merge : `git revert <sha>` (nouveau commit inverse, propre).

## 6. Résoudre un conflit (methode sûre)
```bash
git merge origin/develop   # ou git pull selon le contexte
git status                 # fichiers UU = en conflit
# Ouvre chaque fichier : <<<<<<< ======= >>>>>>> → choisis/fusionne, supprime les marqueurs
git add fichier-resolu
git commit                 # termine le merge
# PUIS re-teste tout avant de pousser. Un conflit résolu n'est pas un conflit testé.
```

## 7. Récupérer sans casser (fetch vs pull)
- `git fetch` : télécharge sans toucher à ta branche (lisible, sûr) — à faire avant de committer du gros travail.
- `git pull` : fetch + merge immédiat. Utile au quotidien, à éviter quand tu as des modifs non commitées importantes.

## Exercice guidé (60 min)
1. Crée un dépôt, `.gitignore`, 2 commits propres (structure puis première fonctionnalité).
2. Branche `feat/1-accueil`, commit, push, PR vers `main` avec description complète.
3. Simule un conflit : modifie la même ligne sur une autre branche, fusionne, résous, teste.
Critère : tu racontes fetch/pull/merge/revert sans regarder cet aide-mémoire.
