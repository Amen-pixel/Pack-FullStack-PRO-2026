# Fiches entretien — TES projets, de A à Z

## Comment utiliser ces fiches
Pour chaque projet : lis la fiche (10 min), puis **récite à voix haute** :
1. Le problème (2 phrases) — 2. Ta stack et pourquoi (1 min) — 3. L'architecture (schéma mental) —
4. Un choix difficile + un bug corrigé — 5. Ce que tu referais différemment.
Si tu bloques sur une phrase, revois le fichier correspondant dans le dépôt : c'est le but du pack.

---

## 1. BudgetWise — gestion de budget personnel
- **Stack** : Vite + React 18 + TypeScript, Recharts, `localStorage`, Vitest — déployé sur GitHub Pages.
- **Pourquoi** : application 100 % locale, aucun backend nécessaire ; les données restent chez l'utilisateur.
- **Architecture** : état React pour l'UI, persistance `localStorage`, calculs purs séparés de l'affichage (testables : 9 tests Vitest).
- **Choix difficile** : montants en centimes entiers pour éviter les erreurs flottantes ; graphiques Recharts plutôt qu'une lib from scratch.
- **Bug type** : arrondis/monétaires — corrigé par le travail en centimes.
- **À dire en entretien** : « Front-only quand le besoin est local ; pas de backend inutile. Je sais quand *ne pas* ajouter un serveur. »

