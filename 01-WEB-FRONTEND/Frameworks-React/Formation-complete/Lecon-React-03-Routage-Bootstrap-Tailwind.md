# React — Leçon 03 : routage, Bootstrap vs Tailwind, Angular en comparaison

## 1. Routage (React Router)
Une SPA a plusieurs écrans sans recharger la page. Le routeur mappe URL → composant :

```tsx
import { BrowserRouter, Routes, Route, Link, Navigate } from 'react-router-dom';

function App() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Accueil</Link>
        <Link to="/produits">Produits</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Accueil />} />
        <Route path="/produits" element={<Produits />} />
        <Route path="/produits/:id" element={<DetailProduit />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}
```
- **Paramètres d'URL** (`/produits/:id`) : lisibles via `useParams()` — pour une fiche détail.
- **Gardes de route** : un composant wrapper qui vérifie la session et redirige vers `/connexion` si besoin (même principe que `guardSpace` dans ton Talent Engine : sémantique « où doit aller cet utilisateur ? » centralisée, testée).
- Éviter les `window.location.href = …` manuels : ils rechargent toute l'app et cassent le retour arrière.

## 2. Bootstrap vs Tailwind (choisir, et le justifier)
| Critère | Bootstrap | Tailwind |
|---|---|---|
| Idée | Composants prêts (navbar, modale, toast) | Classes utilitaires atomiques (`flex gap-4 rounded-xl`) |
| Design | Look reconnaissable, à personnaliser | Sur mesure, cohérent avec un design system |
| Vitesse de démarrage | Très rapide | Rapide une fois la config en place |
| CSS custom | Peu | Quasi aucun (tout en classes) |

En entretien : « Bootstrap pour livrer vite et standard ; Tailwind quand on a un design system et qu'on veut du sur-mesure sans écrire de CSS. » Les deux se défendent — l'important est le critère énoncé.

## 3. Angular (à connaître sans le pratiquer ici)
Framework complet TypeScript (DI, formulaires réactifs, RxJS) très structuré, fort en entreprise.
Différence clé avec React : Angular impose l'architecture ; React impose seulement le rendu, tu composes le reste.
Être capable de cette comparaison suffit pour un poste React ; l'inverse serait vrai pour un poste Angular.

## 4. À toi
1. Ajoute le routage au projet catalogue : `/` (liste) + `/produits/:id` (détail réel lu depuis l'état).
2. Ajoute une garde : la page détail redirige vers la liste si l'id est inconnu.
3. Remplace 3 styles inline par des classes Bootstrap OU Tailwind (choisis-en un, justifie en 2 phrases).

## Critère de réussite
Navigation arrière/avant fiable, URLs partageables (copier-coller l'URL d'un produit = ouvrir ce produit), aucun rechargement parasite.
