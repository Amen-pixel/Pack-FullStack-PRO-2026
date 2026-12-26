"""Sécurité pratique — hashing, HMAC, requêtes paramétrées, validation d’entrées.

Lancer : python3 securite.py
Règles qui reviennent dans TOUS les projets du pack :
- ne jamais stocker un mot de passe en clair ;
- ne jamais concaténer une saisie dans du SQL ou du HTML ;
- ne jamais mettre de secret dans le frontend ou dans Git.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import sqlite3


def hacher_mot_de_passe(mot_de_passe: str, sel: bytes | None = None) -> tuple[str, str]:
    """Retourne (sel hex, empreinte hex) avec PBKDF2-HMAC-SHA256.

    Le sel est unique par utilisateur : deux comptes avec le même mot de passe
    n’ont pas la même empreinte. Les itérations rendent l’inversion coûteuse.
    En production Laravel/FastAPI, utilise la fonction native du framework (bcrypt/argon2)
    plutôt que de réinventer un schéma — ici, l’objectif est de COMPRENDRE le principe.
    """
    if sel is None:
        sel = secrets.token_bytes(16)
    empreinte = hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode(), sel, 310_000)
    return sel.hex(), empreinte.hex()


def verifier_mot_de_passe(mot_de_passe: str, sel_hex: str, empreinte_hex: str) -> bool:
    """Compare en temps constant (compare_digest) pour ne pas fuiter par le temps de réponse."""
    _, candidat = hacher_mot_de_passe(mot_de_passe, bytes.fromhex(sel_hex))
    return hmac.compare_digest(candidat, empreinte_hex)


def jeton_signe(secret: str, message: str) -> str:
    """HMAC-SHA256 : signature d’un message avec une clé secrète serveur.

    C’est le principe derrière les jetons signés (JWT HS256, cookies signés) :
    le serveur vérifie la signature sans stocker chaque jeton émis.
    """
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()


def demo_sql_parametre() -> None:
    """Injection SQL : la version paramétrée traite l’attaque comme une simple donnée."""
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute("CREATE TABLE utilisateurs (id INTEGER PRIMARY KEY, email TEXT UNIQUE)")
    con.execute("INSERT INTO utilisateurs (email) VALUES (?)", ("awa@exemple.com",))

    attaque = "' OR '1'='1"
    # Paramétré : cherche littéralement cette chaîne (absente) -> aucune ligne.
    ligne = con.execute("SELECT * FROM utilisateurs WHERE email = ?", (attaque,)).fetchone()
    assert ligne is None

    ligne_ok = con.execute(
        "SELECT * FROM utilisateurs WHERE email = ?", ("awa@exemple.com",)
    ).fetchone()
    assert ligne_ok is not None and ligne_ok["email"] == "awa@exemple.com"
    con.close()
    print("SQL paramétré : injection neutralisée OK")


def demo_validation_entrees() -> None:
    """Valider aux frontières : types, plages, longueurs — avant tout traitement."""
    def prix_valide(valeur) -> bool:
        return isinstance(valeur, int) and not isinstance(valeur, bool) and valeur >= 0

    assert prix_valide(4500000)
    assert not prix_valide(-1)
    assert not prix_valide("45000")  # une chaîne arrivée du réseau n’est pas un nombre
    assert not prix_valide(True)     # bool est un sous-type d’int en Python : piège classique
    print("Validation d’entrées : OK")


def executer_tests() -> None:
    sel, empreinte = hacher_mot_de_passe("mot-de-passe-demo-123")
    assert verifier_mot_de_passe("mot-de-passe-demo-123", sel, empreinte)
    assert not verifier_mot_de_passe("mauvais-mot-de-passe", sel, empreinte)
    # Deux hachages du même mot de passe diffèrent (sel aléatoire) — comportement attendu.
    sel2, empreinte2 = hacher_mot_de_passe("mot-de-passe-demo-123")
    assert sel != sel2 and empreinte != empreinte2

    signature = jeton_signe("secret-de-demo-a-changer", "user:42")
    assert jeton_signe("secret-de-demo-a-changer", "user:42") == signature
    assert jeton_signe("autre-secret", "user:42") != signature

    demo_sql_parametre()
    demo_validation_entrees()
    print("securite.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
