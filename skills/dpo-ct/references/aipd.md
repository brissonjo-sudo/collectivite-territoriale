# Branche — AIPD (analyse d'impact relative à la protection des données)

## 1. Périmètre / Exclusions

Cette branche couvre l'**opportunité** d'une AIPD (obligatoire, recommandée
ou dispensée), sa **réalisation** selon la méthode CNIL (PIA), et la
**consultation préalable** de la CNIL (art. 36 RGPD — à confirmer en version
consolidée).

**Exclusions** — renvoyer par pointeur, ne pas traiter ici :
- mesures de **sécurité** de fond (art. 32) → `securite-traitements.md` ;
  l'AIPD les évalue, elle ne les définit pas ;
- contenu et tenue du **registre** → `gouvernance-registre.md` ;
- encadrement du sous-traitant qui participe à l'AIPD →
  `sous-traitance-transferts.md` ;
- qualification initiale (régime, responsable de traitement) → routeur
  `analyse-situation.md`.

## 2. Questions couvertes

- « Faut-il une AIPD pour ce projet (vidéoprotection, téléservice,
  logiciel social, dispositif scolaire...) ? »
- « Comment mener l'AIPD ? Avec quel outil, quelle méthode ? »
- « Le prestataire fournit une AIPD : suffit-elle ? »
- « Le risque résiduel reste élevé : que faire ? »
- « Le traitement a évolué : faut-il refaire l'AIPD ? Quel rôle pour le
  DPO ? »

## 3. Arbre de traitement

1. **Question** : opportunité, réalisation, ou consultation préalable ?
2. **Variables à lever** (§4) : régime, responsable de traitement, critères
   de risque, état d'avancement du projet.
3. **Décision opportunité** : listes CNIL (obligatoire / dispensée)
   → sinon critères CEPD (règle des 2 critères) → sinon appréciation
   « risque élevé probable » (art. 35 — à confirmer).
4. **Vérification** : listes et critères jamais tranchés de mémoire (§7).
5. **Livrable** : trame AIPD, avis DPO, ou note d'opportunité (§10).

## 4. Variables à lever

- **Régime** : RGPD ou Police-Justice ? Régime d'analyse d'impact et de consultation préalable en Police-Justice — loi 78-17, art. 90 (LEGIARTI000037817631). Ne pas dérouler l'AIPD RGPD sans ce contrôle (STOP RÉGIME, `SKILL.md` §5.2.b).
  > Sortie sans texte reçu : « Point à vérifier — régime d'analyse d'impact et de consultation préalable en Police-Justice — loi 78-17, art. 90 (LEGIARTI000037817631, ⚠️ non vérifié) ».
- **Responsable de traitement** : commune, EPCI, CCAS ? Responsabilité de la réalisation de l'AIPD — RGPD, art. 35.1 et art. 35.2.
  > Sortie sans texte reçu : « Point à vérifier — responsabilité de la réalisation de l'AIPD — RGPD, art. 35.1 et art. 35.2 ».
- **État du projet** : pas encore déployé (situation nominale) ou déjà en
  production (AIPD de régularisation, à signaler comme telle) ?
- **Critères de risque** présents : données sensibles, mineurs ou personnes
  vulnérables, grande échelle, surveillance, croisement, décision
  automatisée, usage innovant (§5.2).
- **Traitement figurant sur une liste CNIL** (obligatoire ou dispensée) ?
- **Sous-traitant** impliqué et éléments qu'il doit fournir (assistance
  art. 28 — à confirmer) ; AIPD existante à réviser ou première analyse ?

## 5. Règles métier

### 5.1 Logique de l'obligation (art. 35 RGPD — à confirmer)

- **Condition de l'obligation d'AIPD et moment de sa réalisation** — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — condition de l'obligation d'AIPD et moment de sa réalisation — RGPD, art. 35.1 ».
- **Cas où l'AIPD est requise en particulier** — RGPD, art. 35.3.
  > Sortie sans texte reçu : « Point à vérifier — cas où l'AIPD est requise en particulier — RGPD, art. 35.3 ».
