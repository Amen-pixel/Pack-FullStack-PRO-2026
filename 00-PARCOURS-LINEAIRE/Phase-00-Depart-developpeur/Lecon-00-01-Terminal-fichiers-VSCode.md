# Phase 0 — Leçon 00.1 : Terminal, fichiers et VS Code

## 🎯 Objectif
À la fin, tu sais créer un dossier de projet, y créer un fichier, l’ouvrir dans VS Code, le modifier, puis vérifier le résultat dans le terminal et dans le navigateur.

## 🧱 Prérequis
Aucun. C’est la toute première leçon. Tu dois seulement savoir ouvrir un terminal sur ton ordinateur.

## 📚 Vocabulaire (à apprendre avant le code)
- **Terminal** : fenêtre où tu envoies des ordres texte. Exemple : taper `pwd` puis Entrée.
- **Fichier** : un document qui contient du texte ou des données.
- **Dossier** : un classeur qui contient des fichiers.
- **Chemin absolu** : adresse complète, par exemple `/home/quenum-amen/projets/test.txt`.
- **Chemin relatif** : adresse courte depuis ton dossier actuel, par exemple `test.txt` ou `src/main.py`.
- **Répertoire courant** : le dossier dans lequel le terminal se trouve en ce moment.

## 👨‍🏫 Explication du professeur

Un développeur ne passe pas sa journée à cliquer dans des fenêtres. Il organise des fichiers, lance des programmes, lit des messages et corrige des erreurs. Le terminal est son poste de pilotage.

Quand tu tapes une commande, trois choses se produisent :
1. le terminal lit ta commande ;
2. le système exécute le programme demandé ;
3. le programme affiche un résultat ou une erreur.

VS Code sert à écrire le code. Le terminal sert à lancer les programmes et à voir leurs messages. Le navigateur sert à voir le résultat web. Ces trois outils se complètent.

## 💻 Pratique guidée (tape chaque commande, une par une)

### Étape 1 — Voir où tu es
```bash
pwd
```
- `pwd` signifie *print working directory*.
- Le terminal affiche ton dossier actuel. Note-le : c’est ta position de départ.

### Étape 2 — Lister les fichiers présents
```bash
ls
```
- `ls` affiche les fichiers et dossiers du répertoire courant.
- Tu dois voir au moins quelque chose ou un dossier vide selon ton emplacement. Ce n’est pas grave.

### Étape 3 — Créer un dossier de projet
```bash
mkdir -p ~/projets/mon-premier-projet
cd ~/projets/mon-premier-projet
pwd
ls
```
- `mkdir -p` crée les dossiers nécessaires, même s’ils n’existent pas.
- `cd` change de dossier.
- Après `cd`, `pwd` doit afficher `/home/quenum-amen/projets/mon-premier-projet` ou le chemin équivalent sur ta machine.

### Étape 4 — Créer et regarder un fichier
```bash
printf '<h1>Bonjour, je suis développeur</h1>\n<p>Mon premier fichier web.</p>\n' > index.html
cat index.html
```
- `>` envoie le résultat dans le fichier.
- `cat` affiche le contenu du fichier dans le terminal.

### Étape 5 — Ouvrir dans VS Code et dans le navigateur
```bash
code .
code index.html
xdg-open index.html
```
Sur macOS, remplace `xdg-open` par `open`. Sur Windows, ouvre le fichier depuis l’Explorateur ou tape :
```powershell
start index.html
```

## 🔍 Lecture guidée
- `mkdir -p` : crée des dossiers parents si besoin.
- `cd dossier` : entre dans un dossier.
- `../` : remonte d’un niveau.
- `./index.html` : le fichier `index.html` dans le dossier courant.
- `~/` : ton dossier personnel sur Linux/macOS.

Erreurs fréquentes :
- `No such file or directory` = le chemin n’existe pas ou tu n’es pas dans le bon dossier.
- `Permission denied` = tu n’as pas le droit d’écrire à cet endroit.
- Commande qui ne fait « rien » = elle a réussi sans message ; plusieurs commandes Linux sont silencieuses quand tout va bien.

## ✏️ À toi (10 minutes, sans regarder la correction)
Crée un dossier `~/projets/exercice-terminal`, puis deux fichiers :
- `README.txt` contenant ton nom et ton objectif ;
- `page.html` contenant un titre et un paragraphe.

## 🏋️ Exercice sans IA (20 minutes)
1. Crée `~/projets/portfolio-debutant/` avec `index.html` et `style.css` (même vide pour l’instant).
2. Ouvre le dossier complet dans VS Code avec `code .`.
3. Écris dans `index.html` : ton nom en `<h1>`, une phrase sur ton objectif, puis ton premier projet.
4. Ouvre la page dans le navigateur.

## ✅ Questions de contrôle
1. Que signifie `pwd` ?
2. Quelle commande permet de créer un dossier plusieurs niveaux d’un coup ?
3. Quelle est la différence entre `ls` et `cat` ?
4. Que signifie `No such file or directory` ?
5. Pourquoi utilise-t-on `./` devant un fichier local ?

Réponses : 1) afficher le dossier courant ; 2) `mkdir -p` ; 3) `ls` liste, `cat` affiche le contenu ; 4) le chemin demandé n’existe pas ; 5) pour indiquer explicitement le dossier courant lorsqu’un chemin commence par un nom de programme ou de fichier ambigu.

## 🚪 Porte de validation — Phase 0.1
Tu peux passer à la leçon 00.2 seulement si tu sais, sans aide :
- afficher ton dossier courant ;
- créer un dossier et y entrer ;
- créer un fichier texte et l’afficher ;
- ouvrir le dossier dans VS Code et le fichier dans le navigateur ;
- expliquer une erreur de chemin.

Si ce n’est pas le cas, refais la pratique guidée. Il n’y a aucune honte : c’est la fondation de tout le reste.
