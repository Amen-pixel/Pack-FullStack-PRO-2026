# Frameworks modernes — React (composants, état, routage) + Bootstrap/Tailwind

## React : les 3 idées à maîtriser
1. **Composant** = fonction qui retourne du JSX. Props = données entrantes (immutables).
2. **État (state)** = données internes qui déclenchent un re-render quand elles changent.
3. **Effets (`useEffect`)** = synchroniser avec l'extérieur (fetch, abonnement) + **nettoyage** obligatoire.

```tsx
// useState : valeur + fonction pour la changer. Chaque changement re-rend le composant.
const [compteur, setCompteur] = useState(0);

// useEffect : s'exécute après le rendu. Le tableau de dépendances dit QUAND il se relance.
// [] = une fois ; [variable] = à chaque changement de variable.
useEffect(() => {
  const id = setInterval(() => setCompteur(c => c + 1), 1000);
  return () => clearInterval(id); // nettoyage : évite les fuites mémoire / doublons
}, []);
```

## Pièges classiques (questions d'entretien)
- **`key` de liste** : stable et unique (un `id`), jamais l'index si la liste peut être réordonnée/filtrée.
- **État dérivable ≠ state** : si une valeur se calcule depuis d'autres, calcule-la (ex. `useMemo`), ne la stocke pas.
- **Updater fonctionnel** : `setX(prev => …)` quand la nouvelle valeur dépend de l'ancienne (évite les états périmés).
- **Effet sans nettoyage** = listeners/abonnements qui s'accumulent.

## Routage (React Router)
```tsx
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';

<BrowserRouter>
  <nav><Link to="/">Accueil</Link> <Link to="/produits">Produits</Link></nav>
  <Routes>
    <Route path="/" element={<Accueil />} />
    <Route path="/produits" element={<Produits />} />
    <Route path="*" element={<NotFound />} />
  </Routes>
</BrowserRouter>
```
Chaque route = un écran ; le garde de route vérifie la session (voir ton `guardSpace` dans Talent Engine).

## Bootstrap vs Tailwind (choisir vite, en entretien)
- **Bootstrap** : composants prêts (navbar, boutons, modales), classes utilitaires sémantiques.
- **Tailwind** : utilitaires atomiques (`flex`, `gap-4`, `rounded-xl`), design sur mesure, pas de CSS custom.
- Règle : rapidité/standard → Bootstrap ; identité sur mesure → Tailwind (ou tokens de ton design system).

## Angular (en une phrase)
Framework complet (TypeScript, DI, RxJS) très structuré — dominant en entreprise « traditionnelle ».
Tu n'as pas besoin de le pratiquer ici : sois capable d'expliquer *comment il diffère* de React.

## Projet fil rouge (dans ce dossier)
`projet-catalogue/` : catalogue produits avec recherche, état de chargement/erreur/vide,
détail produit, panier simplifié. Lis `src/App.tsx` : chaque fonction est commentée.
But : savoir expliquer le flux complet *donnée → état → affichage → interaction*.
