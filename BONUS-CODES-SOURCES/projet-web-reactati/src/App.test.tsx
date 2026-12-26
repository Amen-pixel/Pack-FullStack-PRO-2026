import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import App from './App';
import { totalParCategorie } from './App';

describe('totalParCategorie', () => {
  it('additionne en centimes sans erreur flottante', () => {
    const totaux = totalParCategorie([
      { id: '1', libelle: 'A', montantCentimes: 10, categorie: 'Divers' },
      { id: '2', libelle: 'B', montantCentimes: 20, categorie: 'Divers' },
    ]);
    expect(totaux['Divers']).toBe(30);
  });
});

describe('App', () => {
  it('ajoute une dépense et affiche le total', () => {
    render(<App />);
    fireEvent.change(screen.getByLabelText(/Libellé/), { target: { value: 'Café' } });
    fireEvent.change(screen.getByLabelText(/Montant/), { target: { value: '2,50' } });
    fireEvent.click(screen.getByRole('button', { name: 'Ajouter' }));
    expect(screen.getByText(/Café/)).toBeTruthy();
    expect(screen.getByText(/2,50/)).toBeTruthy();
  });
});
