// Banque en Rust — ownership, borrowing et Result : la sécurité mémoire sans garbage collector.
// Compilation : rustc -O banque.rs -o banque_rs && ./banque_rs
// Idée centrale d'entretien : Rust vérifie à la compilation qu'une valeur a UN propriétaire,
// qu'on ne peut pas l'utiliser après déplacement, ni emprunter en écriture pendant qu'on la lit.

#[derive(Debug)]
struct Compte {
    titulaire: String,
    solde_centimes: i64,
}

impl Compte {
    fn nouveau(titulaire: &str, solde_initial: i64) -> Result<Self, &'static str> {
        if solde_initial < 0 {
            return Err("Solde initial négatif interdit");
        }
        Ok(Self {
            titulaire: titulaire.to_string(),
            solde_centimes: solde_initial,
        })
    }

    fn deposer(&mut self, montant: i64) -> Result<(), &'static str> {
        if montant <= 0 {
            return Err("Montant invalide");
        }
        self.solde_centimes += montant;
        Ok(())
    }

    fn retirer(&mut self, montant: i64) -> Result<(), &'static str> {
        if montant <= 0 || montant > self.solde_centimes {
            return Err("Retrait impossible");
        }
        self.solde_centimes -= montant;
        Ok(())
    }
}

fn transferer(source: &mut Compte, destination: &mut Compte, montant: i64) -> Result<(), &'static str> {
    // On vérifie d'abord : aucune mutation si le transfert est impossible.
    if montant <= 0 || montant > source.solde_centimes {
        return Err("Transfert impossible");
    }
    source.retirer(montant)?;
    destination.deposer(montant)
    // Nota : source et destination sont deux emprunts mutables distincts.
    // Si c'étaient les mêmes comptes, Rust l'empêcherait à la compilation
    // dès qu'on tenterait d'emprunter deux fois en écriture — d'où la vérification ci-dessus via les soldes.
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut awa = Compte::nouveau("Awa Koné", 10_000_000)?;
    let mut jean = Compte::nouveau("Jean Todjo", 5_000_000)?;

    awa.deposer(2_500_000)?;
    // Intérêts 2 % : on repasse par deposer() pour garder une seule validation.
    awa.deposer(awa.solde_centimes * 2 / 100)?;
    jean.retirer(1_000_000)?;
    transferer(&mut jean, &mut awa, 500_000)?;

    println!("{} : {} centimes", awa.titulaire, awa.solde_centimes);   // attendu 13250000
    println!("{} : {} centimes", jean.titulaire, jean.solde_centimes); // attendu 3500000

    assert_eq!(awa.solde_centimes, 13_250_000);
    assert_eq!(jean.solde_centimes, 3_500_000);

    // Erreur gérée proprement, pas de panique :
    match awa.retirer(999_999_999) {
        Ok(()) => panic!("Le retrait impossible aurait dû échouer"),
        Err(message) => println!("Erreur correctement gérée : {message}"),
    }

    println!("banque.rs : assertions OK");
    Ok(())
}
