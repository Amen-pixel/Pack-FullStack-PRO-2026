# GitHub Copilot dans VS Code — configuration & usages propres

## Installation (5 min)
1. VS Code → Extensions → **GitHub Copilot** + **GitHub Copilot Chat**.
2. Connexion avec ton compte GitHub (abonnement requis) ; icône Copilot dans la barre latérale.
3. Active l'auto-complétion fantôme (texte grisé) : `Tab` accepte, `Échap` rejette, `Ctrl+→` accepte par mot.

## Comment bien l'utiliser (commentaires structurés)
Copilot génère mieux quand tes commentaires sont précis :
```python
# Calcule la médiane des vitesses plausibles des 8 dernières mesures.
# Entrée : liste de floats. Sortie : float ou None si moins de 2 mesures.
def vitesse_retenue(mesures): ...
```
Un bon commentaire = nom, entrées, sorties, cas limites. C'est aussi ce qu'un recruteur attend de ton code.

## Générer des tests unitaires automatiquement (puis les relire)
Prompt Chat Copilot : *« Génère des tests pytest pour cette fonction, cas nominal + cas limites (liste vide, None). »*
Ensuite : **lis chaque assertion**, exécute-les, corrige-les si elles verrouillent un mauvais comportement.
Un test généré par l'IA non relu est un test qui ment.

## Raccourcis essentiels
| Action | Raccourci |
|---|---|
| Accepter la suggestion complète | `Tab` |
| Accepter le mot suivant | `Ctrl+→` |
| Rejeter | `Échap` |
| Ouvrir le chat Copilot | `Ctrl+I` (Windows/Linux) |
| Générer depuis un commentaire | écris le commentaire, appuie sur `Entrée` |

## Garde-fous (autonomie)
- Copilot propose, **tu disposes** : jamais de code accepté sans lecture.
- En entretien, sache expliquer toute suggestion retenue (c'est le critère principal).
- Désactive Copilot pendant les exercices « sans IA » de ce pack : la compétence se construit sans assistance.
