// ownership.rs — propriété, emprunts et Result en Rust (sans Cargo, rustc seul).
// Compilation : rustc -O ownership.rs -o ownership_rs && ./ownership_rs
// Les trois règles que le compilateur vérifie AVANT l'exécution :
// 1. chaque valeur a exactement un propriétaire ;
// 2. déplacer une valeur invalide son ancien accès ;
// 3. emprunts : soit plusieurs lectures, soit une seule écriture — jamais les deux.

#[derive(Debug, Clone)]
struct Compte {
    titulaire: String,
    solde_centimes: i64,
}

impl Compte {
    fn nouveau(titulaire: &str, solde: i64) -> Result<Self, &'static str> {
        if solde < 0 {
            return Err("solde négatif interdit");
        }
        Ok(Self { titulaire: titulaire.to_string(), solde_centimes: solde })
    }

    fn deposer(&mut self, montant: i64) -> Result<(), &'static str> {
        if montant <= 0 {
            return Err("montant invalide");
        }
        self.solde_centimes += montant;
        Ok(())
    }

    fn retirer(&mut self, montant: i64) -> Result<(), &'static str> {
        if montant <= 0 || montant > self.solde_centimes {
            return Err("retrait impossible");
        }
        self.solde_centimes -= montant;
        Ok(())
    }
}

fn transferer(source: &mut Compte, destination: &mut Compte, montant: i64) -> Result<(), &'static str> {
    if montant <= 0 || montant > source.solde_centimes {
        return Err("transfert impossible");
    }
    source.retirer(montant)?;
    destination.deposer(montant)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut awa = Compte::nouveau("Awa Koné", 10_000_000)?;
    let mut jean = Compte::nouveau("Jean Todjo", 5_000_000)?;

    // Emprunt lecture seule : awa reste utilisable après l'appel (pas de déplacement).
    println!("Avant : {} ({} centimes)", awa.titulaire, awa.solde_centimes);

    awa.deposer(2_500_000)?;
    jean.retirer(1_000_000)?;
    transferer(&mut jean, &mut awa, 500_000)?;

    assert_eq!(awa.solde_centimes, 13_000_000);
    assert_eq!(jean.solde_centimes, 3_500_000);

    // Clone : copie explicite et assumée (une copie coûte de la mémoire, le compilateur le sait).
    let copie = awa.clone();
    assert_eq!(copie.solde_centimes, awa.solde_centimes);

    println!("ownership.rs : propriété/emprunts/Result OK");
    Ok(())
}
