# Branche — Sous-traitance & transferts

## 1. Périmètre / Exclusions

**Couvre** : la qualification des acteurs (responsable de traitement,
sous-traitant, responsables conjoints — art. 26 RGPD, à confirmer en version
consolidée —, destinataire), le contrat de sous-traitance (art. 28 RGPD, à
confirmer en version consolidée) et ses clauses obligatoires, la chaîne de
sous-traitance, les transferts hors UE (chap. V RGPD, à confirmer en
version consolidée) et le **contenu RGPD** des clauses dans la commande
publique.

**Exclut** : la sécurité de fond (mesures, habilitations, traçabilité) →
`securite-traitements.md` ; la mise en œuvre technique de la sécurité de
l'hébergement → **BASCULE vers `dsi-fpt`**, annoncée avant tout volet
technique (disponibilité à indiquer ; si absent : limite signalée, fond non
traité) — un renvoi à un service (« la DSI ») suit la même règle ; la
violation chez un sous-traitant → `violations.md` ; le fond du droit de la commande publique (analyse des
offres, passation, exécution, avenant, modification du marché) →
**BASCULE vers `dcp-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ;
l'incidence financière ou comptable d'un marché (pénalités, imputation,
exécution budgétaire) → **BASCULE vers `dirfi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ;
vigueur des textes et jurisprudence CJUE de fond → **BASCULE vers
`recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).

## 2. Questions couvertes

- Ce prestataire est-il sous-traitant, responsable conjoint ou destinataire ?
- Que doit contenir le contrat art. 28 ? Notre marché est-il conforme ?
- Le sous-traitant peut-il recruter un sous-traitant ultérieur ?
- Cet hébergement (cloud, SaaS) emporte-t-il un transfert hors UE ?
  Quelles garanties exiger d'un éditeur américain ?
- Comment encadrer un échange entre administrations
  (dites-le-nous-une-fois) ? Quelle convention entre commune et CCAS ?

## 3. Arbre de traitement

1. **Question** : qui intervient sur les données, et à quel titre ?
2. **Variables à lever** (§4) : acteurs, rôle réel, localisation, droit
   applicable à l'hébergeur, stade du marché.
3. **Décision** : qualifier chaque acteur → instrument requis (contrat
   art. 28, accord art. 26, convention, mention de destinataire) →
   transfert hors UE ? → outil et mesures supplémentaires éventuelles.
4. **Vérification** : matrice §2.2 du `SKILL.md` — contenu du contrat,
   régime des transferts, jurisprudence CJUE : socle-sources.
5. **Livrable** : avis DPO avec checklist contractuelle (§10).

## 4. Variables à lever

Avant de trancher, clarifier :

- **Qui détermine finalités et moyens** ? Qui exécute sur instructions ?
- **Responsable de traitement** : commune, EPCI, CCAS (personne morale
  distincte), syndicat, État ? → réflexe `socle-sources-verification.md` §4.
  > Sortie sans texte reçu : « Point à vérifier — statut juridique du CCAS et des autres entités responsables de traitement — code de l'action sociale et des familles pour le CCAS ».
- **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md`
  §5.2.b) — les règles de sous-traitance et de transfert diffèrent.
- **Nature de la prestation** : hébergement, édition, maintenance avec
  accès aux données, prestation sans accès ?
- **Localisation** : lieux de stockage, accès à distance, société mère :
  `[À ÉTABLIR]`.
- **Outil intégrant de l'IA** : qui fournit le modèle, est-ce un autre acteur
  que l'éditeur et l'hébergeur ? **Avant le premier appel, essais compris** :
  quelles données partiraient chez lui (question, extraits de dossiers,
  pièces jointes), qui les a validées, qu'est-ce qui empêche l'envoi des
  autres ? Où sont-elles traitées ? Les réutilise-t-il pour améliorer son service ou
  entraîner un modèle (§5.1, réutilisation par un sous-traitant) ?
  Conservation, effacement : `[À ÉTABLIR]`. Demander ces réponses avant le
  premier appel est une **recommandation du DPO** : ne l'attribuer ni à un
  guide ni à un texte.
- **Stade du marché** : `[À ÉTABLIR]`, en question seule.
- **Chaîne** : sous-traitants ultérieurs déclarés ? Liste disponible ?
- **Données et personnes** : données sensibles, mineurs, action sociale →
  relève le risque (§11).

## 5. Règles métier

### 5.1 Qualification des acteurs

