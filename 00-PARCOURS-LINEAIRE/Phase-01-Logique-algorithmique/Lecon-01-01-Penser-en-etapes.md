# Phase 1 — Leçon 01.1 : penser en étapes (l’algorithmique sans peur)

## 🎯 Objectif
Transformer un besoin en français en suite d’étapes précises qu’un ordinateur peut exécuter.

## 🧱 Prérequis
Phase 0 validée. Tu sais ouvrir un terminal, créer un fichier Python et l’exécuter.

## 📚 Vocabulaire
- **Algorithme** : suite finie d’instructions qui transforme des entrées en sortie.
- **Entrée** : information reçue au départ.
- **Sortie** : résultat produit à la fin.
- **Condition** : question oui/non qui choisit une branche.
- **Boucle** : répétition contrôlée d’étapes.
- **Variable** : valeur nommée qui évolue ou est conservée.

## 👨‍🏫 Explication du professeur

Coder n’est pas d’abord écrire du Python, du JavaScript ou du PHP. Coder, c’est décider :

1. Quelles informations j’ai au départ ?
2. Quelles transformations dois-je leur appliquer ?
3. Quelles questions dois-je poser en route ?
4. Quel résultat dois-je produire ?
5. Quelles situations anormales dois-je prévoir ?

Exemple réel : calculer le prix total d’une commande.
- Entrées : prix unitaire et quantité.
- Condition : la quantité est-elle positive ?
- Calcul : total = prix × quantité.
- Sortie : total en centimes, ou erreur si quantité invalide.

Si tu ne sais pas écrire cette recette en français, tu ne sauras pas la traduire dans un langage.

## 💻 Traduction en Python (à taper, puis exécuter)

```python
def calculer_total(prix_centimes: int, quantite: int) -> int:
    """Retourne le total en centimes. Lève ValueError si les données sont invalides."""
    if prix_centimes < 0:
        raise ValueError("Le prix ne peut pas être négatif")
    if quantite <= 0:
        raise ValueError("La quantité doit être positive")
    return prix_centimes * quantite


print(calculer_total(4500000, 2))  # 9000000 centimes
```

Pourquoi des centimes ? Parce que `0.1 + 0.2` n’est pas exactement `0.3` en flottant. Pour l’argent, on travaille en unités entières puis on formate.

## 🔍 Lecture guidée
- `def` crée une fonction réutilisable.
- `if` répond à une question avant d’autoriser le calcul.
- `raise` arrête proprement avec un message clair.
- `return` produit la sortie et termine la fonction.

## ✏️ À toi
Écris en français, puis en Python, une fonction `remise(prix_centimes, pourcentage)` :
- elle refuse un pourcentage hors de 0–100 ;
- elle retourne le prix après remise, arrondi au centime entier inférieur ou supérieur (choisis et justifie).

## 🏋️ Exercice sans IA (25 minutes)
Écris un script qui :
1. demande un nombre de produits et un prix unitaire ;
2. refuse les valeurs négatives ;
3. affiche le total TTC avec une TVA de 18 % ;
4. affiche aussi le nombre total d’articles.
Puis réécris-le sous forme de fonction pure testable.

## ✅ Questions de contrôle
1. Quelle est la différence entre une entrée et une sortie ?
2. Pourquoi valider AVANT le calcul ?
3. Pourquoi travailler en centimes pour l’argent ?
4. Que signifie une fonction pure ?
5. Que se passe-t-il si la quantité vaut zéro ?

Réponses : 1) entrée = information reçue, sortie = résultat produit ; 2) pour éviter un résultat absurde ou un crash ; 3) pour éviter les erreurs d’arrondi flottantes ; 4) mêmes entrées → même sortie, sans effet de bord ; 5) selon le besoin métier : soit erreur explicite, soit total zéro — décision à documenter.

## 🚪 Porte de validation — 01.1
Tu sais décrire un algorithme en français clair, puis le traduire en Python simple avec validations et cas d’erreur. Si tu dois encore deviner l’ordre des étapes, refais l’exercice avec un autre exemple (calcul de moyenne, vérification d’âge, frais de livraison).