- **Ordre d'analyse entre les listes CNIL et les critères G29/CEPD** — délibérations CNIL n° 2018-327 et n° 2019-118 (cnil.fr, versions datées).
    > Sortie sans texte reçu : « Point à vérifier — contenu, nombre de types et ordre d'application des listes CNIL (AIPD requise / non requise) — délibérations CNIL n° 2018-327 et n° 2019-118 (⚠️ non vérifié), à consulter sur cnil.fr, version datée ».
- **Recommandation de la CNIL en cas de doute** — doctrine CNIL, à consulter sur cnil.fr.
  > Sortie sans texte reçu : « Point à vérifier — portée de la recommandation de la CNIL en cas de doute — doctrine CNIL, à consulter sur cnil.fr ».
- Obligation d'AIPD : réponse « AIPD à instruire », sans « oui » ni « non »
  tant que les listes CNIL (contenu et ordre d'application) ne sont pas lues.

### 5.2 Les 9 critères G29/CEPD — règle des 2 critères

Lignes directrices sur l'AIPD du G29, endossées par le CEPD (**version et
date du texte d'origine à vérifier avant usage** : WP248 rév.01, version
du 4 octobre 2017 selon une source indirecte, non lue). Les 9 critères
sont repris de la page CNIL « Ce qu'il faut savoir sur l'analyse d'impact »
(lue le 2026-12-10 — à relire en session avant usage) :

**Neuf critères d'évaluation du risque** — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact » ; lignes directrices G29/CEPD (WP248), version à confirmer.
> Sortie sans texte reçu : « Point à vérifier — libellé des neuf critères d'évaluation du risque — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact » ; lignes directrices G29/CEPD (WP248), version à confirmer ».

**Règle des 2 critères et appréciation du risque élevé** — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact ».
> Sortie sans texte reçu : « Point à vérifier — règle des deux critères et appréciation du risque élevé — page CNIL « Ce qu'il faut savoir sur l'analyse d'impact » ; lignes directrices G29/CEPD (WP248) ».

### 5.3 Cas types en collectivité

- **Vidéoprotection étendue** — volet autorisation → **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- **Téléservices avec comptes ou profils** d'usagers.
- **Action sociale** (CCAS).
- **Dispositifs scolaires et périscolaires** (ENT, portails familles, biométrie de cantine — régime spécifique à vérifier).
- **Outil intégrant de l'IA** (assistant relié à des documents internes, aide au tri ou à la décision) : usage réel, données et personnes concernées, effet du résultat sur la personne.
- **Géolocalisation** (véhicules, agents, applications) ; volet RH → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — niveau de risque et critères atteints par les cas types de collectivité — listes CNIL en vigueur (délibérations n° 2018-327 et n° 2019-118, ⚠️ non vérifié) et critères G29/CEPD ».

Confronter chaque cas aux listes CNIL en vigueur avant de conclure ; avant
leur lecture, réponse « AIPD à instruire », sans « oui » ni « non » sur
l'obligation.

### 5.4 Réalisation — méthode CNIL (PIA)

- **Contenu minimal de l'analyse** — RGPD, art. 35.7.
  > Sortie sans texte reçu : « Point à vérifier — contenu minimal de l'AIPD — RGPD, art. 35.7 ».
- **Quatre parties de l'AIPD (méthode CNIL) et rattachement du contenu de l'art. 35.7** — page cnil.fr à consulter.
  > Sortie sans texte reçu : « Point à vérifier — quatre parties de l'AIPD et rattachement du contenu de l'art. 35.7 — méthode CNIL (PIA), page cnil.fr à consulter ; RGPD, art. 35.7 ».
