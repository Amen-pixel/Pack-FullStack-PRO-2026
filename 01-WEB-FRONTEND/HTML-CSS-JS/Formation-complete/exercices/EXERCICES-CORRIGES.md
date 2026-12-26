# Exercices corrigés — HTML/CSS/JS (à faire SANS IA, puis comparer)

Méthode : lance le chronomètre (30 min), écris ton code, teste-le, puis lis la correction et explique la différence à voix haute.

## Exercice 1 — Calculatrice (30 min)
**Énoncé :** touches 0–9, `+ − × ÷`, `=`, `C`, affichage. Division par zéro → « Erreur ». Jamais `eval()`.
**Correction de référence :** `demos/01-calculatrice.html` (déjà fournie en Module 1a).
**Points clés de la correction :**
- Parser avec une regex `nombre opérateur nombre` plutôt qu'`eval` (sécurité + pédagogie).
- Délégation d'événement sur le conteneur des touches (un seul écouteur).
- État en chaîne (`expression`) puis affichage synchronisé à chaque touche.
**Auto-test :** `7×8=56`, `10÷0 → Erreur`, `C` remet à 0, `1.5+2.25=3.75`. Si un cas échoue, corrige AVANT de regarder la suite.

## Exercice 2 — To-do list persistante (45 min)
**Énoncé :** ajouter/cocher/supprimer des tâches, compteur, sauvegarde `localStorage`, survit au rechargement.
**Correction de référence :** `demos/04-dom-evenements.html` + `02-todo-list.html` (Module 1a).
**Points clés :**
- `textContent` partout (anti-XSS) — le test d'injection `<script>alert(1)</script>` doit rester du texte.
- Délégation sur la liste (`data-action` + `data-id`).
- `charger()` protégé par `try/catch`, forme validée (`Array.isArray`).
**Variantes à tenter après réussite :** filtre « restantes seulement », bouton « tout effacer », dates d'échéance.

## Exercice 3 — Météo via API (45 min)
**Énoncé :** tapez une ville → température + humidité via Open-Meteo (géocodage puis météo), états chargement/erreur.
**Correction de référence :** `demos/03-api-meteo.html`.
**Points clés :**
- `fetch` + `if (!ok) throw` (fetch ne rejette pas sur 404/500).
- `try/catch/finally` autour de tout l'appel.
- `encodeURIComponent` sur la ville saisie.
**Piège à reproduire pour apprendre :** tapez une ville inexistante → message « Ville introuvable », pas d'écran blanc.

## Exercice 4 — Mini-projet stock (voir Leçon 08)
Énoncé complet dans `Lecon-08…md` §4. Correction de référence : `demos/08-gestionnaire-stock.html`.
Validation : recharge la page → données présentes ; séparation calculs/stockage/affichage expliquée à voix haute.

## Barème d'auto-évaluation (par exercice)
- [ ] Fonctionne sur les cas normaux (20/40)
- [ ] Cas limites gérés : vide, zéro, erreur réseau, saisie invalide (10/40)
- [ ] Code lu à voix haute sans blocage (10/40)
En dessous de 30/40 : refais l'exercice (autre variante) avant de passer à la leçon suivante.
