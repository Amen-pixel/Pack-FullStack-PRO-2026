# POO — Projet bancaire pédagogique (Python, puis comparaison Java/C/C++)

## Objectif
Implémenter le même système bancaire dans 4 langages pour SENTIR les différences (typage, encapsulation, héritage, erreurs, mémoire) — pas pour réciter des définitions.

## Le concept avant le code
- **Encapsulation** : le solde est privé ; on ne passe que par `deposer()/retirer()` qui vérifient. Un objet ne peut pas être dans un état invalide (solde négatif, montant nul).
- **Héritage** : `CompteEpargne` **est un** `Compte` + intérêts. `ComptePro` **est un** `Compte` + frais d'agence.
- **Polymorphisme** : `mensualite()` appelé sur un `Compte` générique donne le bon montant selon le type réel.
- **Composition** (préférable souvent) : une `Banque` **a des** `Compte`s (liste), plutôt que d'hériter de la liste.

## Code Python (complet, exécutable)
Voir `banque.py` dans ce dossier : `python3 banque.py` exécute la démo et les assertions.
Lis-le dans l'ordre : dataclass → validation → héritage → polymorphisme → composition (`Banque`).

## Mêmes concepts en Java / C / C++
Voir `Cours-POO-commente.md` (Module 2a) : même `Compte`, 4 écritures.
Points de comparaison à retenir en entretien :
| | Python | Java | C | C++ |
|---|---|---|---|---|
| Encapsulation | convention `_solde` + propriétés | `private` + getters | `struct` publique (pas de vrai privé) | `private/public` |
| Erreurs métier | `raise ValueError` | `throw new …Exception` | codes de retour / `errno` | exceptions typées |
| Mémoire | GC automatique | GC automatique | manuelle (`malloc/free`) | manuelle + RAII |
| Polymorphisme | duck typing + méthodes | interfaces/classes abstraites | tables de fonctions (avancé) | virtuelles (`virtual`) |

## Exercices (progressifs, sans IA)
1. Ajoute `ComptePro` (frais mensuel fixe) — Python uniquement, 20 min.
2. Ajoute une méthode `transferer(vers, montant)` **transactionnelle** : si le retrait échoue, rien ne bouge (vérifie AVANT de modifier).
3. Écris les tests (`assert`) : dépôt invalide, retrait > solde, intérêts sur épargne, transfert partiel impossible.
4. (Optionnel) Porte `Compte` + `CompteEpargne` en Java ou C++ depuis `Cours-POO-commente.md`, exécute-les.

## Critère de maîtrise
Tu sais répondre sans regarder : pourquoi la composition est souvent préférée à l'héritage ? (couplage, rigidité de la hiérarchie) — avec ton exemple `Banque`.