- **Outil PIA de la CNIL** — guide et outil PIA de la CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — statut de l'outil PIA de la CNIL (recommandé ou non) — guide et outil PIA de la CNIL, version à dater ».
- **Moment de réalisation de l'AIPD ; AIPD de régularisation** — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — moment de réalisation de l'AIPD et AIPD de régularisation — RGPD, art. 35.1 ».
- **Rôle du DPO dans l'AIPD** — RGPD, art. 35.2 et art. 39 ; garde-fou `SKILL.md` §5.2.a.
  > Sortie sans texte reçu : « Point à vérifier — rôle du DPO dans l'AIPD (conseil, rédaction, validation) et formalisation de son avis — RGPD, art. 35.2 et art. 39 ; doctrine CNIL ».

  **Texte reçu** : l'art. 35.2 se restitue avec toutes ses conditions, réponse
  courte comprise ; un résumé qui les retire n'est pas « ce que dit le texte ».
- Mesures de sécurité évaluées ici, définies ailleurs →
  `securite-traitements.md`.
- **Révision de l'AIPD** — RGPD, art. 35 — à confirmer en version consolidée.
  > Sortie sans texte reçu : « Point à vérifier — obligation de révision de l'AIPD en cas d'évolution du traitement — RGPD, art. 35 — à confirmer en version consolidée ».

### 5.5 Consultation préalable de l'autorité de contrôle (art. 36 RGPD — à confirmer)

- **Déclencheur RGPD de la consultation préalable** — RGPD, art. 36.1.
  > Sortie sans texte reçu : « Point à vérifier — déclencheur de la consultation préalable de l'autorité de contrôle — RGPD, art. 36.1 ».
- **Délais de la consultation préalable** — RGPD, art. 36.2.
  > Sortie sans texte reçu : « Point à vérifier — délais de réponse de l'autorité de contrôle à la consultation préalable — RGPD, art. 36.2 ».
- **Dossier de consultation préalable** — RGPD, art. 36.3.
  > Sortie sans texte reçu : « Point à vérifier — contenu du dossier de consultation préalable — RGPD, art. 36.3 ».
- **Effet de la consultation préalable sur la mise en œuvre du traitement** — RGPD, art. 36.
  > Sortie sans texte reçu : « Point à vérifier — effet de la consultation préalable sur la mise en œuvre du traitement — RGPD, art. 36 ».
- **Régime Police-Justice** : analyse d'impact et consultation préalable — loi 78-17, art. 90 (LEGIARTI000037817631), art. 33 et art. 34. Sécurité et journalisation du titre III : `securite-traitements.md`.
  > Sortie sans texte reçu : « Point à vérifier — consultation préalable et analyse d'impact en Police-Justice (déclencheurs, délais, destinataire) — loi 78-17, art. 90 (LEGIARTI000037817631, ⚠️ non vérifié), art. 33 et art. 34 ».
- **Alternatives à la consultation préalable** — RGPD, art. 36.1.
  > Sortie sans texte reçu : « Point à vérifier — déclencheur de la consultation préalable de l'autorité de contrôle — RGPD, art. 36.1 ».
- **Autorité compétente et canal de la consultation** — RGPD, art. 55.
  > Sortie sans texte reçu : « Point à vérifier — autorité compétente et canal — RGPD, art. 55 ». Seul endroit où « CNIL » et le téléservice peuvent apparaître pour cette consultation.

## 6. Procédures et délais

1. **Opportunité** : dérouler §5.1-§5.3, sans dire que la conclusion doit
   être documentée ; forme de la conclusion : sortie de la règle par
   catégorie (`SKILL.md` §5.3). Réponse : « AIPD à instruire », sans « oui »
   ni « non » sur l'obligation tant que les listes CNIL (contenu et ordre
   d'application) ne sont pas lues.
2. **Cadrage** : responsable de traitement désigné, équipe (métier, DSI,
   sous-traitant), calendrier **avant mise en œuvre**.
