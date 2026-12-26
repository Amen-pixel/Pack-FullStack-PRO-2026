import { useEffect, useMemo, useState } from 'react';

/**
 * Catalogue produits — projet fil rouge du Module 1.
 *
 * Idées à savoir expliquer :
 * 1. `produits` + `statut` sont les seules sources de vérité (state).
 * 2. `resultats` est DÉRIVÉ (filtré) depuis les produits : on ne le stocke pas.
 * 3. `useEffect` charge les données une fois, avec nettoyage (ignore la réponse si démonté).
 * 4. Les 4 états d'écran sont toujours gérés : chargement / erreur / vide / contenu.
 */
export interface Produit {
  id: string;
  nom: string;
  prixCentimes: number; // centimes entiers : pas d'erreur d'arrondi
  categorie: string;
  description: string;
}

type StatutChargement = 'chargement' | 'ok' | 'erreur';

function formatPrix(centimes: number): string {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'XOF' }).format(centimes / 100);
}

export default function App() {
  const [produits, setProduits] = useState<Produit[]>([]);
  const [statut, setStatut] = useState<StatutChargement>('chargement');
  const [recherche, setRecherche] = useState('');
  const [categorie, setCategorie] = useState('Toutes');
  const [panier, setPanier] = useState<Record<string, number>>({}); // id -> quantité
  const [selectionne, setSelectionne] = useState<Produit | null>(null);

  // Chargement unique au montage. En projet réel : fetch('/api/produits') avec AbortSignal.
  useEffect(() => {
    let annule = false;
    (async () => {
      try {
        const reponse = await fetch('/api/produits.json');
        if (!reponse.ok) throw new Error('HTTP ' + reponse.status);
        const donnees = (await reponse.json()) as Produit[];
        if (!annule) { setProduits(donnees); setStatut('ok'); }
      } catch {
        if (!annule) setStatut('erreur');
      }
    })();
    return () => { annule = true; }; // nettoyage : on ignore une réponse arrivée trop tard
  }, []);

  const categories = useMemo(
    () => ['Toutes', ...new Set(produits.map((p) => p.categorie))],
    [produits],
  );

  // Filtrage DÉRIVÉ : recalculé à chaque changement de recherche/catégorie, jamais stocké.
  const resultats = useMemo(() => {
    const q = recherche.trim().toLowerCase();
    return produits.filter((p) =>
      (categorie === 'Toutes' || p.categorie === categorie) &&
      (!q || p.nom.toLowerCase().includes(q) || p.description.toLowerCase().includes(q)),
    );
  }, [produits, recherche, categorie]);

  const totalPanier = Object.entries(panier).reduce((somme, [id, qte]) => {
    const produit = produits.find((p) => p.id === id);
    return somme + (produit ? produit.prixCentimes * qte : 0);
  }, 0);

  function ajouterAuPanier(produit: Produit) {
    setPanier((prev) => ({ ...prev, [produit.id]: (prev[produit.id] ?? 0) + 1 }));
  }

  return (
    <main style={{ fontFamily: 'system-ui', maxWidth: 900, margin: '2rem auto', padding: '0 1rem' }}>
      <h1>Catalogue</h1>

      <div style={{ display: 'flex', gap: '.75rem', flexWrap: 'wrap', marginBottom: '1rem' }}>
        <label>
          Rechercher{' '}
          <input value={recherche} onChange={(e) => setRecherche(e.target.value)} placeholder="Nom, description…" />
        </label>
        <label>
          Catégorie{' '}
          <select value={categorie} onChange={(e) => setCategorie(e.target.value)}>
            {categories.map((c) => <option key={c} value={c}>{c}</option>)}
          </select>
        </label>
        <span>Panier : {formatPrix(totalPanier)}</span>
      </div>

      {statut === 'chargement' && <p aria-live="polite">Chargement du catalogue…</p>}
      {statut === 'erreur' && (
        <p role="alert">Impossible de charger les produits. Vérifiez la connexion puis rechargez la page.</p>
      )}

      {statut === 'ok' && resultats.length === 0 && (
        <p>Aucun produit ne correspond à ces critères. Élargissez la recherche.</p>
      )}

      {statut === 'ok' && (
        <ul style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))', gap: '1rem', listStyle: 'none', padding: 0 }}>
          {resultats.map((produit) => (
            <li key={produit.id} style={{ border: '1px solid #ddd', borderRadius: '1rem', padding: '1rem' }}>
              <h2 style={{ fontSize: '1.05rem' }}>{produit.nom}</h2>
              <p>{produit.description}</p>
              <p><strong>{formatPrix(produit.prixCentimes)}</strong> · {produit.categorie}</p>
              <div style={{ display: 'flex', gap: '.5rem' }}>
                <button type="button" onClick={() => ajouterAuPanier(produit)}>Ajouter au panier</button>
                <button type="button" onClick={() => setSelectionne(produit)}>Détails</button>
              </div>
            </li>
          ))}
        </ul>
      )}

      {selectionne && (
        <section aria-label="Détail produit" style={{ border: '2px solid #2563eb', borderRadius: '1rem', padding: '1rem', marginTop: '1rem' }}>
          <h2>{selectionne.nom}</h2>
          <p>{selectionne.description}</p>
          <p>{formatPrix(selectionne.prixCentimes)} · {selectionne.categorie}</p>
          <button type="button" onClick={() => setSelectionne(null)}>Fermer</button>
        </section>
      )}
    </main>
  );
}
