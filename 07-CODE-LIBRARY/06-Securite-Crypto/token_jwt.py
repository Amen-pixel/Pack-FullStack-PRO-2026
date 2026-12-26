"""JWT HS256 construit à la main — comprendre header.payload.signature avant d’utiliser une librairie.

Lancer : python3 token_jwt.py
Règles rappelées en commentaires :
- le payload n’est PAS chiffré : jamais de secret dedans ;
- la signature (HMAC) prouve l’intégrité et l’origine serveur ;
- l’expiration (`exp`) fait partie du contrat : un jeton expiré est refusé même si la signature est juste.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _b64url_decode(segment: str) -> bytes:
    remplissage = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + remplissage)


def creer_jeton(secret: str, sujet: str, duree_secondes: int = 3600) -> str:
    en_tete = {"alg": "HS256", "typ": "JWT"}
    payload = {"sub": sujet, "iat": int(time.time()), "exp": int(time.time()) + duree_secondes}
    segment1 = _b64url(json.dumps(en_tete, separators=(",", ":")).encode())
    segment2 = _b64url(json.dumps(payload, separators=(",", ":")).encode())
    message = f"{segment1}.{segment2}"
    signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
    return f"{message}.{_b64url(signature)}"


def verifier_jeton(secret: str, jeton: str) -> dict:
    """Vérifie forme, signature (temps constant) puis expiration. Lève ValueError sinon."""
    parties = jeton.split(".")
    if len(parties) != 3:
        raise ValueError("JWT mal formé (3 parties attendues)")
    message = f"{parties[0]}.{parties[1]}"
    signature_attendue = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
    signature_recue = _b64url_decode(parties[2])
    if not hmac.compare_digest(signature_attendue, signature_recue):
        raise ValueError("Signature JWT invalide")
    payload = json.loads(_b64url_decode(parties[1]))
    if int(payload.get("exp", 0)) < int(time.time()):
        raise ValueError("JWT expiré")
    return payload


def executer_tests() -> None:
    secret = "secret-de-demo-a-remplacer-par-une-variable-denvironnement"
    jeton = creer_jeton(secret, "utilisateur-42", duree_secondes=600)
    payload = verifier_jeton(secret, jeton)
    assert payload["sub"] == "utilisateur-42"

    # Mauvais secret -> signature fausse.
    try:
        verifier_jeton("mauvais-secret", jeton)
        raise AssertionError("Un mauvais secret aurait dû être refusé")
    except ValueError:
        pass

    # Jeton expiré (durée négative) -> refus même avec la bonne signature.
    expire = creer_jeton(secret, "utilisateur-42", duree_secondes=-10)
    try:
        verifier_jeton(secret, expire)
        raise AssertionError("Un jeton expiré aurait dû être refusé")
    except ValueError:
        pass

    print("JWT HS256 : création, signature, expiration OK ✓")


if __name__ == "__main__":
    executer_tests()
