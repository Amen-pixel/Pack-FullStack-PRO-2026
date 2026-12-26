# Checklist employabilité — preuves uniquement (aucune case au sentiment)

## Avant de cocher, montre la preuve
- [ ] API déployée en HTTPS : `curl /health`, `/produits`, POST invalide → 422, id absent → 404 (statuts notés)
- [ ] Dépôt du capstone : README démarrage en une commande, `.gitignore` propre, CI verte ou tests verts documentés
- [ ] React typé : `typecheck` vert + tests du catalogue verts
- [ ] SQL : schéma boutique + 20 requêtes exécutées (journal joint)
- [ ] FastAPI ou Laravel : CRUD + auth testés (201/401/404/422 selon le contrat choisi)
- [ ] Flutter : liste/détail depuis l’API réelle, token persistant après redémarrage
- [ ] Docker : `docker compose up` relance API + DB ; données conservées après `down` simple
- [ ] Sécurité : expliquez injection SQL, XSS, CORS, 401/403, secrets — avec un exemple de code du pack
- [ ] Git pro : branche + PR complète (issue, critères, preuves, risques), jamais de push direct sur la branche partagée
- [ ] Quiz final (22 questions) répondu à voix haute sans trou bloquant
- [ ] 3 fiches projets récitées (2 min chacune) : BudgetWise/CareHub au choix + AcademyShop
- [ ] CV factuel : aucune compétence cochée sans preuve dans un dépôt ou une démo

## Score
- 12/12 : présente-toi comme junior autonome (stage/CDI junior/freelance cadré).
- 9–11/12 : postule en nommant honnêtement les preuves restantes en cours.
- Moins de 9 : termine le parcours ; chaque case manquante correspond à une leçon précise du parcours linéaire.

## Interdits d’honnêteté
- Ne jamais inventer une métrique (utilisateurs, CA, « production ») non vérifiable.
- Ne jamais présenter un prototype comme un système certifié ou homologué.
- Ne jamais prétendre avoir écrit seul une ligne que tu ne sais pas expliquer.
