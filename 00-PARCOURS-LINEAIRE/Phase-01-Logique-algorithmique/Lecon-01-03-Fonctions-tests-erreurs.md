# Phase 1 — Leçon 01.3 : fonctions, erreurs et premiers tests

## 🎯 Objectif
Transformer ton code en fonctions testables, gérer les erreurs proprement et écrire tes premiers tests automatiques.

## 🧱 Prérequis
Leçons 01.1 et 01.2 validées.

## 📚 Vocabulaire
- **Fonction pure** : mêmes entrées → même sortie, sans modifier l’extérieur.
- **Exception** : signal d’erreur qui interrompt l’exécution normale.
- **Test** : vérification automatique d’un comportement attendu.
- **Cas nominal** : situation normale.
- **Cas limite** : situation extrême ou invalide.

## 👨‍🏫 Explication du professeur

Un script qui imprime des valeurs n’est pas encore un programme fiable. Un programme fiable sépare :
- les **calculs** (fonctions pures) ;
- les **entrées/sorties** (affichage, fichiers, réseau) ;
- les **erreurs** (exceptions explicites).

Ensuite, tu écris des tests qui appellent les fonctions et vérifient les résultats. Quand tu casses le code plus tard, les tests te disent immédiatement ce qui a régressé.

## 💻 Exemple complet (à taper et exécuter)

```python
def appliquer_remise(prix_centimes: int, pourcentage: int) -> int:
    if prix_centimes < 0:
        raise ValueError("Prix négatif interdit")
    if not 0 <= pourcentage <= 100:
        raise ValueError("Pourcentage hors limites")
    return round(prix_centimes * (100 - pourcentage) / 100)


def test_remise_nominale():
    assert appliquer_remise(10_000, 10) == 9_000

def test_remise_zero_et_totale():
    assert appliquer_remise(10_000, 0) == 10_000
    assert appliquer_remise(10_000, 100) == 0

def test_remise_invalide():
    try:
        appliquer_remise(10_000, 101)
    except ValueError:
        return
    raise AssertionError("ValueError attendue")


if __name__ == "__main__":
    test_remise_nominale()
    test_remise_zero_et_totale()
    test_remise_invalide()
    print("Tous les tests passent")
```

Note le style : les tests sont de petites fonctions `assert`. Plus tard, `pytest` les découvrira automatiquement.

## 🔍 Bonnes pratiques d’erreur
-_message clair pour l’utilisateur ou le développeur selon le contexte.
- Ne jamais avaler une exception sans trace : `except: pass` est presque toujours une faute.
- Valider aux frontières : entrées utilisateur, réponses réseau, fichiers.
- Laisser les erreurs de programmation remonter (elles indiquent un bug), traiter les erreurs attendues (validation, réseau absent).

## ✏️ À toi
Ajoute une fonction `frais_livraison(total_centimes)` :
- gratuite dès 50 000 FCFA (5 000 000 centimes) ;
- sinon 150 000 centimes ;
- erreur si total négatif.
Écris 3 tests : nominal, seuil exact, invalide.

## 🏋️ Exercice sans IA (40 minutes)
Reprends ton analyse de commandes de la leçon 01.2 et transforme-la en module testable :
- une fonction par responsabilité ;
- au moins 6 tests : nominal, vide, un élément, doublons, statut inconnu, total négatif ;
- un petit lanceur `if __name__ == "__main__":` qui exécute tout.

## ✅ Questions de contrôle
1. Pourquoi une fonction pure est-elle plus facile à tester ?
2. Quelle est la différence entre une erreur attendue et un bug ?
3. Pourquoi tester le seuil exact d’une condition ?
4. Que doit faire un test qui échoue pendant un refactorisation ?
5. Pourquoi `except: pass` est-il dangereux ?

Réponses : 1) pas d’état caché ni d’entrées/sorties externes ; 2) l’erreur attendue fait partie du contrat, le bug viole le contrat ; 3) les bornes sont là où les erreurs `<=` vs `<` se cachent ; 4) signaler une régression potentielle à investiguer ; 5) il masque la cause et rend le diagnostic impossible.

## 🚪 Porte de validation — Phase 1
Tu passes au Front-End seulement si tu sais, en Python et sans aide :
- décrire un algorithme en français ;
- écrire conditions, boucles, listes et dictionnaires ;
- créer des fonctions pures validées ;
- écrire des tests simples et les exécuter ;
- expliquer erreur, cas limite et cas nominal.

Si une réponse te semble floue, refais la leçon correspondante. La Phase 1 est la fondation : elle ne se contourne pas.
