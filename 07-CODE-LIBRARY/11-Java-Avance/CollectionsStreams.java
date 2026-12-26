// CollectionsStreams.java — collections Java modernes et Streams (pipeline lisible).
// Compilation/exécution : javac CollectionsStreams.java && java CollectionsStreams
// À retenir en entretien :
// - List/Set/Map : choisir selon unicité (Set), ordre (LinkedHashMap), accès par clé (Map).
// - Stream : source -> opérations intermédiaires (filter/map) -> opération terminale (collect/reduce).
// - parallelStream() n'accélère QUE si le travail est indépendant et assez gros ; sinon, il complique tout.
import java.math.BigDecimal;
import java.util.*;
import java.util.stream.Collectors;

record Produit(long id, String nom, String categorie, int prix, int stock) {}

public class CollectionsStreams {
    public static void main(String[] args) {
        List<Produit> produits = List.of(
            new Produit(1, "Clavier", "Informatique", 45000, 3),
            new Produit(2, "Souris", "Informatique", 15000, 0),
            new Produit(3, "Cahier", "Papeterie", 1500, 40),
            new Produit(4, "Écran", "Informatique", 120000, 5)
        );

        // filter + map : noms des produits en stock, en majuscules (pipeline pur, sans mutation)
        List<String> nomsEnStock = produits.stream()
            .filter(p -> p.stock() > 0)
            .map(p -> p.nom().toUpperCase())
            .toList();
        System.out.println("En stock : " + nomsEnStock);

        // groupingBy : CA potentiel par catégorie (prix × stock)
        Map<String, Integer> valeurParCategorie = produits.stream()
            .collect(Collectors.groupingBy(
                Produit::categorie,
                Collectors.summingInt(p -> p.prix() * p.stock())));
        System.out.println("Valeur par catégorie : " + valeurParCategorie);

        // reduce : produit le plus cher en stock (Optional = absence propre, pas NullPointerException)
        Optional<Produit> plusCher = produits.stream()
            .filter(p -> p.stock() > 0)
            .max(Comparator.comparingInt(Produit::prix));
        System.out.println("Plus cher en stock : " + plusCher.map(Produit::nom).orElse("aucun"));

        // LinkedHashMap : ordre d'insertion conservé (utile pour un affichage stable)
        Map<String, Integer> ordonne = new LinkedHashMap<>();
        ordonne.put("B", 2);
        ordonne.put("A", 1);
        System.out.println("Ordre conservé : " + ordonne.keySet()); // [B, A]

        // Assertions minimales (en vrai projet : JUnit)
        if (!nomsEnStock.contains("CLAVIER")) throw new AssertionError("filter/map incorrect");
        if (valeurParCategorie.get("Informatique") != 45000 * 3 + 120000 * 5) throw new AssertionError("groupingBy incorrect");
        if (plusCher.isEmpty() || !plusCher.get().nom().equals("Écran")) throw new AssertionError("max incorrect");
        System.out.println("CollectionsStreams.java : assertions OK ✓");
    }
}
