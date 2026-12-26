# React — Leçon 01 : composants, état, effets (le cœur de React)

## Prérequis : les leçons JS 01→08 terminées (sinon reviens en arrière).
Objectif : écrire un composant React qui affiche, réagit et se synchronise — en sachant expliquer CHAQUE ligne.

## 1. Un composant = une fonction qui retourne du JSX
```tsx
// Props : données entrantes, immuables. L'enfant ne modifie pas ses props.
interface CarteProduitProps {
  nom: string;
  prixCentimes: number;
  onAjouter: () => void; // callback vers le parent (l'enfant ne connaît pas le panier)
}

function CarteProduit({ nom, prixCentimes, onAjouter }: CarteProduitProps) {
  return (
    <article>
      <h3>{nom}</h3>
      <p>{formatPrix(prixCentimes)}</p>
      <button type="button" onClick={onAjouter}>Ajouter au panier</button>
    </article>
  );
}
```
Pourquoi séparer ? Testabilité (tu testes la carte sans le panier), réutilisation, lisibilité. C'est la même séparation que calculs/stockage/affichage en vanilla, en plus explicite.

## 2. L'état : useState
```tsx
const [quantite, setQuantite] = useState(0);
// setQuantite(1) ou setQuantite(q => q + 1) : updater FONCTIONNEL obligatoire
// quand la nouvelle valeur dépend de l'ancienne (évite les états périmés dus à l'asynchrone React).
```
Règles d'or :
- **État minimal** : ne stocke que ce qui ne peut pas être calculé. Le total du panier SE CALCULE (dérivé), il ne se stocke pas.
- **Immutable** : crée de nouveaux objets/tableaux (`setPanier(prev => ({ ...prev, [id]: q + 1 }))`). Muter l'état = React ne re-rend pas = bug invisible.
- **Colocalisation** : l'état vit au niveau le plus bas qui en a besoin ; on le « remonte » (lift state up) seulement quand plusieurs composants le partagent.

## 3. Les effets : useEffect (+ nettoyage)
```tsx
useEffect(() => {
  let annule = false;                       // drapeau : ignore la réponse si le composant est démonté
  (async () => {
    try {
      const r = await fetch('/api/produits');
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const donnees = await r.json();
      if (!annule) setProduits(donnees);
    } catch { if (!annule) setStatut('erreur'); }
  })();
  return () => { annule = true; };          // NETTOYAGE : toujours, pour tout abonnement/écouteur/timer
}, []); // [] = une fois au montage. [dep] = à chaque changement de dep.
```
Questions d'entretien à savoir répondre :
- « Pourquoi le nettoyage ? » → sinon écouteurs en double, setState sur un composant démonté, fuites mémoire.
- « Quand useEffect ? » → synchroniser avec l'extérieur (réseau, abonnement, timer). PAS pour recalculer une valeur dérivable (ça, c'est un calcul pendant le rendu / `useMemo`).

## 4. Listes et key
```tsx
{produits.map(p => <CarteProduit key={p.id} {...p} onAjouter={() => ajouter(p.id)} />)}
```
`key` = identité stable (l'`id`), jamais l'index si la liste peut être filtrée/réordonnée. Sans key stable, React réutilise le mauvais DOM → bugs d'affichage farfelus.

## 5. Code complet à étudier
Ouvre `projet-catalogue/src/App.tsx` (Module 1b, déjà corrigé et testé) : c'est CETTE leçon appliquée au catalogue (chargement, recherche dérivée, panier, détail).
Relis-le demain sans le regarder : si tu sais le réécrire à 80 %, la leçon est acquise.

## Exercice (45 min, sans IA)
Écris un compteur de favoris : liste de produits, bouton étoile par carte, compteur global en en-tête, état remonté au parent. Critère : updater fonctionnel + aucune mutation directe (`produit.favori = true` interdit : crée un nouvel objet).
