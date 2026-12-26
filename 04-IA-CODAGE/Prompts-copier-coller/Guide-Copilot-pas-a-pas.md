# GitHub Copilot dans VS Code — guide pas à pas (installation → usages propres → pièges)

## 1. Installer (5 min, une seule fois)
1. Ouvre VS Code → Extensions (`Ctrl+Shift+X`) → installe **GitHub Copilot** et **GitHub Copilot Chat**.
2. Clique l'icône Copilot → connexion GitHub (abonnement requis) → suis l'autorisation dans le navigateur.
3. Vérifie : l'icône apparaît dans la barre latérale ; ouvre un fichier `.py`, écris un commentaire, regarde si une suggestion fantôme (texte grisé) apparaît.

## 2. Accepter / rejeter (les gestes quotidiens)
| Action | Raccourci |
|---|---|
| Accepter toute la suggestion | `Tab` |
| Accepter le mot suivant | `Ctrl+→` |
| Rejeter | `Échap` |
| Ouvrir le chat | `Ctrl+I` |
| Prochaine suggestion | `Alt+]` / Précédente `Alt+[` |

## 3. Écrire des commentaires qui génèrent du bon code
Copilot prédit : plus ton contexte est clair, meilleure est la proposition. Le pattern qui marche :
```python
# Calcule la médiane des vitesses plausibles récentes.
# Entrée : liste de vitesses (float). Sortie : médiane (float) ou None si moins de 2 mesures.
def vitesse_retenue(mesures):
    ...
```
Nom explicite + entrées/sorties + cas limites dans le commentaire = code propre du premier coup. C'est AUSSI ce qu'un recruteur attend de ton code lu humainement : double bénéfice.

## 4. Générer des tests (puis le relire — obligatoire)
Dans Copilot Chat : *« Génère des tests pytest pour cette fonction : cas nominal, liste vide, valeurs None. »*
Ensuite : **lis chaque assertion**, exécute (`pytest`), corrige celles qui verrouillent un mauvais comportement.
Un test généré non relu est un test qui ment — et en entretien, on te demandera de défendre chaque assertion.

## 5. Ce que Copilot fait bien / fait mal
- Bien : boilerplate répétitif, tests d'eanchaînement, conversions de syntaxe, « comment on fait X en langage Y » encadré.
- Mal : APIs inventées (hallucinations), logique métier subtile, sécurité (il propose du code « qui marche » sans les gardes). **Vérifie toujours** : doc officielle, exécution, tests.
- Jamais : accepter une suggestion qui touche aux secrets, aux requêtes SQL concaténées, ou à l'auth sans la relire entièrement.

## 6. Règle d'autonomie (le cœur du pack)
- Pendant les exercices du pack : Copilot **désactivé** (tu construis la compétence).
- En projet réel : Copilot en binôme — tu relis, tu testes, tu expliques. En entretien, la réponse attendue :
  « Je l'utilise pour accélérer le boilerplate et relire, mais chaque ligne retenue est comprise, testée et défendable par moi. »
- Fais la preuve : prends une fonction générée, explique-la sans l'écran, réécris-la de mémoire. Si tu ne peux pas, elle n'aurait pas dû être retenue.

## Exercice guidé (30 min)
1. Active Copilot, génère une conversion centimes→format prix depuis un commentaire précis.
2. Relis, teste avec 3 valeurs (dont 0 et 1 centime).
3. Désactive Copilot, recopie la fonction de mémoire, compare.
