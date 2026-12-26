# SQL — Leçon 01 : SELECT, WHERE, ORDER BY, LIMIT (les fondamentaux)

## Prérequis : installe ton moteur (MySQL via Docker, ou SQLite pour démarrer vite)
```bash
# MySQL via Docker (recommandé, isolé) :
docker run --rm -d --name sql-demo -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=boutique -p 3306:3306 mysql:8.0
# puis connecte-toi : mysql -h 127.0.0.1 -P 3306 -u root -proot boutique
# (alternative zero-install : la commande sqlite3 sur le fichier schema-boutique.sql)
```
Charge d'abord le schéma d'exemple : `Schema-boutique.sql` (catégories, produits, clients, commandes, lignes).

## 1. Anatomie d'une requête (ordre d'exécution ≠ ordre d'écriture)
Ordre d'**écriture** : `SELECT … FROM … WHERE … GROUP BY … HAVING … ORDER BY … LIMIT …`
Ordre d'**exécution** : FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT.
C'est pour ça que `WHERE` ne voit pas les alias du `SELECT`, mais `ORDER BY` oui. Question d'entretien classique.

## 2. SELECT : choisir et nommer
```sql
SELECT nom, prix FROM produits;                              -- colonnes choisies
SELECT nom AS produit, prix AS prix_fcfa FROM produits;      -- alias lisibles en sortie
SELECT DISTINCT categorie_id FROM produits;                  -- valeurs uniques
```

## 3. WHERE : filtrer les lignes (avant tout regroupement)
```sql
SELECT * FROM produits WHERE prix > 10000;                   -- comparaison
SELECT * FROM produits WHERE prix BETWEEN 5000 AND 20000;    -- intervalle inclusif
SELECT * FROM produits WHERE categorie_id IN (1, 3, 5);      -- liste de valeurs
SELECT * FROM produits WHERE nom LIKE '%clavier%';           -- % = n'importe quelle suite
SELECT * FROM produits WHERE description IS NULL;            -- NULL se teste avec IS NULL, jamais = NULL
SELECT * FROM produits WHERE (categorie_id = 1 AND prix < 10000) OR stock = 0;  -- parenthèses ! AND précède OR
```
Piège n°1 : `= NULL` ne vaut **jamais** vrai (même pour une colonne nulle). Toujours `IS NULL` / `IS NOT NULL`.

## 4. ORDER BY + LIMIT : trier et paginer
```sql
SELECT nom, prix FROM produits ORDER BY prix DESC LIMIT 5;   -- top 5 les plus chers
SELECT nom, prix FROM produits ORDER BY prix DESC LIMIT 5 OFFSET 5; -- page 2 (5 par page)
```
La pagination `LIMIT/OFFSET` simple convient au début ; les gros volumes préfèrent la pagination par curseur (comme ton Talent Engine : `nextCursor`).

## 5. Agrégats de base
```sql
SELECT COUNT(*) AS nb_produits FROM produits;
SELECT SUM(total) AS ca_total, AVG(total) AS panier_moyen FROM commandes;
SELECT MIN(prix) AS mini, MAX(prix) AS maxi FROM produits;
```
`COUNT(*)` compte les lignes ; `COUNT(colonne)` ignore les NULL.

## Exercices (à exécuter sur ta base, sans(Key) IA)
1. Les produits de la catégorie 1 dont le prix est < 20 000, triés par prix croissant.
2. Le panier moyen des commandes de 2026.
3. Les clients sans adresse e-mail renseignée (colonne nullable de ton choix).
Attendu : chaque requête écrite d'abord sur papier (que veux-tu ? quelles lignes ?), puis exécutée.

## Correction-type (à comparer après avoir essayé)
```sql
-- 1
SELECT nom, prix FROM produits WHERE categorie_id = 1 AND prix < 20000 ORDER BY prix ASC;
-- 2 (MySQL)
SELECT AVG(total) AS panier_moyen FROM commandes WHERE YEAR(date_creation) = 2026;
-- 3
SELECT nom FROM clients WHERE email IS NULL;
```
Auto-évaluation : 3/3 correctes du premier coup → passe à la leçon 02. Sinon, identifie LE piège qui t'a bloqué et note-le dans ton journal d'erreurs.
