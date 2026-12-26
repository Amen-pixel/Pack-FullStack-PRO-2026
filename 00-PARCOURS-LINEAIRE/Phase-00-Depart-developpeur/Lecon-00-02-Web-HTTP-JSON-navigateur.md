# Phase 0 — Leçon 00.2 : Comment fonctionne le web ? HTTP, URL, JSON

## 🎯 Objectif
Tu sauras expliquer ce qui se passe quand un navigateur affiche une page et quand une application mobile récupère des données.

## 🧱 Prérequis
Leçon 00.1 validée. Tu sais ouvrir un fichier HTML et utiliser le terminal.

## 📚 Vocabulaire
- **Navigateur** : le client qui demande et affiche les pages.
- **Serveur** : le programme qui reçoit les demandes et répond.
- **URL** : adresse complète d’une ressource. Exemple : `https://exemple.com/produits?id=3`.
- **HTTP** : protocole de conversation entre client et serveur.
- **Requête** : message du client vers le serveur.
- **Réponse** : message du serveur vers le client.
- **JSON** : format texte pour représenter des données structurées.
- **API** : règles et routes permettant à deux programmes de communiquer.

## 👨‍🏫 Explication du professeur

Quand tu ouvres `https://exemple.com/produits`, voici le voyage :

1. Le navigateur lit l’URL.
2. Il cherche l’ordinateur du serveur grâce au nom `exemple.com` (DNS).
3. Il envoie une requête HTTP : « donne-moi la ressource `/produits` ».
4. Le serveur exécute son programme : il lit éventuellement une base de données.
5. Le serveur répond avec un code HTTP et un contenu.
6. Le navigateur affiche le résultat.

Quand une application web affiche des produits dynamiques, elle ne recharge pas toujours toute la page. Elle appelle une API, reçoit du JSON, puis met à jour l’écran grâce à JavaScript ou React.

## 💻 Anatomie d’une URL

```text
https://api.exemple.com:443/produits/42?tri=prix&limite=20#avis
│     │             │    │          │            │           │
│     │             │    │          │            │           └─ fragment (non envoyé au serveur)
│     │             │    │          │            └─ paramètres de recherche (query string)
│     │             │    │          └─ paramètre d’URL : identifiant 42
│     │             │    └─ chemin de la ressource
│     │             └─ port (443 = HTTPS par défaut)
│     └─ hôte / domaine
└─ schéma / protocole (https = sécurisé)
```

Retiens : le **chemin** identifie la ressource ; les **paramètres** affinent la demande.

## 💻 Le JSON, concrètement

```json
{
  "id": 42,
  "nom": "Clavier mécanique",
  "prixCentimes": 4500000,
  "stock": 3,
  "tags": ["informatique", "rgb"]
}
```

- Les clés sont toujours entre guillemets doubles.
- Les chaînes utilisent des guillemets doubles.
- Les nombres ne sont pas entre guillemets.
- `true`, `false` et `null` s’écrivent en minuscules.
- Virgules obligatoires entre les champs, jamais après le dernier.

Erreur fréquente : apostrophe simple, guillemets manquants ou virgule en trop. JSON est strict : une petite faute rend tout le document illisible par la machine.

## 💻 Tester avec curl (le terminal devient ton navigateur minimal)

```bash
curl -i https://api.github.com/repos/Amen-pixel/Pack-FullStack-PRO-2026
```
- `-i` affiche aussi les en-têtes HTTP.
- Tu verras un code comme `200` si la ressource répond.
- Le corps JSON suit les en-têtes.

Version courte :
```bash
curl -s https://api.github.com/repos/Amen-pixel/Pack-FullStack-PRO-2026 | head -40
```

## 🔍 Lire une réponse HTTP

Une réponse ressemble à ceci :

```http
HTTP/2 200
content-type: application/json

{"name":"Pack-FullStack-PRO-2026"}
```

- `200` : succès.
- `404` : ressource introuvable.
- `401` : non connecté / token invalide.
- `403` : connecté mais interdit, ou limite atteinte selon le contexte.
- `422` : données envoyées invalides.
- `500` : erreur interne du serveur.

## ✏️ À toi
1. Ouvre les DevTools du navigateur avec `F12`, onglet **Réseau** (*Network*).
2. Recharge une page que tu connais.
3. Identifie une requête, son URL, son statut et son type.
4. Clique sur la requête et lis la réponse JSON ou HTML.

## 🏋️ Exercice sans IA
1. Utilise `curl -i` sur une API publique de lecture.
2. Note le statut HTTP.
3. Recopie la première partie du JSON et explique deux champs.
4. Change volontairement le chemin pour obtenir un `404` et décris le résultat.

## ✅ Questions de contrôle
1. Quelle est la différence entre un client et un serveur ?
2. Que contient une URL ?
3. Pourquoi dit-on que le JSON est strict ?
4. Pourquoi `fetch` peut-il réussir avec un statut 404 sans lever d’exception ?
5. Quelle différence entre statut 401 et 403 ?

Réponses : 1) le client demande, le serveur répond ; 2) schéma, hôte, port éventuel, chemin, paramètres, fragment ; 3) sa syntaxe est précise ; 4) `fetch` rejette surtout les erreurs réseau, pas les statuts HTTP ; 5) 401 = identité non prouvée, 403 = identité connue mais accès refusé.

## 🚪 Porte de validation — Phase 0.2
Tu passes à la suite si tu sais :
- décomposer une URL ;
- expliquer client/serveur sans réciter ;
- lire un JSON simple et repérer une erreur de syntaxe ;
- lancer `curl -i` et interpréter `200` et `404` ;
- ouvrir l’onglet Réseau des DevTools.
