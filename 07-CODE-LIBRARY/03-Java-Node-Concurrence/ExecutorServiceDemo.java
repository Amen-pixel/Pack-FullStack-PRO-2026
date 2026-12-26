// ExecutorService — concurrence Java propre : pool de threads, Future, arrêt ordonné.
// Compilation : javac ExecutorServiceDemo.java && java ExecutorServiceDemo
// (fichier nommé pour la lisibilité ; la classe publique s'appelle comme le fichier source)
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.*;

public class ExecutorServiceDemo {
    private static long sommeCarrees(int debut, int finExclusive) {
        long total = 0;
        for (int i = debut; i < finExclusive; i++) total += (long) i * i;
        return total;
    }

    public static void main(String[] args) throws Exception {
        final int n = 1000;
        final int morceaux = 4;
        ExecutorService pool = Executors.newFixedThreadPool(morceaux);
        try {
            List<Future<Long>> futurs = new ArrayList<>();
            int tailleMorceau = (n + morceaux - 1) / morceaux;
            for (int m = 0; m < morceaux; m++) {
                final int debut = m * tailleMorceau;
                final int fin = Math.min(n, debut + tailleMorceau);
                // submit() retourne un Future : le résultat arrive plus tard, sans bloquer l'appelant.
                futurs.add(pool.submit(() -> sommeCarrees(debut, fin)));
            }
            long total = 0;
            for (Future<Long> f : futurs) total += f.get(); // get() attend chaque morceau

            long attendu = 0;
            for (int i = 0; i < n; i++) attendu += (long) i * i;
            if (total != attendu) throw new AssertionError("Somme parallèle incorrecte : " + total + " vs " + attendu);
            System.out.println("ExecutorService : somme parallèle exacte = " + total);
        } finally {
            pool.shutdown(); // arrêt ordonné : les tâches en cours se terminent proprement
            if (!pool.awaitTermination(5, TimeUnit.SECONDS)) pool.shutdownNow();
        }
        System.out.println("executor_service.java : assertions OK ✓");
    }
}
