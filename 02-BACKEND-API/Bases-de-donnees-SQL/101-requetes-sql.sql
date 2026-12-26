-- =====================================================================
-- 101 requêtes SQL (MySQL / PostgreSQL) — structure par niveau
-- Base d'exemple : boutique (categories, produits, clients, commandes, lignes)
-- Lis chaque requête, exécute mentalement, puis sur ta vraie base.
-- =====================================================================

-- ---------- NIVEAU 1 : SELECT de base ----------
-- 1. Toutes les colonnes d'une table
SELECT * FROM produits;
-- 2. Colonnes choisies
SELECT nom, prix FROM produits;
-- 3. Alias lisibles
SELECT nom AS produit, prix AS prix_fcfa FROM produits;
-- 4. Tri croissant / décroissant
SELECT nom, prix FROM produits ORDER BY prix DESC;
-- 5. Limite (top N)
SELECT nom, prix FROM produits ORDER BY prix DESC LIMIT 5;
-- 6. Valeurs distinctes
SELECT DISTINCT categorie_id FROM produits;
-- 7. Comptage simple
SELECT COUNT(*) AS nb_produits FROM produits;
-- 8. Somme / moyenne / min / max
SELECT SUM(prix) AS total, AVG(prix) AS moyenne, MIN(prix) AS mini, MAX(prix) AS maxi FROM produits;

-- ---------- NIVEAU 2 : WHERE ----------
-- 9. Égalité
SELECT * FROM produits WHERE categorie_id = 1;
-- 10. Comparaisons
SELECT * FROM produits WHERE prix > 10000;
SELECT * FROM produits WHERE prix BETWEEN 5000 AND 20000;
SELECT * FROM produits WHERE stock <= 5;
-- 11. ET / OU (attention aux parenthèses !)
SELECT * FROM produits WHERE categorie_id = 1 AND prix < 10000 OR stock = 0;
-- 12._version claire de la même idée (priorité explicite)
SELECT * FROM produits WHERE (categorie_id = 1 AND prix < 10000) OR stock = 0;
-- 13. IN / NOT IN
SELECT * FROM produits WHERE categorie_id IN (1, 3, 5);
-- 14. LIKE (recherche partielle, % = tout)
SELECT * FROM produits WHERE nom LIKE '%clavier%';
SELECT * FROM produits WHERE nom LIKE 'Souris%';
-- 15. NULL : toujours IS NULL / IS NOT NULL (jamais = NULL)
SELECT * FROM produits WHERE description IS NULL;
SELECT * FROM produits WHERE description IS NOT NULL;
-- 16. Dates
SELECT * FROM commandes WHERE date_creation >= '2026-01-01' AND date_creation < '2027-01-01';
SELECT * FROM commandes WHERE YEAR(date_creation) = 2026; -- MySQL

-- ---------- NIVEAU 3 : GROUP BY / HAVING ----------
-- 17. Nombre de produits par catégorie
SELECT categorie_id, COUNT(*) AS nb FROM produits GROUP BY categorie_id;
-- 18. Chiffre d'affaires par client
SELECT client_id, SUM(total) AS ca FROM commandes GROUP BY client_id;
-- 19. HAVING : filtrer les groupes (après agrégation, contrairement à WHERE)
SELECT client_id, SUM(total) AS ca FROM commandes GROUP BY client_id HAVING SUM(total) > 100000;
-- 20. WHERE filtre les lignes AVANT, HAVING filtre les GROUPES après
SELECT categorie_id, COUNT(*) AS nb, AVG(prix) AS prix_moyen
FROM produits WHERE stock > 0 GROUP BY categorie_id HAVING COUNT(*) >= 3;

