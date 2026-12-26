# SQL — Leçon 02 : GROUP BY/HAVING, JOIN, sous-requêtes (le niveau qui recrute)

## 1. GROUP BY : agréger par groupe
```sql
-- Nombre de produits par catégorie
SELECT categorie_id, COUNT(*) AS nb FROM produits GROUP BY categorie_id;
-- CA par client, uniquement les gros clients (> 100 000) : HAVING filtre les GROUPES
SELECT client_id, SUM(total) AS ca FROM commandes
GROUP BY client_id HAVING SUM(total) > 100000;
```
Différence capitale : `WHERE` filtre les **lignes avant** le regroupement ; `HAVING` filtre les **groupes après**.
Exemple combiné :
```sql
SELECT categorie_id, COUNT(*) AS nb, AVG(prix) AS prix_moyen
FROM produits
WHERE stock > 0                 -- lignes : seulement les produits en stock
GROUP BY categorie_id           -- groupes : par catégorie
HAVING COUNT(*) >= 3;           -- groupes : au moins 3 produits en stock
```

## 2. JOIN : relier les tables (le cœur relationnel)
```sql
-- INNER JOIN : seuls les produits AVEC une catégorie correspondante
SELECT p.nom, c.nom AS categorie
FROM produits p INNER JOIN categories c ON c.id = p.categorie_id;

-- LEFT JOIN : TOUS les produits, catégorie si elle existe (sinon NULL)
SELECT p.nom, c.nom AS categorie
FROM produits p LEFT JOIN categories c ON c.id = p.categorie_id;

-- Chaîne à 3 tables : le détail d'une commande
SELECT co.id AS commande, p.nom AS produit, l.quantite, l.prix_unitaire
FROM lignes_commande l
INNER JOIN commandes co ON co.id = l.commande_id
INNER JOIN produits p    ON p.id  = l.produit_id
WHERE co.id = 42;

-- Anti-jointure classique : clients sans commande
SELECT cl.nom FROM clients cl
LEFT JOIN commandes co ON co.client_id = cl.id
WHERE co.id IS NULL;
```
Pièges :
- `JOIN` sans `ON` = produit cartésien (explosion de lignes, facture salée). Toujours une condition d liaison.
- Préfixes `p.`, `c.` indispensables dès qu'un nom de colonne existe dans 2 tables.
- `INNER` par défaut : les lignes sans correspondance disparaissent. Choisis `LEFT` quand l'absence doit rester visible.

## 3. Sous-requêtes : une requête dans une requête
```sql
-- Produits plus chers que la moyenne
SELECT nom, prix FROM produits WHERE prix > (SELECT AVG(prix) FROM produits);

-- Catégories ayant au moins un produit en stock (IN + sous-requête)
SELECT nom FROM categories
WHERE id IN (SELECT DISTINCT categorie_id FROM produits WHERE stock > 0);

-- EXISTS : clients ayant commandé après le 01/01/2026
SELECT nom FROM clients c WHERE EXISTS (
  SELECT 1 FROM commandes co WHERE co.client_id = c.id AND co.date_creation >= '2026-01-01'
);

-- Sous-requête dans le SELECT : colonne calculée par ligne
SELECT p.nom,
  (SELECT COUNT(*) FROM lignes_commande l WHERE l.produit_id = p.id) AS nb_ventes
FROM produits p;
```
`IN` vs `EXISTS` : `IN` compare des valeurs (attention aux NULL dans la liste !) ; `EXISTS` teste l'existence d'une ligne liée — souvent plus clair et plus performant pour les corrélations.

## 4. Écritures sûres & schéma propre
```sql
INSERT INTO produits (nom, prix, stock, categorie_id) VALUES ('Clavier mécanique', 45000, 10, 1);
UPDATE produits SET stock = stock - 1 WHERE id = 7;   -- toujours un WHERE ! Relis avant d'exécuter.
DELETE FROM lignes_commande WHERE commande_id = 42;
```
```sql
CREATE TABLE produits (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  nom VARCHAR(120) NOT NULL,
  prix DECIMAL(12,2) NOT NULL CHECK (prix >= 0),       -- argent = DECIMAL, jamais FLOAT
  stock INT NOT NULL DEFAULT 0,
  categorie_id BIGINT NOT NULL,
  cree_le TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (categorie_id) REFERENCES categories(id)  -- intégrité référentielle garantie par la base
);
CREATE INDEX idx_produits_categorie ON produits (categorie_id);  -- accélère JOIN + WHERE fréquents
CREATE UNIQUE INDEX uq_clients_email ON clients (email);         -- deux fois le même e-mail : impossible
```
Transactions : `START TRANSACTION; … COMMIT;` (ou `ROLLBACK;`) — commande + décrément de stock = tout ou rien.

## Exercices (10 requêtes, sans IA)
1. CA par catégorie (JOIN commandes→lignes→produits→catégories, GROUP BY).
2. Top 3 clients par CA.
3. Produits jamais vendus (sous-requête).
4. Commandes dont le total en base diffère de la somme des lignes (contrôle de cohérence).
5. `EXPLAIN` sur ta requête la plus lente : repère le `Seq Scan`/filescan et propose l'index manquant.

## Correction-type (extraits)
```sql
-- 1
SELECT cat.nom AS categorie, SUM(l.quantite * l.prix_unitaire) AS ca
FROM lignes_commande l
JOIN produits p   ON p.id = l.produit_id
JOIN categories cat ON cat.id = p.categorie_id
GROUP BY cat.nom ORDER BY ca DESC;
-- 3
SELECT nom FROM produits p
WHERE NOT EXISTS (SELECT 1 FROM lignes_commande l WHERE l.produit_id = p.id);
```
Auto-évaluation : si tu sais expliquer `WHERE` vs `HAVING` et `INNER` vs `LEFT` avec un exemple de chaque, la leçon est acquise.
