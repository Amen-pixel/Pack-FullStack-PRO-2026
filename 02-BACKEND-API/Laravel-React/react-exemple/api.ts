/**
 * Client API minimal mais propre :
 * - une seule base URL (variable d'environnement Vite),
 * - le token est lu au moment de l'appel (pas stocké en dur),
 * - erreurs HTTP transformées en Error lisible (message du serveur si présent).
 */
const BASE_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000/api';

async function requete<T>(chemin: string, init: RequestInit = {}): Promise<T> {
  const token = localStorage.getItem('token'); // démo : en production, cookie HttpOnly préférable
  const reponse = await fetch(BASE_URL + chemin, {
    ...init,
    headers: {
      'Content-Type': 'application/json',
      Accept: 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...init.headers,
    },
  });

  if (!reponse.ok) {
    // Laravel renvoie { message, errors } en cas d'échec de validation (422).
    let message = `Erreur ${reponse.status}`;
    try {
      const corps = await reponse.json();
      message = corps.message ?? message;
    } catch { /* réponse sans JSON : on garde le message générique */ }
    throw new Error(message);
  }

  return (await reponse.json()) as T;
}

export interface Produit {
  id: number;
  nom: string;
  prix: string; // DECIMAL renvoyé en string par Laravel : à convertir avant calcul
  stock: number;
  categorie: string;
}

export const apiProduits = {
  liste: () => requete<{ data: Produit[] }>('/produits'),
  creer: (produit: Omit<Produit, 'id'>) =>
    requete<Produit>('/produits', { method: 'POST', body: JSON.stringify(produit) }),
  supprimer: (id: number) =>
    requete<{ message: string }>(`/produits/${id}`, { method: 'DELETE' }),
};
