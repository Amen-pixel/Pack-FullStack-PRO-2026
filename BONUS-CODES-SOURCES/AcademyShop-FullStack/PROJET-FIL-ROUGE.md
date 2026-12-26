# AcademyShop — projet fil rouge complet (le capstone du pack)

## Le principe
Un seul produit, construit module par module, avec les technologies du pack :
**base SQL → API Laravel → site React → app Flutter → Docker**. À la fin, tu sais brancher les 4 couches et expliquer chaque couture.

## Architecture
```
[Flutter] ──Bearer──┐
                    ├──► Laravel API (:8000) ──► MySQL (Docker, volume db_data)
[React]   ──Bearer──┘         │
                              └── Sanctum (login → token)
Données : categories, produits, clients, commandes, lignes_commande (schéma du Module SQL)
```

## Les étapes (chacune renvoie à sa leçon du pack)
| Étape | Livrable | Leçon de référence |
|---|---|---|
| 1. Base | Schéma boutique + 101 requêtes testées | Module 2b SQL (Leçons 01–02) |
| 2. API | Laravel CRUD produits + login Sanctum + tests | Leçons Laravel 01–02 |
| 3. Web | React connecté (login, liste, CRUD, panier façade) | Leçons React 01–03 |
| 4. Mobile | Flutter liste/détail/favoris sur la même API | Leçons Flutter 01–02 |
| 5. Docker | `docker compose up` = API + MySQL (+ React en dev) | Leçon Docker 01 |
| 6. Défense | Fiche entretien du projet (cf. ENTRETIENS-PROJETS) | Bonus Git/CI |

## Critères de « fini » (ne pas passer à la suite avant)
- [ ] `docker compose up --build` démarre tout ; `/api/health` répond.
- [ ] Login React ET Flutter avec le même compte ; token fonctionnel des deux côtés.
- [ ] CRUD produits complet depuis React ; lecture depuis Flutter.
- [ ] Tests verts : PHPUnit (API) + Vitest (React) + `flutter analyze`.
- [ ] Aucun secret dans le dépôt (`.env` ignoré, `.env.example` présent).
- [ ] Tu récites le flux complet d'une création de produit, couche par couche, en 2 minutes.

## Variantes pour aller plus loin (après validation du capstone)
- Commandes réelles (POST commande + lignes, transaction décrémentant le stock).
- Paiement test (passerelle sandbox) + reçu PDF.
- Recherche paginée par curseur ; notifications après commande.
- CI GitHub Actions (lint + tests des 3 stacks) — comme ton workflow Talent Engine.

## Pourquoi ce projet compte en entretien
Parce qu'il prouve la chose la plus rare chez un junior : **savoir relier les couches**.
La plupart des candidats savent faire un écran OU une API. Toi, tu sauras raconter comment un produit voyage de la ligne SQL jusqu'à l'écran du téléphone — avec les fichiers pour le prouver.
