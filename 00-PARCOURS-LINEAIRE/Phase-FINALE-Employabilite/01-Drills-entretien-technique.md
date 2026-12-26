# Drills d’entretien technique — répète jusqu’à ne plus être surpris

## Format
Chronomètre 10 minutes par drill. Réponse à voix haute, sans notes. Tu enregistres ta voix si possible, puis tu écoutes : les hésitations montrent les lacunes.

## Drill 1 — « Présente-toi en 60 secondes »
Structure imposée :
1. Qui es-tu (nom, spécialité full-stack).
2. Une preuve forte (projet déployé + une métrique honnête : tests verts, CI, utilisateurs réels si applicable).
3. Ce que tu cherches (stage/junior/freelance cadré).

## Drill 2 — « Explique ce projet » (2 minutes, sans regarder les fiches)
Pour BudgetWise, CareHub, ScanTrack, MentorLink, Talent Engine et AcademyShop :
problème → stack et pourquoi → architecture → un choix difficile → un bug réel corrigé → limite assumée.

## Drill 3 — « Explique cette ligne » (lecture de code en direct)
On ouvre un fichier au hasard de tes projets. Tu dois dire pour chaque bloc :
quoi il fait, pourquoi il est là, ce qui casse si on le supprime, comment il est testé.

## Drill 4 — Whiteboard logique (15 min)
Sujet type : « Écris une fonction qui retourne les produits en stock triés par prix. »
Attendu : clarification des entrées/sorties → pseudocode → code → cas limites → tests. L’entretien évalue la démarche autant que le résultat.

## Drill 5 — Débogage en direct
On te donne un bug (ex. `undefined`, 404, 422, CORS). Tu appliques PROF à voix haute :
reproduire → lire → observer (logs/réseau) → une hypothèse → un correctif → une preuve.

## Drill 6 — Sécurité éclair
Questions types :
- Comment évites-tu l’injection SQL ? (requêtes paramétrées)
- Comment évites-tu le XSS ? (`textContent`/échappement framework)
- Où vivent les secrets ? (variables d’environnement serveur, jamais Git/front)
- 401 vs 403 ? (identité vs autorisation)

## Drill 7 — Questions pièges sur l’IA
- « Tu as généré ce code avec une IA ? »
Réponse solide : décrire précisément ce qui a été assisté, ce qui a été relu/testé/réécrit, et expliquer la ligne en question sans écran. Si tu ne peux pas expliquer, dis-le et montre comment tu corrigerais maintenant.

## Critère de réussite
Les 7 drills enchaînés sans trou majeur, en moins de temps qu’annoncé, avec des preuves cliquables (dépôts, démos, tests). Sinon, retourne aux phases correspondantes du parcours — c’est exactement à ça qu’elles servent.
