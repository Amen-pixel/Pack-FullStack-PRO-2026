// ExecutorServiceAvance.java — pool de threads, Future, timeout et arrêt propre.
// Compilation/exécution : javac ExecutorServiceAvance.java && java ExecutorServiceAvance
// Pièges d'entretien couverts :
// - shutdown() ne tue pas les tâches en cours ; shutdownNow() interrompt.
// - Future.get(timeout) évite d'attendre infiniment une tâche bloquée.
// - Un pool fixe borne la concurrence : créer un thread par requête = épuisement des ressources.
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.*;

public class ExecutorServiceAvance {
    private static String tacheLente(String nom, long dureeMs) {
        try {
            Thread.sleep(dureeMs);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt(); // restaurer le flag d'interruption (bonne pratique)
            return nom + " interrompue proprement";
        }
        return nom + " terminée";
    }

    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(3);
        try {
            List<Future<String>> futurs = new ArrayList<>();
            futurs.add(pool.submit(() -> tacheLente("A", 120)));
            futurs.add(pool.submit(() -> tacheLente("B", 60)));
            futurs.add(pool.submit(() -> tacheLente("C", 40)));

            // get() avec timeout global : on ne bloque jamais indéfiniment.
            for (Future<String> f : futurs) {
                System.out.println(f.get(2, TimeUnit.SECONDS));
            }

            // Tâche longue + timeout court : elle doit expirer proprement.
            Future<String> longue = pool.submit(() -> tacheLente("LONGUE", 5000));
            try {
                longue.get(150, TimeUnit.MILLISECONDS);
                throw new AssertionError("Timeout attendu sur la tâche longue");
            } catch (TimeoutException attendue) {
                System.out.println("Timeout correctement détecté, annulation de la tâche longue");
                longue.cancel(true); // interrompt le thread de la tâche
            }
        } finally {
            pool.shutdown();
            if (!pool.awaitTermination(3, TimeUnit.SECONDS)) {
                pool.shutdownNow();
            }
        }
        System.out.println("ExecutorServiceAvance.java : assertions OK ✓");
    }
}
