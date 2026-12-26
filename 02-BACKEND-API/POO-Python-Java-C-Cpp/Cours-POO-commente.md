# Programmation orientée objet — Python · Java · C · C++

## Les 4 piliers (avec l'exemple bancaire)
1. **Encapsulation** : les données sont privées, on passe par des méthodes contrôlées.
   → Un `Compte` ne permet pas un solde négatif : `deposer()`/`retirer()` vérifient.
2. **Héritage** : une classe fille réutilise/spécialise la mère.
   → `CompteEpargne extends Compte` ajoute les intérêts.
3. **Polymorphisme** : même appel, comportements différents selon l'objet réel.
   → `compte.calculerFrais()` fait autre chose pour un compte courant et un compte épargne.
4. **Abstraction** : définir un contrat (interface / classe abstraite) sans implémentation complète.

## Même exemple en 4 langages (lis-les côte à côte)

### Python — lisible, dynamique
```python
from dataclasses import dataclass

@dataclass
class Compte:
    titulaire: str
    solde: float = 0.0

    def deposer(self, montant: float) -> None:
        if montant <= 0:
            raise ValueError("Montant invalide")
        self.solde += montant

    def retirer(self, montant: float) -> None:
        if montant <= 0 or montant > self.solde:
            raise ValueError("Retrait impossible")
        self.solde -= montant

class CompteEpargne(Compte):
    def ajouter_interets(self, taux: float = 0.02) -> None:
        self.solde += self.solde * taux
```

### Java — typé strict, `private` + getters/setters
```java
public class Compte {
    private String titulaire;
    private double solde;

    public Compte(String titulaire) { this.titulaire = titulaire; }

    public void deposer(double montant) {
        if (montant <= 0) throw new IllegalArgumentException("Montant invalide");
        solde += montant;
    }
    public double getSolde() { return solde; }
}
```

### C — pas de classes : `struct` + fonctions (POO « à la main »)
```c
typedef struct {
    char titulaire[64];
    double solde;
} Compte;

void deposer(Compte *c, double montant) {
    if (montant <= 0) return; // en C réel : signaler l'erreur (retour/code)
    c->solde += montant;
}
```

### C++ — classes comme Java, mais gestion mémoire manuelle
```cpp
#include <string>
#include <stdexcept>

class Compte {
    std::string titulaire;
    double solde = 0.0;
public:
    explicit Compte(std::string t) : titulaire(std::move(t)) {}
    void deposer(double montant) {
        if (montant <= 0) throw std::invalid_argument("Montant invalide");
        solde += montant;
    }
    [[nodiscard]] double soldeActuel() const { return solde; }
};
```

## Fiche mémo comparée (à apprendre)
| Notion | Python | Java | C | C++ |
|---|---|---|---|---|
| Déclaration | `class Compte:` | `class Compte {}` | `typedef struct {…} Compte;` | `class Compte {}` |
| Visibilité | convention `_privé` | `private/public` | tout public (struct) | `private/public` |
| Héritage | `class Fille(Mere)` | `class Fille extends Mere` | — (composition) | `class Fille : public Mere` |
| Erreurs | `raise ValueError` | `throw new …Exception` | codes de retour | `throw std::…` |
| Mémoire | automatique (GC) | automatique (GC) | manuelle (`malloc/free`) | manuelle (RAII, `unique_ptr`) |

## Exemple concret n°2 : système d'étudiants
- `Personne` (nom, email) → `Etudiant` (+ matricule, moyenne) → `EtudiantBoursier` (+ montant bourse).
- Polymorphisme : `personne.sePresenter()` donne une phrase différente selon le type.
- Encapsulation : la moyenne ne peut pas dépasser 20 (validation dans le setter/constructeur).

## À savoir expliquer en entretien
- « Pourquoi l'encapsulation ? » → invariants protégés (pas d'état invalide possible).
- « Héritage ou composition ? » → composition par défaut (plus souple), héritage quand « est-un » est vrai.
- « Python vs Java ? » → typage dynamique vs statique, GC dans les deux, écosystèmes différents.
