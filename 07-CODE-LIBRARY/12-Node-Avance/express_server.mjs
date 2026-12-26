// express_server.mjs — mini-serveur HTTP avec le module natif `http` de Node (zéro dépendance).
// Lancer : node express_server.mjs   (puis curl http://127.0.0.1:4010/health dans un autre terminal)
// Pourquoi pas Express ici : ce fichier montre CE QUE Express encapsule (routing, parsing JSON,
// codes HTTP, body stream). Une fois compris, Express/Laravel/FastAPI deviennent des variations du même thème.
import http from 'node:http';

const produits = [
  { id: 1, nom: 'Clavier', prixCentimes: 4500000, stock: 3 },
  { id: 2, nom: 'Souris', prixCentimes: 1500000, stock: 0 },
];

function envoyerJson(res, statut, corps) {
  res.writeHead(statut, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(corps));
}

const serveur = http.createServer((req, res) => {
  const url = new URL(req.url ?? '/', 'http://127.0.0.1');

  if (req.method === 'GET' && url.pathname === '/health') {
    return envoyerJson(res, 200, { status: 'ok' });
  }

  if (req.method === 'GET' && url.pathname === '/produits') {
    return envoyerJson(res, 200, produits);
  }

  const matchProduit = url.pathname.match(/^\/produits\/(\d+)$/);
  if (req.method === 'GET' && matchProduit) {
    const id = Number(matchProduit[1]);
    const produit = produits.find((p) => p.id === id);
    if (!produit) return envoyerJson(res, 404, { detail: 'Produit introuvable' });
    return envoyerJson(res, 200, produit);
  }

  if (req.method === 'POST' && url.pathname === '/produits') {
    // Le corps arrive en morceaux (stream) : on accumule, puis on parse en une fois.
    let morceau = '';
    req.on('data', (partie) => { morceau += partie; });
    req.on('end', () => {
      let donnees;
      try {
        donnees = JSON.parse(morceau || '{}');
      } catch {
        return envoyerJson(res, 400, { detail: 'JSON invalide' });
      }
      if (typeof donnees.nom !== 'string' || !donnees.nom.trim() || !(donnees.prixCentimes >= 0)) {
        return envoyerJson(res, 422, { detail: 'Données invalides : nom requis, prix >= 0' });
      }
      const nouveau = {
        id: Math.max(0, ...produits.map((p) => p.id)) + 1,
        nom: donnees.nom,
        prixCentimes: donnees.prixCentimes,
        stock: donnees.stock ?? 0,
      };
      produits.push(nouveau);
      return envoyerJson(res, 201, nouveau); // 201 = ressource créée (contrat REST)
    });
    return undefined;
  }

  return envoyerJson(res, 404, { detail: 'Route introuvable' });
});

const port = Number(process.env.PORT ?? 4010);
serveur.listen(port, '127.0.0.1', () => {
  console.log(`Serveur démo sur http://127.0.0.1:${port} (Ctrl+C pour arrêter)`);
});
