# Phase 9 — Leçon 09.1 : architecture en couches (sans sur-ingénierie)

## 🎯 Objectif
Savoir organiser un projet pour qu’il reste lisible quand il grandit.

## 👨‍🏫 Explication du professeur

Une architecture n’est pas un dessin sophistiqué. C’est une réponse simple à trois questions :
1. Où vit la donnée ?
2. Où vit la règle métier ?
3. Où vit l’affichage ?

Organisation minimale recommandée :

```text
routes / controllers   → entrées HTTP, codes de statut, appels aux services
services               → règles métier (créer une commande, vérifier un stock)
repositories / modèles → accès base de données
schémas                → formes entrantes/sortantes validées
tests                  → preuves du comportement
```

## Exemple concret : créer une commande

```text
POST /commandes
  → route        : lit le JSON, appelle le service, traduit le résultat en HTTP
  → service      : vérifie stock, calcule total, applique la transaction
  → repository   : insère commande + lignes, décrémente stock (SQL paramétré)
  → base         : contraintes (CHECK, FOREIGN KEY, UNIQUE) comme dernier filet
```

Si la règle métier est écrite dans la route HTTP, elle devient impossible à tester sans serveur et impossible à réutiliser dans une autre interface. Si elle est dans un service, tu peux la tester avec le TestClient, l’appeler depuis une commande CLI ou un job.

## Règles à retenir
- Une responsabilité par fichier/module.
- Les entrées sont validées à la frontière (schéma + serveur).
- Les secrets vivent dans l’environnement, jamais dans le code ni dans Git.
- Les erreurs métier ont des codes stables ; les messages utilisateur sont clairs.
- Le code mort et les commentaires qui répètent le code sont supprimés : le nom doit expliquer.

## Anti-patterns à reconnaître
- **God controller** : un fichier de 2 000 lignes fait tout.
- **Logique SQL dans le frontend** : le client ne décide jamais des prix ni des droits.
- **Duplication** : même validation recopiée à dix endroits.
- **Couplage fort** : un service appelle directement une URL ou un fichier au lieu d’une interface claire.

## Exercice
Prends n’importe quel projet de ce pack. Dessine ses couches sur une page. Pour chaque fichier, écris son rôle en une phrase. Si tu ne peux pas, le découpage est à revoir.
