# Bases de données — cours commenté (SQL & MySQL/PostgreSQL)

## Lire une requête dans le bon ordre (astuce d'entretien)
L'ordre d'*écriture* ≠ ordre d'*exécution* :
`FROM` → `JOIN`/`ON` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT`.
C'est pour ça que `WHERE` ne voit pas les alias du `SELECT`, mais `ORDER BY` oui.

## Les pièges qui coûtent cher
- `= NULL` ne marche jamais → `IS NULL`.
- `UPDATE`/`DELETE` sans `WHERE` = catastrophe (toujours relire avant d'exécuter).
- `JOIN` sans condition `ON` = produit cartésien (explosion de lignes).
- `GROUP BY` : en MySQL laxiste, seules les colonnes groupées/agrégées devraient être sélectionnées (mode strict).
- Injection SQL : requêtes préparées / paramètres liés, **jamais** de concaténation de saisie utilisateur.

## Index : quand et pourquoi
- Indexe les colonnes de `WHERE`, `JOIN` et `ORDER BY` fréquents.
- Un index accélère la lecture mais ralentit l'écriture et prend de la place.
- Vérifie avec `EXPLAIN` (MySQL) / `EXPLAIN ANALYZE` (PostgreSQL) plutôt que de deviner.

## Fichiers de ce dossier
- `Schema-boutique.sql` — schéma + données d'exemple exécutables.
- `101-requetes-sql.sql` — 38 requêtes commentées + patrons pour atteindre 101 en les écrivant toi-même.
