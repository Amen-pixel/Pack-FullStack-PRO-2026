# Porte d’employabilité — ce qui compte vraiment (pas les promesses)

## 🎯 Objectif final
Être employable comme **développeur junior / stagiaire / freelance débutant**, c’est-à-dire pouvoir prouver quatre choses en entretien :

1. **Construire** : livrer une application complète de bout en bout.
2. **Comprendre** : expliquer chaque couche et chaque choix important.
3. **Maintenir** : tester, déboguer, versionner proprement, déployer.
4. **Travailler** : lire une issue, proposer une PR, accepter une revue.

Aucun certificat ne remplace ces preuves. Elles se construisent dans le parcours ci-dessus.

## 🚪 Les 12 preuves exigées (toutes requises avant de te dire « prêt »)

| # | Preuve | Comment on la vérifie |
|---|---|---|
| 1 | Terminal/Git de base sans hésitation | exercice 00.1 + historique de commits propre |
| 2 | Logique Python (fonctions, collections, erreurs, tests) | `algorithmique.py` vert + exercice refait de mémoire |
| 3 | Page web responsive accessible | démos 01–02 + contrôle clavier/360 px |
| 4 | JS interactif sûr (DOM, délégation, anti-XSS) | to-do + test d’injection resté en texte |
| 5 | Appel API avec 4 états + annulation | démo fetch + onglet Réseau |
| 6 | React typé, état minimal, effets nettoyés | catalogue + `typecheck` + tests verts |
| 7 | SQL lu/écrit (SELECT/JOIN/GROUP BY) + schéma propre | 20 requêtes exécutées, index justifiés |
| 8 | API REST professionnelle (validation, codes, tests) | FastAPI Phase 5 : 201/404/422 verts, ou équivalent Laravel |
| 9 | Auth comprise et implémentée proprement | flux login → token → 401 expliqué et testé |
| 10 | Mobile branché sur la même API | Flutter liste/détail + token persisté |
| 11 | Docker + déploiement public vérifié | `curl` HTTPS : health, données, 422, 404 |
| 12 | Portfolio + défense orale | README 30 s + fiche projet récitée en 2 min + quiz final |

## Le niveau honnête à annoncer
- **Stage/junior** : oui si les 12 preuves sont là.
- **Freelance débutant** : oui sur des périmètres cadrés (landing, boutique testée, API simple) avec acompte et devis écrits.
- **« Développeur complet senior »** : non. Aucun parcours de quelques semaines ne le fabrique ; l’expérience en équipe et les systèmes réels viennent ensuite.

## Ce que l’employeur testera (et comment le pack y répond)
- « Montre-moi ton code » → dépôt propre, tests, CI.
- « Explique cette ligne » → lecture guidée de chaque leçon + fiches projets.
- « Ça casse, tu fais quoi ? » → méthode PROF (Phase 0.3) appliquée en vrai.
- « Tu connais la sécurité ? » → Phase 9.2 : injection SQL, XSS, secrets, CORS, 401/403.
- « Tu sais livrer ? » → Phase 8 : déploiement HTTPS vérifié par curl, pas une capture d’écran.

## 🚦 Décision finale
- **12/12 preuves** → tu peux postuler en te présentant honnêtement comme junior autonome sur ce périmètre.
- **8–11/12** → cible les lacunes restantes ; présente-toi comme « en formation finalisée sur X, preuve Y en cours ».
- **Moins de 8** → continue le parcours dans l’ordre ; postuler maintenant te coûterait des refus évitables.

## Phrase à dire en entretien (honnête et forte)
> « Je suis développeur junior full-stack. Je construis des applications complètes — base SQL, API testée, frontend React, app Flutter, Docker et déploiement — et je sais expliquer et faire évoluer le code que je livre. Voici deux projets en ligne et leurs tests. »

C’est cette phrase que les 12 preuves rendent vraie.
