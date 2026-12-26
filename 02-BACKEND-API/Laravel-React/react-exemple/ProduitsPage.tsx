import { useCallback, useEffect, useState } from 'react';

import { apiProduits, type Produit } from './api';

/**
 * Page produits complète : chargement, erreur, liste, création, suppression.
 * C'est le patron à réutiliser pour n'importe quel écran CRUD.
 */
export default function ProduitsPage() {
  const [produits, setProduits] = useState<Produit[]>([]);
  const [chargement, setChargement] = useState(true);
  const [erreur, setErreur] = useState<string | null>(null);
  const [nom, setNom] = useState('');
  const [prix, setPrix] = useState('');

  const recharger = useCallback(async () => {
    setChargement(true);
    setErreur(null);
    try {
      const reponse = await apiProduits.liste();
      setProduits(reponse.data);
    } catch (e) {
      setErreur(e instanceof Error ? e.message : 'Erreur inconnue');
    } finally {
      setChargement(false);
    }
  }, []);

  useEffect(() => { void recharger(); }, [recharger]);

  async function creer(event: React.FormEvent) {
    event.preventDefault();
    try {
      await apiProduits.creer({ nom, prix, stock: 0, categorie: 'Divers' });
      setNom(''); setPrix('');
      await recharger(); // source de vérité = le serveur
    } catch (e) {
      setErreur(e instanceof Error ? e.message : 'Création impossible');
    }
  }

  async function supprimer(id: number) {
    try {
      await apiProduits.supprimer(id);
      await recharger();
    } catch (e) {
      setErreur(e instanceof Error ? e.message : 'Suppression impossible');
    }
  }

  if (chargement) return <p aria-live="polite">Chargement…</p>;

  return (
    <main>
      <h1>Produits</h1>
      {erreur && <p role="alert">{erreur}</p>}

      <form onSubmit={creer}>
        <label>Nom <input value={nom} onChange={(e) => setNom(e.target.value)} required /></label>
        <label>Prix <input value={prix} onChange={(e) => setPrix(e.target.value)} required inputMode="decimal" /></label>
        <button type="submit">Ajouter</button>
      </form>

      {produits.length === 0 ? (
        <p>Aucun produit pour le moment.</p>
      ) : (
        <ul>
          {produits.map((p) => (
            <li key={p.id}>
              {p.nom} — {p.prix} ({p.categorie}){' '}
              <button type="button" onClick={() => void supprimer(p.id)}>Supprimer</button>
            </li>
          ))}
        </ul>
      )}
    </main>
  );
}
