# TP Front-End — exercices guidés

## TP 1.1 — Page responsive sans framework (90 min, sans IA)
Objectif : une page produit (titre, prix, bouton d'achat, FAQ) en HTML/CSS pur.
Contraintes : mobile-first (360 px), bouton ≥ 44 px, focus visible, contrastes AA.
Auto-test : redimensionne la fenêtre, navigue au clavier (Tab), lis à voix haute ton HTML.

## TP 1.2 — JavaScript : mini-gestionnaire de dépenses (2 h)
Fonctionnalités : ajouter une dépense (libellé, montant, catégorie), total par catégorie,
sauvegarde en `localStorage`, suppression. Interdits : copier du code tout fait.
Piège classique : les montants en nombres flottants → travaille en **centimes entiers** (`Math.round(x*100)`).

## TP 1.3 — React : composant liste + état de chargement (2 h)
Affiche une liste récupérée par `fetch`. Gère les 3 états : chargement (skeleton), erreur (message + retry), vide (message clair).
Explique : pourquoi `useEffect` ? pourquoi une `key` ? que se passe-t-il si l'API est lente ?

## TP 1.4 — Lire ton propre code (1 h, très important)
Ouvre BudgetWise : pour chaque fichier, écris en une phrase son rôle. Retrouve où vit l'état,
où sont les calculs, où est le stockage. C'est exactement le premier exercice d'un entretien.
