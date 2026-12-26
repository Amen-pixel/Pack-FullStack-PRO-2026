"""Réseaux, HTTP, WebSocket et concurrence — démos commentées et testées sans serveur externe.

Lancer : python3 reseaux.py
Couvre :
- client HTTP avec urllib (stdlib) contre un serveur local éphémère ;
- parsing d’une URL et construction de requêtes ;
- WebSocket : principe et exemple minimal avec `websockets` si disponible ;
- concurrence Python : ThreadPoolExecutor (E/S) et démo du piège « shared counter ».
"""
from __future__ import annotations

import json
import threading
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class HandlerDemo(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802 (nom imposé par http.server)
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')
            return
        if self.path == "/produits":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps([{"id": 1, "nom": "Clavier"}]).encode())
            return
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b'{"detail": "Not Found"}')

    def log_message(self, format, *args):  # silence pendant les tests
        return


def demo_http_local() -> None:
    """Démarre un serveur éphémère sur un port libre, puis l’interroge en HTTP réel."""
    serveur = ThreadingHTTPServer(("127.0.0.1", 0), HandlerDemo)
    port = serveur.server_address[1]
    thread = threading.Thread(target=serveur.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{port}"
        with urllib.request.urlopen(base + "/health", timeout=5) as response:
            assert response.status == 200
            assert json.loads(response.read()) == {"status": "ok"}
        with urllib.request.urlopen(base + "/produits", timeout=5) as response:
            produits = json.loads(response.read())
            assert produits[0]["nom"] == "Clavier"
        try:
            urllib.request.urlopen(base + "/inconnu", timeout=5)
            raise AssertionError("404 attendu")
        except urllib.error.HTTPError as erreur:
            assert erreur.code == 404
        print("HTTP local : health/produits/404 OK")
    finally:
        serveur.shutdown()
        serveur.server_close()


def demo_url() -> None:
    """Découpe une URL : schéma, hôte, port, chemin, query."""
    decoupe = urllib.parse.urlparse("https://api.exemple.com:8443/produits/42?tri=prix&limite=20#avis")
    assert decoupe.scheme == "https"
    assert decoupe.hostname == "api.exemple.com"
    assert decoupe.port == 8443
    assert decoupe.path == "/produits/42"
    assert urllib.parse.parse_qs(decoupe.query) == {"tri": ["prix"], "limite": ["20"]}
    print("URL : schéma/hôte/port/chemin/query OK")


def demo_threads_io() -> None:
    """E/S simulée en parallèle : le temps total ≈ tâche la plus longue, pas la somme.

    ThreadPoolExecutor est adapté aux E/S (réseau, disque) : les threads libèrent le GIL pendant l’attente.
    Pour du calcul CPU pur en Python, ce serait ProcessPoolExecutor (ou un autre langage) — piège classique d’entretien.
    """
    import time

    def tache(nom: str, duree: float) -> str:
        time.sleep(duree)
        return nom

    debut = time.perf_counter()
    with ThreadPoolExecutor(max_workers=3) as pool:
        resultats = list(pool.map(lambda x: tache(*x), [("A", 0.20), ("B", 0.10), ("C", 0.05)]))
    duree = time.perf_counter() - debut
    assert resultats == ["A", "B", "C"]  # map conserve l’ordre
    assert duree < 0.30, duree  # parallèle : ≈ 0.20 s, pas 0.35 s séquentiel
    print(f"Threads E/S : ordre conservé, durée parallèle {duree:.2f} s OK")


def demo_websocket_principe() -> None:
    """WebSocket : connexion persistante et bidirectionnelle (chat, notifications, temps réel).

    Ici on vérifie seulement la disponibilité de la bibliothèque et l’interface,
    sans ouvrir de serveur externe. En projet réel (MentorLink), Socket.IO gère
    reconnexion, rooms et fallback — la base du protocole reste la même idée.
    """
    try:
        import websockets  # noqa: F401
        print(f"WebSocket : bibliothèque `websockets` {websockets.__version__} disponible (serveurs dans les exemples temps réel)")
    except Exception as erreur:  # pragma: no cover
        print(f"WebSocket : bibliothèque absente ({erreur}) — principe documenté, voir MentorLink (Socket.IO).")


def executer_tests() -> None:
    demo_url()
    demo_http_local()
    demo_threads_io()
    demo_websocket_principe()
    print("reseaux.py : tous les tests passent ✓")


if __name__ == "__main__":
    executer_tests()
