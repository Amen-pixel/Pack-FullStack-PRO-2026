// Banque.java — même domaine qu'en Python, version Java typée strictement.
// Compilation/exécution (dans ce dossier) :
//   javac Banque.java && java Banque
// Points à retenir en entretien :
// - private + getters validés = encapsulation réelle (pas une simple convention).
// - L'argent se manipule en centimes entiers (long) : fini les erreurs flottantes.
// - equals/hashCode doivent être cohérents dès qu'un objet va dans un HashSet/HashMap.

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Objects;
import java.util.Set;

abstract class Compte {
    private final String titulaire;
    private long soldeCentimes;

    protected Compte(String titulaire, long soldeInitialCentimes) {
        if (soldeInitialCentimes < 0) {
            throw new IllegalArgumentException("Solde initial négatif interdit");
        }
        this.titulaire = Objects.requireNonNull(titulaire, "Titulaire requis");
        this.soldeCentimes = soldeInitialCentimes;
    }

    public String getTitulaire() { return titulaire; }
    public long getSoldeCentimes() { return soldeCentimes; }

    public void deposer(long montantCentimes) {
        if (montantCentimes <= 0) throw new IllegalArgumentException("Montant invalide");
        soldeCentimes += montantCentimes;
    }

    public void retirer(long montantCentimes) {
        if (montantCentimes <= 0 || montantCentimes > soldeCentimes) {
            throw new IllegalArgumentException("Retrait impossible");
        }
        soldeCentimes -= montantCentimes;
    }

    /** Polymorphisme : chaque sous-classe définit ses frais mensuels. */
    public abstract long fraisMensuelsCentimes();

    @Override public String toString() {
        return getClass().getSimpleName() + "(" + titulaire + ", " + soldeCentimes + " c.)";
    }
}

final class CompteEpargne extends Compte {
    private static final double TAUX = 0.02;

    CompteEpargne(String titulaire, long solde) { super(titulaire, solde); }

    void ajouterInterets() {
        // On repasse par deposer() : UN seul point de validation pour tout le monde.
        deposer(Math.round(getSoldeCentimes() * TAUX));
    }

    @Override public long fraisMensuelsCentimes() { return 0; }
}

final class CompteCourant extends Compte {
    private static final long FRAIS = 50_000; // 500 FCFA en centimes

    CompteCourant(String titulaire, long solde) { super(titulaire, solde); }

    @Override public long fraisMensuelsCentimes() { return FRAIS; }
}

final class Agence {
    private final String nom;
    private final List<Compte> comptes = new ArrayList<>(); // composition : l'agence A DES comptes

    Agence(String nom) { this.nom = nom; }

    void ouvrir(Compte compte) {
        comptes.add(Objects.requireNonNull(compte));
    }

    void transferer(Compte source, Compte destination, long montantCentimes) {
        // Transactionnel : on vérifie TOUT avant la moindre mutation.
        if (source == destination || montantCentimes <= 0) {
            throw new IllegalArgumentException("Transfert invalide");
        }
        if (montantCentimes > source.getSoldeCentimes()) {
            throw new IllegalArgumentException("Solde insuffisant : aucun mouvement");
        }
        source.retirer(montantCentimes);
        destination.deposer(montantCentimes);
    }

    long totalCentimes() {
        long total = 0;
        for (Compte c : comptes) total += c.getSoldeCentimes();
        return total;
    }

    String nom() { return nom; }
}

public class Banque {
    public static void main(String[] args) {
        Agence agence = new Agence("Banque Démo");
        CompteEpargne epargne = new CompteEpargne("Awa Koné", 10_000_000);
        CompteCourant courant = new CompteCourant("Jean Todjo", 5_000_000);
        agence.ouvrir(epargne);
        agence.ouvrir(courant);

        epargne.deposer(2_500_000);
        epargne.ajouterInterets(); // 12 500 000 × 1,02 = 12 750 000
        courant.retirer(1_000_000);
        agence.transferer(courant, epargne, 500_000);

        System.out.println(epargne);  // 13 250 000 centimes
        System.out.println(courant);  // 3 500 000 centimes
        System.out.println("Total : " + agence.totalCentimes());

        // HashSet : ici Compte n'a pas d'equals métier, donc comparaison par référence.
        // Même référence ajoutée deux fois = une seule entrée (comportement attendu).
        Set<Compte> ensemble = new HashSet<>();
        ensemble.add(epargne);
        ensemble.add(epargne);
        System.out.println("HashSet (même référence) : " + ensemble.size() + " entrée(s)");

        if (epargne.getSoldeCentimes() != 13_250_000L) throw new AssertionError("Solde épargne inattendu");
        if (courant.getSoldeCentimes() != 3_500_000L) throw new AssertionError("Solde courant inattendu");
        System.out.println("Banque.java : assertions OK");
    }
}