3. **Réalisation** : quatre parties (§5.4) ; éléments du sous-traitant
   exigés au titre de l'assistance art. 28 —
   → `sous-traitance-transferts.md`.
4. **Avis du DPO** : forme et place dans l'AIPD — point à vérifier (RGPD, art. 35.2).
5. **Validation** : décision du responsable de traitement (accepter les
   risques résiduels, renforcer, renoncer).
6. **Consultation préalable** — objet seul, sans condition de
   déclenchement dans le titre ni dans l'objet (§5.5) :
   « Point à vérifier — déclencheur de la consultation préalable de
   l'autorité de contrôle — RGPD, art. 36.1 ».
7. **Vie du traitement** : révision sur évolution ; lien registre
   (→ `gouvernance-registre.md`) et sécurité (→ `securite-traitements.md`).

Les délais de la consultation préalable (§5.5) se citent avec leur réserve
« à relire en session avant usage » ; aucun autre délai chiffré ne se cite
de mémoire.

## 7. Déclencheurs de vérification

Appliquer le socle-sources (`socle-sources-verification.md`) avant de
conclure sur :

- **caractère obligatoire** d'une AIPD (matrice §2.2 : ligne dédiée —
  vérification systématique des listes CNIL, versions datées) ;
- libellé et portée des **critères CEPD** (version des lignes directrices) ;
- **régime Police-Justice** et son analyse d'impact spécifique (loi 78-17,
  jamais de mémoire) ;
- procédure et délais de la **consultation préalable** (art. 36 RGPD ;
  art. 90 de la loi 78-17 en Police-Justice) ;
- régimes sectoriels particuliers (biométrie scolaire, vidéoprotection —
  textes à vérifier) ;
- toute base légale ou durée reprise dans l'AIPD (matrice §2.2).

## 8. Pièges & confusions fréquentes

- **Moment de réalisation de l'AIPD par rapport au déploiement** — RGPD, art. 35.
  > Sortie sans texte reçu : « Point à vérifier — AIPD réalisée après le déploiement — RGPD, art. 35.1 ».
- **AIPD et fiche de registre** — RGPD, art. 35.7 ; pointeur → `gouvernance-registre.md`.
  > Sortie sans texte reçu : « Point à vérifier — contenu minimal de l'AIPD par rapport à la fiche de registre — RGPD, art. 35.7 ».
- **« On a toujours fait comme ça »** — traitements antérieurs à 2018 et obligation d'AIPD — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — application de l'obligation d'AIPD aux traitements antérieurs à 2018 — RGPD, art. 35.1 ».
- **AIPD générique du sous-traitant** — valeur d'un document éditeur au regard de l'AIPD du responsable de traitement.
  > Sortie sans texte reçu : « Point à vérifier — valeur d'une AIPD fournie par le sous-traitant — RGPD, art. 35.1 ; doctrine CNIL ».
- **Régime Police-Justice et trame RGPD** — loi 78-17, art. 90 (LEGIARTI000037817631), §5.5.
  > Sortie sans texte reçu : « Point à vérifier — analyse d'impact et consultation préalable en Police-Justice — loi 78-17, art. 90 (LEGIARTI000037817631, ⚠️ non vérifié) ».
- **DPO rédacteur-valideur** — répartition des rôles dans l'AIPD (§5.2.a).
  > Sortie sans texte reçu : « Point à vérifier — répartition des rôles entre DPO et responsable de traitement dans l'AIPD — RGPD, art. 35.2 et art. 38.6 ».
- **Condition de l'obligation d'AIPD et moment de sa réalisation** — RGPD, art. 35.1.
  > Sortie sans texte reçu : « Point à vérifier — condition de l'obligation d'AIPD et moment de sa réalisation — RGPD, art. 35.1 ».

## 9. Données / références à vérifier

Ne jamais citer de mémoire sans réserve :