## 2. CareHub — SaaS de gestion de clinique
- **Stack** : Next.js 14/TypeScript + Laravel 12/PHP 8.4 + PostgreSQL 16 ; JWT + refresh cookies HttpOnly ; PWA installable, verrouillage du zoom.
- **Fonctions** : rendez-vous (anti-chevauchement), rôles RBAC multi-tenant, rappels SMS/email programmés, preuves PDF, export CSV, page d'affiche QR, super-admin plateforme.
- **Choix difficiles** : refresh token rotatif HttpOnly (anti-XSS) ; planning anti-conflit côté serveur (pas seulement l'UI) ; gateway SMS abstraite (mock/FedaPay/KKiaPay) testable sans payer.
- **Sécurité** : jamais de secret côté front ; `CRON_SECRET` pour le déclenchement des rappels.
- **À dire** : « Multi-tenant = chaque requête est filtrée par organisation, côté serveur, avec tests. »

## 3. ScanTrack — QR codes dynamiques pour commerces
- **Stack** : Laravel 13/PHP 8.4 + React/Vite + Neon PostgreSQL via `DB_URL`, déployé sur Render (Blueprint).
- **Fonctions** : QR WhatsApp (`wa.me`), WiFi direct, GPS **avec consentement**, carte satellite, statistiques, PWA.
- **Choix difficiles** : consentement GPS explicite (RGPD/privacy) ; payloads QR standards (pas de format propriétaire) ; image héro libre de droits plutôt qu'une image watermarkée.
- **À dire** : « Le produit sert le commerçant : statistiques lisibles, installation en 1 clic, zéro friction. »

## 4. IFRI-MentorLink — plateforme de mentorat étudiant
- **Stack** : Flask + SQLAlchemy + Socket.IO (événementiel, 1 worker), PostgreSQL/Neon.
- **Fonctions** : inscription par code e-mail haché (30 min), documents (Cloudinary → stockage local de repli, URLs signées), chat documents/audio façon WhatsApp, musique d'ambiance, horloge Bénin + message de bienvenue quotidien, parcours/étapes notées, agenda `.ics`, Top Mentors, Q&R par UE, mode SOS Examens, carte publique avec QR, attestation PDF vérifiable (`/verifier/<code>`), exports Excel/PDF admin.
- **Choix difficiles** : PDF/ZIP bloqués par défaut chez Cloudinary → configuration du compte + URLs signées en repli ; notifications relayées en arrière-plan (thread) pour ne pas ralentir les actions ; matricule unique ; palette métier/filière codée en dur par décision produit.
- **Sécurité** : un `.env` a été commité publiquement dans l'historique → rotation des secrets + purge d'historique = leçon n°1 (ne committe **jamais** de secrets).
- **À dire** : « Temps réel Socket.IO, stockage externe abstrait, et des notifications qui marchent même si le fournisseur tombe. »

## 5. Talent Engine — plateforme de recrutement (SKULLVI)
- **Stack** : monorepo TypeScript (pnpm), NestJS/Fastify + pg-boss (outbox), PostgreSQL 16 + Drizzle + **RLS par tenant**, Next.js, Brevo/Mailpit, SeaweedFS S3 + ClamAV. Auth provisoire magic-link + TOTP.
- **Tes tranches livrées** : S5 (campagnes/candidatures + upload sécurisé : octets magiques, SHA-256, antivirus, téléchargement seulement si propre), S9 (référentiel de compétences, profil talent, vivier HCP, import CSV), S11 (organisations, vérification, formule pilote, besoins, shortlists), S14 (mises en relation, KPIs I01–I13, RGPD export/suppression/purges) + corrections pré-pilote #70 (effacement e-mails/consentements, suppressions de fichiers retentées, fenêtre de contacts ancrée sur la clôture, indicateurs hors comptes test/démo).
- **Choix difficiles** : frontières de modules testées en CI (une table = un module propriétaire) ; quotas idempotents sous concurrence ; recherche expliquée (satisfait/partiel/non renseigné, jamais d'exclusion cachée) ; zéro appel IA direct dans le cœur (contrat Learning Companion simulé, ADR-0012).
- **Méthode** : TDD (RED → GREEN), migrations coordonnées avec le lead, OpenAPI régénéré et committé, PR dans `develop` uniquement.
- **À dire** : « Isolation tenant en base (RLS), pas seulement dans le code — et des tests négatifs inter-organisations pour le prouver. »

## 6. Vidéo-Verbalisation — estimation de vitesse par IA
- **Stack** : Python, OpenCV, Ultralytics YOLO + ByteTrack, FastAPI + SQLite, Streamlit (dashboard), Tesseract OCR.
- **Fonctionnement** : détection/suivi → vitesse lissée du point bas du véhicule → **une seule décision** au franchissement de la ligne → capture + OCR plaque → API → dashboard (filtres, graphes, preuves, export CSV).
- **Choix difficiles** : médiane des vitesses plausibles (rejette les aberrations de suivi) ; perspective = limite connue → homographie (4 points au sol) en amélioration ; OCR renforcé (recadrage zone basse + seuillage adaptatif), EasyOCR activable.
- **À dire** : « Prototype de démonstration, aucune valeur légale : je sais distinguer un résultat de recherche d'un produit certifié. »

## 7. Cotonou Immo AI — prédiction de prix immobilier (ML)
- **Méthode** : cible `log1p(prix_fcfa)`, validation croisée 5 folds, HistGradientBoosting choisi par MAE.
- **Honnêteté des données** : 498 lignes = 24 réelles vérifiées + 474 synthétiques — **jamais présenté comme 500 réels**.
- **À dire** : « En ML, l'éthique des données compte autant que le score : je documente ce qui est réel et ce qui est synthétique. »

---

## Questions pièges de recruteur (et comment répondre)
1. *« Explique ce fichier. »* → ouvre-le, décris rôle/entrées/sorties en 1 min.
2. *« Pourquoi ce choix plutôt que X ? »* → critères (coût, complexité, risque) + ce que tu referais.
3. *« Un bug difficile ? »* → raconte : symptôme → hypothèses → isolation → correction → test ajouté.
4. *« Et la sécurité ? »* → secrets hors Git/front, validation serveur, RLS/filtres tenant, uploads scannés.
5. *« Tu as utilisé l'IA ? »* → honnêtement : binôme pour boilerplate/relecture, mais code relu, testé et expliqué par toi — montre-le avec une fiche ci-dessus.
