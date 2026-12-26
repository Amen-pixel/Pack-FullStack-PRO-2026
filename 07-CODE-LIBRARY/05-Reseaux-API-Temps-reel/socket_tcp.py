"""Socket TCP minimal — écouter, accepter, envoyer/recevoir, fermer proprement.

Lancer : python3 socket_tcp.py
Un socket est l’extrémité d’une conversation réseau identifiée par (IP, port).
TCP garantit l’ordre et la livraison ; UDP (non couvert ici) préfère la vitesse à la fiabilité.
Ce fichier montre le cycle complet en local, sans serveur externe.
"""
from __future__ import annotations

import socket
import threading


def echo_serveur(port_partage: list[int], pret: threading.Event) -> None:
    """Thread serveur : écoute, accepte UN client, renvoie ce qu’il reçoit en majuscules."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serveur:
        serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        serveur.bind(("127.0.0.1", 0))  # port 0 = le système choisit un port libre
        port_partage.append(serveur.getsockname()[1])
        serveur.listen(1)
        pret.set()
        connexion, _adresse = serveur.accept()
        with connexion:
            donnees = connexion.recv(4096)
            connexion.sendall(donnees.upper())


def executer_tests() -> None:
    port: list[int] = []
    pret = threading.Event()
    fil = threading.Thread(target=echo_serveur, args=(port, pret), daemon=True)
    fil.start()
    assert pret.wait(timeout=5)

    with socket.create_connection(("127.0.0.1", port[0]), timeout=5) as client:
        client.sendall(b"bonjour")
        recu = client.recv(4096)
    assert recu == b"BONJOUR"
    fil.join(timeout=5)
    print("Socket TCP : connexion, envoi, réception, fermeture OK ✓")


if __name__ == "__main__":
    executer_tests()
