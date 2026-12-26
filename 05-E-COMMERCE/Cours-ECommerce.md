# Module 5 — E-commerce & sites sans code

## Quand utiliser quoi ?
| Besoin | Outil | Pourquoi |
|---|---|---|
| Boutique complète, budget serré | **WooCommerce** (WordPress) | Gratuit, extensible, hébergement classique |
| Lancement rapide, zéro technique | **Shopify / Carrd** | Hébergé, design clé en main |
| Produit sur mesure | Code (React/Laravel…) | Contrôle total, mais plus de maintenance |

## WordPress + WooCommerce — pas à pas
1. Nom de domaine + hébergement (ou sous-domaine de test).
2. WordPress → thème léger → extensions essentielles uniquement (sécurité, sauvegardes, SEO).
3. WooCommerce : produits, catégories, prix, stock, TVA/livraison.
4. Paiement : passerelle locale (Mobile Money/carte selon pays), **mode test d'abord**.
5. Sauvegardes automatiques + mises à jour avant lancement.

## Shopify / Carrd
- Carrd : landing page / mini-boutique en quelques heures (parfait pour tester une idée).
- Shopify : boutique complète hébergée (abonnement mensuel), moins de technique, plus de contrôle limité.

## Les pièges (à connaître en entretien)
- Extensions abandonnées = failles de sécurité.
- Photos/produits sans droits → problème légal.
- Ne jamais promettre en production ce qui n'a pas été testé (paiement, emails, factures).

## TP du module
- [ ] Une boutique démo WooCommerce (3 produits, panier, commande test).
- [ ] Une landing Carrd pour le même produit.
- [ ] Comparatif écrit : coût, technique, maintenance, liberté.