- **Critère de qualification du responsable de traitement** — RGPD, art. 4 point 7.
  > Sortie sans texte reçu : « Point à vérifier — critère de qualification du responsable de traitement — RGPD, art. 4 point 7 ».
- **Critère de qualification du sous-traitant** — RGPD, art. 28.
  > Sortie sans texte reçu : « Point à vérifier — critère de qualification du sous-traitant — RGPD, art. 28 — à confirmer en version consolidée ».
- **Régime des responsables conjoints et accord entre eux** — RGPD, art. 26.1.
  > Sortie sans texte reçu : « Point à vérifier — régime des responsables conjoints et accord entre eux — RGPD, art. 26.1 ».
  - **Cas où un accord entre responsables conjoints est requis** — RGPD, art. 26.1.
    > Sortie sans texte reçu : « Point à vérifier — cas où un accord entre responsables conjoints est requis — RGPD, art. 26.1 ».
  - **Point de contact, mise à disposition de l'accord et exercice des droits** — RGPD, art. 26.2 et art. 26.3.
    > Sortie sans texte reçu : « Point à vérifier — point de contact, mise à disposition de l'accord et exercice des droits auprès de chaque responsable conjoint — RGPD, art. 26.2 et art. 26.3 ».
  - **Effet de l'absence d'accord sur la qualification de responsables conjoints** — jurisprudence CJUE, à rechercher en session → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
    > Sortie sans texte reçu : « Point à vérifier — effet de l'absence d'accord sur la qualification de responsables conjoints — jurisprudence CJUE, à rechercher en session ».
- **Qualification de destinataire et conséquences** — RGPD, art. 28 et art. 30.
  > Sortie sans texte reçu : « Point à vérifier — qualification de destinataire et conséquences (contrat art. 28, base juridique, registre) — RGPD, art. 28 et art. 30 — à confirmer en version consolidée ».
- **Qualification d'un prestataire et réutilisation des données par un sous-traitant** — RGPD, art. 4 point 7, art. 28 et art. 28.10.
  > Sortie sans texte reçu : « Point à vérifier — critères de qualification d'un prestataire — RGPD, art. 4 point 7 et art. 28 ; doctrine CEPD/CNIL non lue ».
  >
  > Sortie sans texte reçu : « Point à vérifier — situation d'un sous-traitant qui réutilise les données pour son propre compte — RGPD, art. 28.10 ».
- **Statut du CCAS, de l'EPCI et des syndicats par rapport à la commune ; encadrement de leurs échanges** — code de l'action sociale et des familles pour le CCAS.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS, de l'EPCI et des syndicats par rapport à la commune, et encadrement de leurs échanges — code de l'action sociale et des familles pour le CCAS ; textes propres à chaque entité, à lire en session ».

### 5.2 Contrat art. 28 — contenu obligatoire

- **Contenu obligatoire du contrat de sous-traitance** — RGPD, art. 28.3 (texte à relire en session).
  - a) **Instructions documentées du sous-traitant** — RGPD, art. 28.3 a.
    > Sortie sans texte reçu : « Point à vérifier — instructions documentées du sous-traitant — RGPD, art. 28.3 a ». Chaque clause de trame reprend la seule restitution reçue du point concerné ; un élément que la restitution ne contient pas devient un point à vérifier distinct.
  - b) **Confidentialité des personnes autorisées** — RGPD, art. 28.3 b.
  - c) **Mesures de sécurité du sous-traitant** — RGPD, art. 28.3 c. Le lien avec les exigences de sécurité du traitement est un point à vérifier distinct (RGPD, art. 32 ; carte `securite-traitements.md`), sauf si la restitution du point c le contient. Mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ; aucune mention d'un service (« la DSI ») sans cette BASCULE au même endroit, y compris dans un brouillon.
  - d) **Recours à un sous-traitant ultérieur** — RGPD, art. 28.3 d (voir ci-dessous).
  - e) **Assistance pour l'exercice des droits** — RGPD, art. 28.3 e.
  - f) **Assistance pour les obligations des art. 32 à 36** — RGPD, art. 28.3 f.
  - g) **Sort des données au terme de la prestation** — RGPD, art. 28.3 g.
  - h) **Information, audits et inspections** — RGPD, art. 28.3 h.
  - **Alinéa final** — RGPD, art. 28.3, dernier alinéa.
    > Sortie sans texte reçu : « Point à vérifier — clauses obligatoires du contrat de sous-traitance (introduction, a à h et dernier alinéa) — RGPD, art. 28.3 — texte à lire en session ».
