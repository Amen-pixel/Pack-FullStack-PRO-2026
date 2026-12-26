# Phase 1 — Leçon 01.2 : conditions, boucles et structures de données

## 🎯 Objectif
Manipuler listes, dictionnaires, conditions et boucles pour traiter des données réelles.

## 🧱 Prérequis
Leçon 01.1 validée.

## 📚 Vocabulaire
- **Liste** : collection ordonnée d’éléments.
- **Dictionnaire** : collection de associations clé → valeur.
- **Itération** : parcours d’une collection élément par élément.
- **Accumulateur** : variable qui résume le parcours (total, comptage, maximum).
- **Cas limite** : situation extrême comme liste vide, valeur nulle, doublon.

## 👨‍🏫 Explication du professeur

_presque tout programme utile suit ce schéma :
1. recevoir une collection ;
2. la parcourir ;
3. décider pour chaque élément ;
4. accumuler un résultat ;
5. retourner le résultat.

En Python, tu préfères souvent une fonction intégrée (`sum`, `max`, compréhension de liste) à une boucle manuelle, mais tu dois savoir écrire la boucle pour comprendre ce que fait la forme courte.

## 💻 Code commenté (à taper et exécuter)

```python
produits = [
    {"id": 1, "nom": "Clavier", "prixCentimes": 4500000, "stock": 3},
    {"id": 2, "nom": "Souris", "prixCentimes": 1500000, "stock": 0},
    {"id": 3, "nom": "Cahier", "prixCentimes": 150000, "stock": 40},
]

def produits_en_stock(produits):
    """Retourne uniquement les produits dont le stock est positif."""
    resultat = []
    for produit in produits:
        if produit["stock"] > 0:
            resultat.append(produit)
    return resultat

def valeur_du_stock(produits):
    """Calcule la valeur totale du stock en centimes."""
    total = 0
    for produit in produits:
        total += produit["prixCentimes"] * produit["stock"]
    return total

print([p["nom"] for p in produits_en_stock(produits)])
print(valeur_du_stock(produits))
```
Version courte équivalente :
```python
en_stock = [p for p in produits if p["stock"] > 0]
valeur = sum(p["prixCentimes"] * p["stock"] for p in produits)
```
Les deux formes doivent produire le même résultat. La version courte est plus idiomatique en Python, mais seulement si tu sais l’expliquer.

## 🔍 Cas limites à toujours tester
- liste vide ;
- un seul élément ;
- stock égal à zéro ;
- prix négatif ;
- clé manquante dans un dictionnaire.

Exemple défensif :
```python
def nombre_en_stock(produits):
    if not produits:
        return 0
    return sum(1 for p in produits if p.get("stock", 0) > 0)
```
`p.get("stock", 0)` évite de planter si la clé est absente, mais en production tu décideras si l’absence est une erreur ou une valeur par défaut métier.

## ✏️ À toi
À partir de la même liste :
1. trouve le produit le plus cher en stock ;
2. compte les produits par catégorie ;
3. retourne les noms dont le prix est inférieur à 2 000 000 centimes.

## 🏋️ Exercice sans IA (35 minutes)
Écris `analyser_commandes(commandes)` où chaque commande vaut `{"id": int, "client": str, "totalCentimes": int, "statut": str}`.
Elle retourne : le chiffre d’affaires des commandes `livree`, le nombre par statut et le client ayant dépensé le plus.
Teste avec une liste vide et avec des statuts inconnus.

## ✅ Questions de contrôle
1. Quelle est la différence entre `append` et retourner un nouveau résultat ?
2. Pourquoi tester la liste vide ?
3. Que fait `sum(... for ...)` ?
4. Quand préfères-tu une boucle explicite à une forme courte ?
5. Que signifie « accumuler » ?

Réponses : 1) `append` modifie la liste pendant le parcours ; retourner un résultat construit est plus clair pour une fonction pure ; 2) sinon division par zéro ou comportement implicite ; 3) il additionne chaque valeur produite par le générateur ; 4) quand la logique devient complexe ou a besoin d’étapes intermédiaires ; 5) résumer un parcours en une valeur (total, comptage, maximum).

## 🚪 Porte de validation — 01.2
Tu sais filtrer, transformer, agréger et compter une collection Python, avec cas vide géré. Pas de raccourci : refais l’exercice d’analyse de commandes de mémoire.
