# Phase 0 — Leçon 00.3 : Déboguer comme un professionnel (pas au hasard)

## 🎯 Objectif
Face à une erreur, tu sauras isoler le problème avant de modifier du code au hasard.

## 🧱 Prérequis
Leçons 00.1 et 00.2. Tu sais ouvrir la console du navigateur et exécuter une commande terminal.

## 📚 Vocabulaire
- **Bug** : comportement différent du comportement attendu.
- **Message d’erreur** : description produite par le programme ou le système.
- **Stack trace** : liste des appels de fonctions qui ont mené à l’erreur.
- **Reproduction** : action minimale qui déclenche toujours le problème.
- **Hypothèse** : explication possible que tu vas tester.
- **Correctif** : modification qui supprime la cause, pas seulement le symptôme.

## 👨‍🏫 La méthode PROF (à apprendre par cœur)

### P — Produire le problème de façon régulière
Écris les étapes exactes. Si le bug arrive « parfois », note les conditions : données, navigateur, réseau, heure, taille.

### R — Lire l’erreur en entier
Commence par le type d’erreur, puis le message, puis le fichier et la ligne.
Ne copie jamais seulement la dernière ligne : la cause est souvent plus haut.

### O — Observer l’état réel
Questions :
- Quelles valeurs entrent dans la fonction ?
- L’objet est-il `undefined` ou `null` ?
- La requête part-elle vraiment ?
- La réponse contient-elle le champ attendu ?
Outils : `console.log`, `print`, onglet Réseau, debugger du navigateur, journal du serveur.

### F — Formuler une hypothèse, tester UNE modification
Mauvaise méthode : changer cinq choses à la fois.
Bonne méthode : « Je pense que `produit` est `undefined`. Je vais afficher `produit` avant l’accès. »
Si l’hypothèse est fausse, l’expérience t’a quand même appris quelque chose.

## 💻 Exemple guidé : `Cannot read properties of undefined`

Code fautif :
```js
const produit = produits.find(p => p.id === 999);
console.log(produit.nom); // TypeError : Cannot read properties of undefined
```

Lecture professionnelle :
1. Le message dit qu’on tente de lire `nom`.
2. Cela arrive seulement si `produit` vaut `undefined`.
3. `find` retourne `undefined` quand aucun élément ne correspond.
4. L’identifiant `999` n’existe probablement pas dans le tableau.

Correction propre :
```js
const produit = produits.find(p => p.id === 999);
if (!produit) {
  console.log('Produit introuvable');
} else {
  console.log(produit.nom);
}
```
Ou avec l’accès optionnel quand l’absence est normale :
```js
console.log(produit?.nom ?? 'Produit introuvable');
```

## 💻 Les erreurs les plus fréquentes au début

| Message / symptôme | Cause probable | Premier réflexe |
|---|---|---|
| `undefined is not an object` | valeur absente ou pas encore chargée | affiche la variable avant usage |
| `404` | mauvaise URL ou ressource inexistante | vérifie chemin et identifiant dans l’onglet Réseau |
| `401` | token absent ou expiré | vérifie l’en-tête `Authorization` |
| `422` | validation serveur refusée | lis le détail `errors` champ par champ |
| `CORS error` dans le navigateur | le serveur n’autorise pas cette origine | vérifie la configuration CORS côté serveur |
| Page blanche | exception JavaScript pendant le rendu | ouvre la console, première erreur rouge |
| `Module not found` | dépendance absente ou mauvais chemin | vérifie l’import et lance l’installation prévue |
| `permission denied` | mauvais dossier ou droits insuffisants | vérifie `pwd`, `ls -la`, évite les dossiers système |

## 💻 Mini-labo guidé

Crée `demos/00-debogage.html` (fourni dans ce dossier) et fais ceci :
1. Ouvre la page : un bouton déclenche volontairement une erreur.
2. Ouvre la console et lis le premier message rouge en entier.
3. Note le type d’erreur, la ligne et la variable en cause.
4. Utilise le tableau ci-dessus pour formuler une hypothèse.
5. Corrige seulement cette cause, puis recharge.

## ✏️ À toi
Ajoute dans la démo un cas `produit` manquant, affiche un message clair, puis fais échouer volontairement une requête pour observer le statut HTTP.

## 🏋️ Exercice sans IA (30 minutes)
Crée trois erreurs volontaires :
1. accès à une propriété d’un objet absent ;
2. mauvais chemin JSON dans `fetch` générant un 404 ;
3. validation qui refuse un e-mail invalide.
Pour chacune : consigne l’erreur exacte, ta cause, ta correction et la preuve que c’est réparé.

## ✅ Questions de contrôle
1. Pourquoi ne doit-on pas modifier cinq endroits à la fois ?
2. Que signifie une stack trace ?
3. Quelle est la différence entre supprimer le symptôme et corriger la cause ?
4. Pourquoi `fetch` ne suffit-il pas à détecter un 404 ?
5. Que fais-tu après avoir corrigé un bug ?

Réponses : 1) tu ne sauras pas quelle modification a fonctionné ; 2) le chemin des appels jusqu’à l’erreur ; 3) exemple : masquer l’erreur avec `catch {}` ne répare pas la donnée absente ; 4) il faut tester `response.ok` ; 5) tu testes, tu ajoutes éventuellement un test et tu notes la leçon.

## 🚪 Porte de validation — Phase 0.3
Tu passes à la Phase 1 si tu sais :
- lire une erreur complète ;
- reproduire un bug simple à volonté ;
- formuler une hypothèse avant de modifier ;
- utiliser console, DevTools Réseau et logs serveur ;
- écrire dans ton journal : erreur → cause → correction → preuve.