- **Conditions de recrutement d'un sous-traitant ultérieur** — RGPD, art. 28.2 et art. 28.4.
  > Sortie sans texte reçu : « Point à vérifier — conditions de recrutement d'un sous-traitant ultérieur — RGPD, art. 28.2 et art. 28.4 ».

  **Texte reçu** : reprendre de la restitution **chaque** caractère de l'autorisation (sa forme, son moment, sa portée), y compris dans une clause de brouillon et dans la phrase qui la présente. Si la restitution donne à la fois un résumé et une citation, garder le caractère que l'un donne et que l'autre omet, si les deux portent sur la même disposition, et dire « en résumé » ce qui ne vient que du résumé ; rattachement incertain ou contradiction : relancer une lecture ciblée, sinon point à vérifier (`SKILL.md` §5.3). Un caractère que la restitution ne donne pas s'écrit `[À ÉTABLIR]` **dans la clause même**, avec un point à vérifier distinct à côté : la clause n'est jamais écrite comme complète sans lui.
- Écart contractuel : champ `[À ÉTABLIR]` à réception du projet.
- **Conséquence de l'absence d'un élément obligatoire du contrat** — RGPD, art. 28.3 ; à formuler dans l'avis.
  > Sortie sans texte reçu : « Point à vérifier — conséquence de l'absence d'un élément obligatoire du contrat de sous-traitance — RGPD, art. 28.3 ».
- **Chaîne de sous-traitance : liste des sous-traitants ultérieurs et répercussion des obligations** — RGPD, art. 28.2 et art. 28.4.
  > Sortie sans texte reçu : « Point à vérifier — liste des sous-traitants ultérieurs et répercussion des obligations — RGPD, art. 28.2 et art. 28.4 ».

### 5.3 Commande publique

- Le DPO fixe le **contenu RGPD** des clauses : éléments du §5.2,
  localisation et accès, chaîne de sous-traitance, audit, sort des données.
  Il recommande qu'elles figurent **dès le DCE** (CCAP ou annexe dédiée).
- Exigences RGPD à porter dans le dossier de consultation quand le
  traitement le justifie (hébergement, localisation, certifications) :
  les formuler, sans les intégrer lui-même à la procédure.
- Marché en cours sans clause : signaler l'écart, recommander de le
  régulariser sans attendre et documenter (accountability). Le DPO fournit
  le contenu des clauses manquantes.
- **Clause « sécurité » d'une trame ou d'une liste de clauses** (y compris un brouillon) : mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ; aucune mention d'un service (« la DSI ») sans cette BASCULE au même endroit.
- Pièces du marché (CCAP, CCTP, offre, avenant envisagé) : à fournir au volet
  basculé, **BASCULE vers `dcp-fpt`** (disponibilité à indiquer dans la même
  phrase ; si absent : limite signalée, fond non traité).
