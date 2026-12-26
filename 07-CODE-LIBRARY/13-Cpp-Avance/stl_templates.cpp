// stl_templates.cpp — STL et templates C++ : conteneurs, algorithmes, RAII.
// Compilation : g++ -std=c++17 -Wall -Wextra -o stl_templates stl_templates.cpp && ./stl_templates
// À retenir : la STL fournit des conteneurs testés ; ton travail est de choisir
// la bonne structure (vector/set/map) et d'utiliser les algorithmes standards
// (sort, find_if, accumulate) plutôt que de réinventer des boucles fragiles.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>

struct Produit {
    std::string nom;
    int prix_centimes;
    int stock;
};

int main() {
    std::vector<Produit> produits = {
        {"Clavier", 4500000, 3},
        {"Souris", 1500000, 0},
        {"Cahier", 150000, 40},
        {"Écran", 12000000, 5},
    };

    // Trie une COPIE par prix décroissant (sort mute le conteneur : on décide en connaissance de cause).
    std::vector<Produit> copies = produits;
    std::sort(copies.begin(), copies.end(), [](const Produit& a, const Produit& b) {
        return a.prix_centimes > b.prix_centimes;
    });
    assert(copies.front().nom == "Écran");

    // find_if : premier produit sans stock, avec garde sur l'absence (itérateur == end).
    auto rupture = std::find_if(produits.begin(), produits.end(), [](const Produit& p) {
        return p.stock == 0;
    });
    assert(rupture != produits.end() && rupture->nom == "Souris");

    // accumulate : valeur totale du stock (prix × quantité).
    long total = std::accumulate(produits.begin(), produits.end(), 0L,
        [](long acc, const Produit& p) { return acc + static_cast<long>(p.prix_centimes) * p.stock; });
    long attendu = 4500000L * 3 + 0L + 150000L * 40 + 12000000L * 5;
    assert(total == attendu);

    // map : comptage par catégorie manuel (ici, regroupement simple par groupe)
    std::map<std::string, int> par_categorie = {{"Informatique", 3}, {"Papeterie", 1}};
    assert(par_categorie.size() == 2);

    std::cout << "STL : tri/find_if/accumulate/map OK, total stock = " << total << " centimes\n";
    return 0;
}
