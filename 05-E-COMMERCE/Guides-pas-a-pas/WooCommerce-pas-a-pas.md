# WooCommerce pas à pas — de LocalWP à la première commande test (sans zone d'ombre)

Objectif : une boutique démontrable, testée en mode test, avec sauvegarde restaurée.
Chaque étape dit **quoi faire, où cliquer, et comment vérifier**.

## Étape 0 — Préparation (30 min)
- Installe **LocalWP** (localwp.com, gratuit) : WordPress local, zéro serveur à configurer.
- Prépare 3 photos produits **libres de droits** (tes propres photos ou Pexels) : 1200×900 px min., noms explicites (`clavier.jpg`).

## Étape 1 — Créer le site local (10 min)
1. LocalWP → « Create a new site » → nom `academyshop.local`, PHP 8.2.
2. Ajoute un compte admin (note le mot de passe dans ton gestionnaire, jamais dans Git).
3. Ouvre le site (`academyshop.local`) → tableau de bord WordPress sous `/wp-admin`.

## Étape 2 — Installer WooCommerce (20 min)
1. Extensions → Ajouter → « WooCommerce » → Installer → Activer.
2. Assistant d'installation : pays = Bénin (ou ton pays), devise = FCFA (XOF), types de produits physiques.
3. Thème : choisis un thème léger compatible WooCommerce **gratuit** (Storefront est la référence sûre).
4. Réglages → WooCommerce → Produits : unité de poids/dimensions si besoin ; **ne mets pas encore de paiement réel**.

## Étape 3 — Ajouter tes 3 produits (30 min)
Pour chaque produit (Produits → Ajouter) :
1. Nom clair (« Clavier mécanique RGB »), description courte orientée bénéfice (2–3 phrases).
2. Prix (FCFA), stock, catégorie (crée « Informatique », « Accessoires »), image principale + 2 galeries.
3. Produits liés (upsell) si pertinent. Publie, puis vérifie l'affichage boutique + fiche produit.

## Étape 4 — Paiement TEST (45 min) — le point critique
1. WooCommerce → Réglages → Paiements : active **ta** passerelle (FedaPay / KKiaPay / CinetPay selon disponibilité), **en mode Test/Sandbox** uniquement.
2. Crée les clés **test** dans le tableau de bord de la passerelle, colle-les dans WooCommerce.
3. Commande test complète : panier → checkout (adresse fictive) → paiement test → vérifie :
   - commande présente dans WooCommerce → Commandes (statut « En traitement ») ;
   - e-mails client + admin reçus ;
   - stock décrémenté ;
   - facture disponible si activée.
4. Remboursement test possible avant de continuer.

## Étape 5 — Livraison & taxes de base (20 min)
- Zones de livraison (ex. « Cotonou — 1 500 FCFA », « Autres villes — 3 000 FCFA », retrait gratuit).
- Taxes : règle claire (prix TTC affichés), cohérente avec ta communication.

## Étape 6 — Sécurité & sauvegarde (30 min) — ne jamais sauter
1. Extension de sauvegarde : sauvegarde complète (fichiers + base) **maintenant**.
2. **Teste la restauration** sur un second site LocalWP : c'est la seule façon de savoir si ta sauvegarde vaut quelque chose.
3. Mises à jour : WordPress + WooCommerce + thème à jour ; supprime les extensions inutiles (chaque extension = surface d'attaque).

## Étape 7 — Mise en ligne (seulement si c'est un vrai projet client)
1. Nom de domaine + hébergement WordPress ; migre avec un plugin de migration éprouvé.
2. **Repasse en paiement test** sur le nouvel environnement, commande test, PUIS active le mode réel.
3. HTTPS forcé, sauvegardes automatiques quotidiennes, compte admin séparé du compte boutique quotidien.

## Erreurs fréquentes des débutants (et leurs causes)
| Symptôme | Cause probable | Correction |
|---|---|---|
| Checkout sans bouton de paiement | passerelle jamais activée | Réglages → Paiements : activer + clés **test** |
| Commande « payée » au mode test | confusion test/réel | Vérifie le badge « Test » ; ne passe en réel qu'en étape 7 |
| Photos floues | images trop petites | ≥ 1200 px, soigne la fiche produit |
| Site lent | 20 extensions « au cas où » | Garde uniquement : WooCommerce, passerelle, sauvegarde, sécurité |

## Validation de fin de module
- [ ] Commande test réussie de bout en bout (panier → paiement test → e-mails → stock).
- [ ] Sauvegarde restaurée une fois, avec succès.
- [ ] Tu sais réciter : LocalWP → WooCommerce → produits → paiement test → commande test → sauvegarde.