-- ---------- NIVEAU 4 : JOIN ----------
-- 21. INNER JOIN : produits avec leur catégorie (seuls les correspondants)
SELECT p.nom, c.nom AS categorie
FROM produits p INNER JOIN categories c ON c.id = p.categorie_id;
-- 22. LEFT JOIN : tous les produits, catégorie si elle existe
SELECT p.nom, c.nom AS categorie
FROM produits p LEFT JOIN categories c ON c.id = p.categorie_id;
-- 23. Lignes détail d'une commande
SELECT co.id AS commande, p.nom AS produit, l.quantite, l.prix_unitaire
FROM lignes_commande l
INNER JOIN commandes co ON co.id = l.commande_id
INNER JOIN produits p ON p.id = l.produit_id
WHERE co.id = 42;
-- 24. Total d'une commande (quantité × prix unitaire)
SELECT l.commande_id, SUM(l.quantite * l.prix_unitaire) AS total_lignes
FROM lignes_commande l GROUP BY l.commande_id;
-- 25. Clients sans aucune commande (anti-jointure classique)
SELECT c.id, c.nom FROM clients c
LEFT JOIN commandes co ON co.client_id = c.id
WHERE co.id IS NULL;

-- ---------- NIVEAU 5 : sous-requêtes ----------
-- 26. Produits plus chers que la moyenne
SELECT nom, prix FROM produits WHERE prix > (SELECT AVG(prix) FROM produits);
-- 27. Catégories ayant au moins un produit en stock
SELECT nom FROM categories WHERE id IN (SELECT DISTINCT categorie_id FROM produits WHERE stock > 0);
-- 28. EXISTS : clients ayant commandé après le 01/01/2026
SELECT nom FROM clients c WHERE EXISTS (
  SELECT 1 FROM commandes co WHERE co.client_id = c.id AND co.date_creation >= '2026-01-01'
);
-- 29. Sous-requête dans le SELECT (colonne calculée)
SELECT p.nom, p.prix,
  (SELECT COUNT(*) FROM lignes_commande l WHERE l.produit_id = p.id) AS nb_ventes
FROM produits p;

-- ---------- NIVEAU 6 : écriture & schéma ----------
-- 30. INSERT propre (colonnes explicites)
INSERT INTO produits (nom, prix, stock, categorie_id) VALUES ('Clavier mécanique', 45000, 10, 1);
-- 31. UPDATE ciblé (toujours un WHERE !)
UPDATE produits SET stock = stock - 1 WHERE id = 7;
-- 32. DELETE ciblé
DELETE FROM lignes_commande WHERE commande_id = 42;
-- 33. Valeur par défaut et auto-incrément implicites
INSERT INTO clients (nom, email) VALUES ('Awa Koné', 'awa@exemple.com');
-- 34. Création de table (clés, contraintes, timestamps)
CREATE TABLE produits (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  nom VARCHAR(120) NOT NULL,
  prix DECIMAL(12,2) NOT NULL CHECK (prix >= 0),
  stock INT NOT NULL DEFAULT 0,
  categorie_id BIGINT NOT NULL,
  cree_le TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (categorie_id) REFERENCES categories(id)
);
-- 35. Index utile (recherche par nom, tri par prix)
CREATE INDEX idx_produits_categorie ON produits (categorie_id);
CREATE INDEX idx_produits_prix ON produits (prix DESC);
-- 36. Index unique (impossible d'inscrire deux fois le même e-mail)
CREATE UNIQUE INDEX uq_clients_email ON clients (email);
-- 37. Vue réutilisable (les chiffres de la semaine)
CREATE VIEW vue_top_produits AS
SELECT p.nom, SUM(l.quantite) AS quantite_vendue
FROM produits p JOIN lignes_commande l ON l.produit_id = p.id
GROUP BY p.nom;
-- 38. Transaction : tout ou rien (commande + stock)
START TRANSACTION;
INSERT INTO commandes (client_id, total) VALUES (3, 90000);
UPDATE produits SET stock = stock - 2 WHERE id = 1 AND stock >= 2;
COMMIT; -- ou ROLLBACK si erreur

-- ---------- De 39 à 101 : à toi de les écrire ----------
-- Utilise les patrons ci-dessus et varie : LEFT JOIN inversés, CASE, COALESCE,
-- fenêtres (ROW_NUMBER), CTE (WITH …), dates (DATE_SUB), chaînes (CONCAT/UPPER),
-- pagination (LIMIT/OFFSET), agrégations conditionnelles (SUM(CASE WHEN …)).
-- Objectif du pack : 101 requêtes RÉELLEMENT écrites et testées sur ta base,
-- pas seulement lues. Tiens ton journal avec la requête + le résultat attendu.
