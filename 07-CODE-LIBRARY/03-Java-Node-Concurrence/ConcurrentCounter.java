// ConcurrentCounter.java — concurrence Java : pourquoi un compteur partagé casse,
// et comment synchronized / AtomicInteger réparent le problème.
// Compilation : javac ConcurrentCounter.java && java ConcurrentCounter
import java.util.concurrent.atomic.AtomicInteger;
import java.util.ArrayList;
import java.util.List;

public class ConcurrentCounter {
    // Compteur NON protégé : incrémenter() n'est PAS atomique (lire -> +1 -> écrire).
    // Deux threads peuvent lire la même valeur et écraser l'incrément de l'autre.
    static class CompteurNaif {
        private int valeur = 0;
        void incrementer() { valeur++; } // en pratique : lecture, incrément, écriture non atomiques
        int valeur() { return valeur; }
    }

    // Version synchronisée : un seul thread à la fois dans la section critique.
    static class CompteurSync {
        private int valeur = 0;
        synchronized void incrementer() { valeur++; }
        synchronized int valeur() { return valeur; }
    }

    // Version atomique : opération matérielle indivisible, sans verrou explicite.
    static class CompteurAtomique {
        private final AtomicInteger valeur = new AtomicInteger(0);
        void incrementer() { valeur.incrementAndGet(); }
        int valeur() { return valeur.get(); }
    }

    public static void main(String[] args) throws InterruptedException {
        final int threads = 8;
        final int parThread = 10_000;
        final int attendu = threads * parThread;

        // Naïf : on s'attend à un résultat <= attendu (souvent perd des incréments).
        CompteurNaif naif = new CompteurNaif();
        lancer(threads, () -> {
            for (int i = 0; i < parThread; i++) naif.incrementer();
        });
        System.out.println("Naïf      : " + naif.valeur() + " / " + attendu + " (pertes possibles, non déterministe)");

        CompteurSync sync = new CompteurSync();
        lancer(threads, () -> {
            for (int i = 0; i < parThread; i++) sync.incrementer();
        });
        System.out.println("Synchronisé : " + sync.valeur() + " / " + attendu);
        if (sync.valeur() != attendu) throw new AssertionError("synchronized a échoué");

        CompteurAtomique atomique = new CompteurAtomique();
        lancer(threads, () -> {
            for (int i = 0; i < parThread; i++) atomique.incrementer();
        });
        System.out.println("Atomique  : " + atomique.valeur() + " / " + attendu);
        if (atomique.valeur() != attendu) throw new AssertionError("AtomicInteger a échoué");

        System.out.println("ConcurrentCounter.java : assertions OK ✓");
    }

    private static void lancer(int nombreThreads, Runnable tache) throws InterruptedException {
        List<Thread> fils = new ArrayList<>();
        for (int i = 0; i < nombreThreads; i++) {
            Thread t = new Thread(tache);
            fils.add(t);
            t.start();
        }
        for (Thread t : fils) t.join(); // attendre la fin de tous les threads
    }
}
