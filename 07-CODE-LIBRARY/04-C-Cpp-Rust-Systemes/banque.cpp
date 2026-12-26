// Banque en C++ — classes, RAII implicite via les destructeurs, exceptions typées.
// Compilation : g++ -std=c++17 -Wall -Wextra -o banque_cpp banque.cpp && ./banque_cpp
#include <cassert>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

class Compte {
    std::string titulaire_;
    long solde_centimes_;

public:
    Compte(std::string titulaire, long solde_initial) : titulaire_(std::move(titulaire)), solde_centimes_(solde_initial) {
        if (solde_initial < 0) throw std::invalid_argument("Solde initial négatif interdit");
    }
    virtual ~Compte() = default; // destructeur virtuel : suppression correcte via une base

    const std::string& titulaire() const { return titulaire_; }
    long solde() const { return solde_centimes_; }

    void deposer(long montant) {
        if (montant <= 0) throw std::invalid_argument("Montant invalide");
        solde_centimes_ += montant;
    }
    void retirer(long montant) {
        if (montant <= 0 || montant > solde_centimes_) throw std::invalid_argument("Retrait impossible");
        solde_centimes_ -= montant;
    }
    virtual long frais_mensuels() const = 0; // abstraction : pas d'instance de Compte directement

    friend std::ostream& operator<<(std::ostream& os, const Compte& c) {
        return os << c.titulaire_ << " : " << c.solde_centimes_ << " centimes";
    }
};

class CompteEpargne final : public Compte {
public:
    using Compte::Compte;
    void ajouter_interets() { deposer(static_cast<long>(solde() * 0.02)); }
    long frais_mensuels() const override { return 0; }
};

class CompteCourant final : public Compte {
public:
    using Compte::Compte;
    long frais_mensuels() const override { return 50000; } // 500 FCFA en centimes
};

class Agence {
    std::string nom_;
    std::vector<std::unique_ptr<Compte>> comptes_; // propriété unique : pas de fuite, pas de double suppression

public:
    explicit Agence(std::string nom) : nom_(std::move(nom)) {}
    void ouvrir(std::unique_ptr<Compte> compte) { comptes_.push_back(std::move(compte)); }

    void transferer(Compte& src, Compte& dst, long montant) {
        if (&src == &dst || montant <= 0) throw std::invalid_argument("Transfert invalide");
        if (montant > src.solde()) throw std::invalid_argument("Solde insuffisant : aucun mouvement");
        src.retirer(montant);
        dst.deposer(montant);
    }
    long total() const {
        long t = 0;
        for (const auto& c : comptes_) t += c->solde();
        return t;
    }
};

int main() {
    Agence agence("Banque Démo");
    auto epargne = std::make_unique<CompteEpargne>("Awa Koné", 10000000L);
    auto courant = std::make_unique<CompteCourant>("Jean Todjo", 5000000L);
    CompteEpargne* epargne_ptr = epargne.get();
    CompteCourant* courant_ptr = courant.get();
    agence.ouvrir(std::move(epargne));
    agence.ouvrir(std::move(courant));

    epargne_ptr->deposer(2500000);
    epargne_ptr->ajouter_interets();
    courant_ptr->retirer(1000000);
    agence.transferer(*courant_ptr, *epargne_ptr, 500000);

    std::cout << *epargne_ptr << "\n"; // emprunt après move : à éviter en vrai code, voir la leçon
    std::cout << *courant_ptr << "\n";
    std::cout << "Total : " << agence.total() << "\n";

    assert(epargne_ptr->solde() == 13250000L);
    assert(courant_ptr->solde() == 3500000L);
    std::cout << "banque.cpp : assertions OK\n";
    return 0;
}