- → **BASCULE vers `dcp-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) : analyse des offres (pondération, critères),
  passation, avenant, modification et exécution du marché. Annoncer la
  BASCULE avant la phrase qui confie le volet ; skill absent → signaler la
  limite et s'arrêter, sans traiter le fond.
- → **BASCULE vers `dirfi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) : incidence financière ou comptable (pénalités,
  coût d'un avenant, imputation). Même règle d'annonce et d'absence.

### 5.4 Transferts hors UE (chap. V RGPD — à confirmer en version consolidée)

- Raisonne en trois temps : **1)** existence d'un transfert ? **2)** choix de l'outil ? **3)** suffisance de l'outil en pratique : **BASCULE vers `recherche-juridique`** (disponibilité dans la même phrase ; si absent : seule la sortie « évaluation du droit du pays tiers » ci-dessous, sans autre phrase) — RGPD, chap. V — à confirmer en version consolidée.
  > Sortie sans texte reçu : « Point à vérifier — existence d'un transfert hors UE selon le lieu d'hébergement et d'accès — RGPD, chap. V ».
  >
  > Sortie sans texte reçu : « Point à vérifier — outils de transfert (adéquation, CCT, règles d'entreprise contraignantes, dérogations) — RGPD, art. 44 et s. ; art. 46.1 et 46.2 ; art. 49.1 ».
- **Évaluation du droit du pays tiers et mesures supplémentaires après les CCT** — jurisprudence CJUE (Schrems II) ; recommandations CEPD 01/2020 ; guide CNIL d'analyse d'impact des transferts → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — évaluation du droit du pays tiers et mesures supplémentaires après les CCT — jurisprudence CJUE (Schrems II) et recommandations CEPD 01/2020, à vérifier en session ».
- **Incidence d'une loi extraterritoriale sur un hébergement situé dans l'UE** — doctrine CEPD et jurisprudence CJUE sur les transferts → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — incidence d'une loi extraterritoriale sur un hébergement situé dans l'UE — doctrine CEPD et jurisprudence CJUE sur les transferts, à rechercher en session ».
- **Application aux collectivités des exigences de type SecNumCloud** — loi 2024-449, art. 31 ; décret 2026-272 du 14/04/2026 (LEGITEXT000053901914).
  > Sortie sans texte reçu : « Point à vérifier — application aux collectivités des exigences de type SecNumCloud (secteur public) — loi 2024-449, art. 31 ; décret 2026-272 du 14/04/2026 (LEGITEXT000053901914) (⚠️ non vérifié) ».
- **Dérogations de l'art. 49 pour une collectivité** — RGPD, art. 49.1, 49.3 et 49.4.
  > Sortie sans texte reçu : « Point à vérifier — régime des dérogations de l'art. 49 pour une collectivité — RGPD, art. 49.1, 49.3 et 49.4 ».
- **Validité d'une décision d'adéquation (dont cadre UE–États-Unis)** — à vérifier en session.
  > Sortie sans texte reçu : « Point à vérifier — validité d'une décision d'adéquation (dont cadre UE–États-Unis) — décision d'adéquation en vigueur, à dater et vérifier en session ».

### 5.5 Échanges entre administrations

- **Encadrement d'un échange entre administrations** — RGPD ; CRPA et textes d'application, à vérifier.
  > Sortie sans texte reçu : « Point à vérifier — encadrement d'un échange entre administrations — RGPD ; CRPA et textes d'application, à vérifier ».
- **Qualification de l'administration destinataire d'un échange** — RGPD, art. 4 point 7.
  > Sortie sans texte reçu : « Point à vérifier — qualification de l'administration destinataire d'un échange — RGPD, art. 4 point 7 ».
- Formalise : convention d'échange ou cadre réglementaire de l'API ;
  textes fondant l'échange (CRPA et application) — à vérifier.

## 6. Procédures et délais

- **Avant contractualisation** : qualification des acteurs → lecture RGPD
  de l'offre (localisation, chaîne) → avis DPO → décision du responsable.
- **Marché public** : clauses RGPD proposées pour le DCE → vérification
  RGPD à l'attribution → suivi en exécution (sous-traitants ultérieurs,
  audits). La conduite de la procédure → **BASCULE vers `dcp-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- **Fin de contrat** : sort des données — point à vérifier (RGPD,
  art. 28.3 g) ; croiser avec les archives publiques
  (→ `socle-sources-verification.md` §4).
- Aucun délai chiffré cité de mémoire : vérifier à la source.

## 7. Déclencheurs de vérification

Socle-sources obligatoire (matrice §2.2 du `SKILL.md`) pour : contenu
obligatoire du contrat art. 28 ; régime et outils de transfert (chap. V,
CCT, adéquation) ; jurisprudence CJUE (Schrems II et suites, responsabilité
conjointe) ; recommandations CEPD (mesures supplémentaires) ; doctrine
SecNumCloud / cloud de confiance ; textes CRPA sur les échanges entre
administrations ; toute réforme récente du cadre des transferts.

## 8. Pièges & confusions fréquentes

- **Qualification d'un prestataire : sous-traitant ou responsable conjoint** — RGPD, art. 4 point 7, art. 26 et art. 28.
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un prestataire (sous-traitant ou responsable conjoint) — RGPD, art. 4 point 7, art. 26 et art. 28 ».
- **Place du contrat art. 28 dans un marché public** — RGPD, art. 28.
  > Sortie sans texte reçu : « Point à vérifier — place du contrat art. 28 dans un marché public — RGPD, art. 28 ».
- **Incidence du droit applicable à la société hébergeante sur l'analyse du transfert** — RGPD, chap. V ; doctrine CEPD.
  > Sortie sans texte reçu : « Point à vérifier — incidence du droit applicable à la société hébergeante sur l'analyse du transfert — RGPD, chap. V ; doctrine CEPD, à vérifier en session ».
- **Chaîne de sous-traitance ultérieure** — RGPD, art. 28.2 et art. 28.4.
  > Sortie sans texte reçu : « Point à vérifier — liste des sous-traitants ultérieurs et répercussion des obligations — RGPD, art. 28.2 et art. 28.4 ».
- **Encadrement des échanges entre commune et CCAS** — code de l'action sociale et des familles pour le CCAS.
  > Sortie sans texte reçu : « Point à vérifier — encadrement des échanges entre commune et CCAS — code de l'action sociale et des familles pour le CCAS ; textes propres à chaque entité, à lire en session ».
- **Distinction entre destinataire et sous-traitant** — RGPD, art. 28.
  > Sortie sans texte reçu : « Point à vérifier — distinction entre destinataire et sous-traitant — RGPD, art. 28 ».
- **Usage des dérogations de l'art. 49** — RGPD, art. 49.
  > Sortie sans texte reçu : « Point à vérifier — régime des dérogations de l'art. 49 pour une collectivité — RGPD, art. 49.1 et art. 49.3 ».
- **Accord de responsabilité conjointe et texte définissant les obligations** — RGPD, art. 26.1.
  > Sortie sans texte reçu : « Point à vérifier — exception à l'accord de responsabilité conjointe lorsqu'un texte définit les obligations — RGPD, art. 26.1 ».

## 9. Données / références à vérifier

Ne jamais citer de mémoire ; vérifier en session ou assortir de la réserve :

- Art. 26, 28, 44 et s. (chap. V) RGPD — « à confirmer en version consolidée ».
  Les art. 26.1, 28.2, 28.3, 44, 46.1, 46.2, 49.1 et 49.3 ont été lus sur
  cnil.fr le 2026-12-10 : provenance de la review, non vérification de
  session — à relire avant usage.
- **Loi 78-17** et décret 2019-536 — jamais de mémoire, vérification en
  session. **Veille** : la version consolidée du décret 2019-536 datée du
  06/12/2026 (Légifrance, contenu non lu) est postérieure à la veille du
  03/11/2026 ; identifier les articles modifiés avant tout usage.
- **CCT** : décision d'exécution applicable et version — à dater.
- **Décisions d'adéquation** (dont cadre UE–États-Unis) — validité en session.
- **Jurisprudence CJUE** transferts, responsabilité — **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- **Recommandations CEPD** mesures supplémentaires — version à dater.
- **SecNumCloud / circulaires cloud de l'État** — version et champ à dater.
- **CRPA** et textes dites-le-nous-une-fois — à vérifier.

## 10. Livrables

- **Avis DPO** (qualification, conformité contractuelle, transferts) →
  `assets/avis-dpo-modele.md`. Intègre la **checklist contractuelle** du
  §5.2 ; écarts contractuels : champ `[À ÉTABLIR]` à réception du projet.
- Éléments obligatoires : qualification motivée de chaque acteur, analyse
  de transfert (existence, outil, mesures), écarts contractuels, niveau de
  risque, recommandation au responsable de traitement (garde-fou §5.2.a du
  `SKILL.md`).

## 11. Double échelle [risque / confiance]

- **Niveau de risque élevé** — questions à poser : transfert hors UE sans outil identifié ? droit extraterritorial sur données sensibles ou d'action sociale ? contrat art. 28 absent d'un marché en cours ? Niveau à fixer d'après le texte lu en session.
- **Niveau de risque critique** — questions à poser : données sensibles ou personnes vulnérables ? chaîne non tracée hors UE ? Niveau et conduite à fixer d'après le texte lu en session.
- **Niveau de risque moyen** — question à poser : qualification d'un prestataire classique, clause à compléter avant notification ?
- **Confiance** : « à vérifier » sur toute version de CCT, adéquation ou
  doctrine cloud non confirmée en session ; « jurisprudentiel » sur Schrems II.

## 12. Checklist de branche

1. Qualification de chaque acteur : sur quelle base (texte lu en session) ?
2. Responsable de traitement nommé (commune / EPCI / CCAS / État) ?
3. STOP RÉGIME appliqué si finalité pénale possible (`SKILL.md` §5.2.b) ?
4. Checklist art. 28 passée intégralement, manquants listés ?
5. **Transfert** : périmètre de l'analyse, outil et mesures, versions datées ou « à vérifier » ?
6. Chaîne de sous-traitance tracée ou signalée comme non tracée ?
7. Commande publique : stade identifié, clauses RGPD proposées pour le
   DCE ; analyse des offres, avenant et passation → **BASCULE vers `dcp-fpt`**,
   incidence financière → **BASCULE vers `dirfi-fpt`** (annoncées ; disponibilité à indiquer, absence
   signalée) ?
8. Conventions inter-entités (CCAS, EPCI) vérifiées ?
9. Sécurité de fond renvoyée à `securite-traitements.md`, sans duplication ?
10. Forme de la conclusion de l'avis (garde-fou §5.2.a) ?