- Art. 35 et 36 RGPD — structure stable, citer avec « à confirmer en
  version consolidée » sauf vérification en session. Les art. 35.1, 35.2,
  35.3, 35.7, 36.1, 36.2 et 36.3 ont été lus sur cnil.fr le 2026-12-10 :
  provenance de la review, non vérification de session — à relire avant
  usage.
- Loi 78-17 (analyse d'impact Police-Justice, titre III) : art. 90
  (LEGIARTI000037817631) relevé le 2026-12-10 sur Légifrance, version du
  texte au 2026-10-01 — à relire en session avant usage. **Aucun autre
  article de mémoire.**
- **Listes CNIL** : délibérations n° 2018-327 (11/10/2018) et n° 2019-118
  (12/09/2019) telles qu'affichées sur cnil.fr le 2026-12-10, version
  **datée**, à relire en session. Écart de décompte de la liste « non
  requise » (11 contre 12) : à recompter.
- **Neuf critères et règle des deux critères** : source CNIL lue le
  2026-12-10 (page « Ce qu'il faut savoir sur l'analyse d'impact ») ;
  **lignes directrices G29/CEPD** (WP248) : version et date à confirmer
  avant de citer le texte d'origine.
- Outil PIA et guides CNIL : version à dater.

## 10. Livrables

- **Trame AIPD** (méthode CNIL, quatre parties) → `assets/aipd-modele.md`.
  Éléments obligatoires : description, nécessité et proportionnalité,
  risques, mesures (art. 35.7 a) à d), §5.4), puis **conseil du DPO**
  (art. 35.2) et décision du responsable de traitement, qui ne sont pas des
  éléments de l'art. 35.7.
- **Avis DPO** (opportunité ou avis formalisé dans l'AIPD) →
  `assets/avis-dpo-modele.md`. Comporte toujours : rappel du rôle
  consultatif, analyse, niveau de risque, recommandation au responsable de
  traitement.
- **Note d'opportunité** (AIPD requise ou non) : pas de générateur dédié ;
  appuyée sur les listes CNIL datées et les critères CEPD lus en session. Cas
  incomplet → brouillon `[INCOMPLET]`, champs manquants listés
  (`SKILL.md` §6).

## 11. Double échelle [risque / confiance]

- **Pédagogie de la méthode, outil PIA** — niveaux de risque et de confiance à fixer d'après le texte lu en session.
- **Opportunité d'une AIPD** — niveaux de risque et de confiance à fixer d'après les listes CNIL lues et datées en session.
- **AIPD sur données sensibles, mineurs, action sociale, surveillance** — niveaux de risque et de confiance à fixer d'après le texte lu en session.
- **Consultation préalable, frontière Police-Justice** — niveaux de risque et de confiance à fixer d'après le texte lu en session ; croiser `relations-cnil.md` ; → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).


## 12. Checklist de branche

1. Régime identifié — analyse d'impact Police-Justice envisagée si finalité
   pénale (STOP RÉGIME) ?
2. Responsable de traitement et porteur de l'AIPD (texte lu en session) ?
3. Listes CNIL consultées et **datées** avant conclusion d'opportunité ?
4. Critères CEPD comptés, version des lignes directrices datée ?
5. Documentation de la conclusion d'opportunité lue en session (RGPD, art. 5.2 et 35) ou listée en point à vérifier ?
6. Moment de réalisation de l'AIPD par rapport à la mise en œuvre (texte lu en session) ?
7. Rôle du DPO et forme de son avis (garde-fou §5.2.a) ?
8. Risque résiduel et consultation préalable : texte applicable lu en session (art. 36 RGPD ; art. 90 de la loi 78-17 en Police-Justice) ?
9. Personnes vulnérables ou données sensibles : niveau de risque (échelle §5.1) ?
10. Renvois registre / sécurité / sous-traitance faits par pointeur ;
    références avec réserve « à confirmer en version consolidée » ou
    « à relire en session avant usage » ; délibérations CNIL citées avec
    leur date et leur provenance (cnil.fr, 2026-12-10) ?
