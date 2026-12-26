# Lis-moi d’abord — le contrat du professeur

Bienvenue. Je vais t’apprendre comme un vrai professeur, pas comme un générateur de résumés.

## La vérité que personne ne te vend assez clairement

**Aucun pack, aucune vidéo, aucun professeur ne transforme un non-développeur en développeur complet par la seule lecture.**

Un développeur complet ne veut d’ailleurs pas dire « quelqu’un qui connaît tout ». Ça veut dire quelqu’un qui est capable de :

1. partir d’un besoin en français ;
2. le découper en étapes de calcul ;
3. écrire du code qu’il comprend ligne par ligne ;
4. lancer et tester son application ;
5. lire une erreur et la corriger seul ;
6. expliquer son architecture à un recruteur ;
7. recommencer le lendemain sans regarder la correction.

C’est exactement l’objectif du parcours linéaire de ce dossier. Si tu lis simplement, tu n’y arriveras pas. Si tu fais chaque étape dans l’ordre, que tu tapes tout le code, que tu casses, que tu répares, puis que tu refais de mémoire, alors oui : ce parcours est construit pour te rendre autonome sur des applications web et mobiles de niveau junior à intermédiaire.

## Le contrat entre toi et moi

### Ce que je te donne
- Un ordre unique, sans sauts incompréhensibles.
- Des définitions simples avant chaque notion.
- Du code complet que tu peux exécuter.
- Des commentaires qui expliquent **pourquoi**, pas seulement **quoi**.
- Des exercices avant les corrections.
- Des portes de validation : tu ne passes pas à la suite tant que l’étape précédente n’est pas comprise.

### Ce que tu dois faire
- Taper le code à la main. Ne copie-colle pas avant d’avoir essayé.
- Lire les erreurs en entier avant de demander de l’aide.
- Te chronométrer sur les exercices.
- Expliquer à voix haute après chaque leçon.
- Refaire les exercices importants le lendemain, sans regarder.

### Ce qui est interdit pendant l’apprentissage
- Demander à une IA « génère-moi la solution » avant 30 minutes d’essai réel.
- Copier une correction sans comprendre chaque ligne.
- Sauter les Phases 0 et 1 parce que tu as déjà utilisé des outils : ce sont elles qui te rendront autonome.

## Comment se déroule chaque leçon

Chaque leçon suit toujours la même structure :

1. **🎯 Objectif** — ce que tu sauras faire à la fin.
2. **🧱 Prérequis** — ce que tu dois déjà savoir.
3. **📚 Vocabulaire** — les mots nouveaux, définis simplement.
4. **👨‍🏫 Explication du professeur** — le concept avant le code.
5. **💻 Code commenté** — à taper et exécuter.
6. **🔍 Lecture guidée** — je te fais relire le code morceau par morceau.
7. **✏️ À toi** — petite modification immédiate.
8. **🏋️ Exercice sans IA** — chronométré.
9. **✅ Questions de contrôle** — réponses juste après, mais seulement après avoir répondu à voix haute.
10. **🚪 Porte de validation** — conditions pour passer à la suite.

## Ce que « comprendre le code » veut vraiment dire

Tu comprends une ligne si tu peux répondre à quatre questions :

1. Que fait cette ligne ?
2. Pourquoi est-elle écrite comme ça ?
3. Que se passe-t-il si je la supprime ou si je la change ?
4. Que se passe-t-il si les données sont vides, fausses ou en erreur ?

Exemple :
```python
if montant <= 0:
    raise ValueError("Montant invalide")
```
- **Quoi ?** On refuse les montants négatifs ou nuls.
- **Pourquoi ?** Sinon, un dépôt négatif devient un retrait déguisé.
- **Si je supprime ?** Le solde peut devenir incohérent.
- **Si les données sont mauvaises ?** L’erreur est explicite plutôt qu’un bug silencieux plus tard.

## Le temps honnête

Avec 1 à 2 heures par jour, compte environ **10 à 14 semaines** pour traverser tout le parcours en vérifiant chaque porte. Plus vite n’est pas mieux : la vitesse sans compréhension crée exactement la dépendance à l’IA que tu veux éviter.

Commence maintenant par `01-Parcours-linearise-par-phases.md`, puis Phase 0.
