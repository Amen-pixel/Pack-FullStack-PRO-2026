import { fireEvent, render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';

import App from './App';

// On simule le réseau : le test ne dépend jamais d'un vrai serveur.
const produits = [
  { id: '1', nom: 'Clavier mécanique', prixCentimes: 4500000, categorie: 'Informatique', description: 'Switchs bleus' },
  { id: '2', nom: 'Souris', prixCentimes: 1500000, categorie: 'Informatique', description: 'Sans fil' },
];

beforeEach(() => {
  vi.stubGlobal('fetch', vi.fn(async () => ({
    ok: true,
    json: async () => produits,
  })));
});

describe('Catalogue', () => {
  it('affiche les produits après le chargement', async () => {
    render(<App />);
    expect(await screen.findByText('Clavier mécanique')).toBeTruthy();
    expect(screen.getByText('Souris')).toBeTruthy();
  });

  it('filtre par recherche et met à jour le panier', async () => {
    render(<App />);
    await screen.findByText('Clavier mécanique');
    fireEvent.change(screen.getByLabelText(/Rechercher/), { target: { value: 'souris' } });
    expect(screen.queryByText('Clavier mécanique')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Ajouter au panier' }));
    expect(screen.getByText(/Panier :/)).toBeTruthy();
  });
});
