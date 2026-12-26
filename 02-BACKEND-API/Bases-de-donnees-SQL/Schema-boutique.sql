-- Schéma d'exemple MySQL pour t'entraîner (à adapter en PostgreSQL si besoin).
CREATE DATABASE IF NOT EXISTS boutique_demo;
USE boutique_demo;

CREATE TABLE categories (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  nom VARCHAR(80) NOT NULL UNIQUE
);

CREATE TABLE produits (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  nom VARCHAR(120) NOT NULL,
  description TEXT NULL,
  prix DECIMAL(12,2) NOT NULL CHECK (prix >= 0),
  stock INT NOT NULL DEFAULT 0,
  categorie_id BIGINT NOT NULL,
  CONSTRAINT fk_produits_categorie FOREIGN KEY (categorie_id) REFERENCES categories(id)
);

CREATE TABLE clients (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  nom VARCHAR(120) NOT NULL,
  email VARCHAR(180) NOT NULL UNIQUE,
  cree_le TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE commandes (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  client_id BIGINT NOT NULL,
  total DECIMAL(12,2) NOT NULL DEFAULT 0,
  date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_commandes_client FOREIGN KEY (client_id) REFERENCES clients(id)
);

-- TABLE DE JONCTION : une commande contient plusieurs produits (N-M)
CREATE TABLE lignes_commande (
  commande_id BIGINT NOT NULL,
  produit_id BIGINT NOT NULL,
  quantite INT NOT NULL CHECK (quantite > 0),
  prix_unitaire DECIMAL(12,2) NOT NULL,
  PRIMARY KEY (commande_id, produit_id),
  CONSTRAINT fk_lignes_commande FOREIGN KEY (commande_id) REFERENCES commandes(id),
  CONSTRAINT fk_lignes_produit FOREIGN KEY (produit_id) REFERENCES produits(id)
);

INSERT INTO categories (nom) VALUES ('Informatique'), ('Papeterie');
INSERT INTO produits (nom, prix, stock, categorie_id) VALUES
  ('Clavier mécanique', 45000, 10, 1),
  ('Souris sans fil', 15000, 25, 1),
  ('Cahier A5', 1500, 100, 2);
INSERT INTO clients (nom, email) VALUES ('Awa Koné', 'awa@exemple.com'), ('Jean Todjo', 'jean@exemple.com');
INSERT INTO commandes (client_id, total) VALUES (1, 75000);
INSERT INTO lignes_commande (commande_id, produit_id, quantite, prix_unitaire) VALUES
  (1, 1, 1, 45000), (1, 2, 2, 15000);
