import { useMemo, useState } from 'react';

/**
 * Mini-application de dépenses — lis-la, lance-la, puis modifie-la.
 * Points à expliquer en entretien :
 * - le filtrage est-il un state ou un calcul dérivé ? (ici : calcul dérivé avec useMemo)
 * - pourquoi les montants sont stockés en centimes entiers ?
 */
interface Depense {
  id: string;
  libelle: string;
  /** Montant en centimes (évite les erreurs d'arrondi des flottants). */
  montantCentimes: number;
  categorie: string;
}

const CATEGORIES = ['Logement', 'Transport', 'Alimentation', 'Divers'] as const;

export function totalParCategorie(depenses: Depense[]): Record<string, number> {
  const totaux: Record<string, number> = {};
  for (const d of depenses) {
    totaux[d.categorie] = (totaux[d.categorie] ?? 0) + d.montantCentimes;
  }
  return totaux;
}

export function formatEuros(centimes: number): string {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(
    centimes / 100,
  );
}

export default function App() {
  const [depenses, setDepenses] = useState<Depense[]>([]);
  const [libelle, setLibelle] = useState('');
  const [montant, setMontant] = useState('');
  const [categorie, setCategorie] = useState<string>(CATEGORIES[0]);

  const totaux = useMemo(() => totalParCategorie(depenses), [depenses]);
  const totalGeneral = depenses.reduce((somme, d) => somme + d.montantCentimes, 0);

  function ajouter(event: React.FormEvent) {
    event.preventDefault();
    const valeur = Number(montant.replace(',', '.'));
    if (!libelle.trim() || !Number.isFinite(valeur) || valeur <= 0) return;
    setDepenses((prev) => [
      ...prev,
      {
        id: crypto.randomUUID(),
        libelle: libelle.trim(),
        montantCentimes: Math.round(valeur * 100),
        categorie,
      },
    ]);
    setLibelle('');
    setMontant('');
  }

  return (
    <main style={{ fontFamily: 'system-ui', maxWidth: 560, margin: '2rem auto', padding: '0 1rem' }}>
      <h1>Mes dépenses</h1>

      <form onSubmit={ajouter} style={{ display: 'flex', gap: '.5rem', flexWrap: 'wrap' }}>
        <label>
          Libellé{' '}
          <input value={libelle} onChange={(e) => setLibelle(e.target.value)} required />
        </label>
        <label>
          Montant (€){' '}
          <input
            value={montant}
            onChange={(e) => setMontant(e.target.value)}
            inputMode="decimal"
            required
          />
        </label>
        <label>
          Catégorie{' '}
          <select value={categorie} onChange={(e) => setCategorie(e.target.value)}>
            {CATEGORIES.map((c) => (
              <option key={c} value={c}>
                {c}
              </option>
            ))}
          </select>
        </label>
        <button type="submit">Ajouter</button>
      </form>

      {depenses.length === 0 ? (
        <p>Aucune dépense pour le moment.</p>
      ) : (
        <>
          <ul>
            {depenses.map((d) => (
              <li key={d.id}>
                {d.libelle} — {d.categorie} — {formatEuros(d.montantCentimes)}{' '}
                <button
                  type="button"
                  onClick={() => setDepenses((prev) => prev.filter((x) => x.id !== d.id))}
                >
                  Supprimer
                </button>
              </li>
            ))}
          </ul>
          <p>
            <strong>Total : {formatEuros(totalGeneral)}</strong>
          </p>
          <ul>
            {Object.entries(totaux).map(([cat, somme]) => (
              <li key={cat}>
                {cat} : {formatEuros(somme)}
              </li>
            ))}
          </ul>
        </>
      )}
    </main>
  );
}
