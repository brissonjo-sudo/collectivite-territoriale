# Branche — Sécurité des traitements

## 1. Périmètre / Exclusions

**Couvre** : les exigences de conformité en matière de sécurité des
traitements (art. 32 RGPD — à confirmer en version consolidée) : sécurité
proportionnée au risque pour les personnes, mesures organisationnelles et
techniques attendues côté conformité, habilitations, traçabilité, sécurité
dès la conception et par défaut, prévention des violations.

**Exclut** : la **mise en œuvre technique** (architecture, PSSI, choix
d'outils, paramétrage) → **BASCULE vers le skill `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) — cette branche fixe les
**exigences** de conformité, pas les solutions techniques ; la gestion d'une
violation avérée → `violations.md` ; les clauses de sécurité contractuelles
et la chaîne de sous-traitance → `sous-traitance-transferts.md` ; le fond
des référentiels ANSSI → doctrine d'appui seulement
(`socle-sources-verification.md` §1).

## 2. Questions couvertes

- Quelles mesures exiger pour ce traitement, ce logiciel, ce téléservice ?
- Le niveau de sécurité actuel est-il proportionné au risque ?
- Comment organiser habilitations et revues d'accès ? Départ d'un agent ?
- Quelle traçabilité pour les accès aux données sensibles ?
- Qui fait quoi entre DPO, RSSI et DSI ?
- Que regarde la CNIL en contrôle ? Comment intégrer la sécurité dès la
  conception d'un projet ?

## 3. Arbre de traitement

1. **Question** : quel traitement, quelles données, quel risque pour les
   **personnes** ?
2. **Variables à lever** (§4) : sensibilité, échelle, vulnérabilité,
   existant sécurité, acteurs (DSI, RSSI, prestataires).
3. **Décision** : évaluer le risque pour les personnes → confronter aux
   mesures socles (doctrine CNIL datée) → identifier les écarts → formuler
   les **exigences** (pas les solutions) → répartir les rôles (§5.5) ;
   mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
4. **Vérification** : matrice §2.2 du `SKILL.md` — art. 32 RGPD (à
   confirmer en version consolidée), référentiels
   CNIL/ANSSI, obligations sectorielles : socle-sources.
5. **Livrable** : avis DPO (§10) ; projet nouveau à risque → `aipd.md`.

## 4. Variables à lever

- **Régime applicable** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md` §5.2.b). Exigences de journalisation et de sécurité du titre III de la loi 78-17 — art. 101 (LEGIARTI000037817668) et art. 99 (LEGIARTI000037817663).
  > Sortie sans texte reçu : « Point à vérifier — exigences de journalisation et de sécurité du titre III de la loi 78-17 — loi 78-17, art. 101 (LEGIARTI000037817668) (⚠️ non vérifié) et art. 99 (LEGIARTI000037817663) (⚠️ non vérifié) ».
- **Responsable de traitement** et opérateur technique (DSI interne, EPCI
  mutualisé, prestataire → `sous-traitance-transferts.md`).
- **Données** : catégories, données sensibles, NIR, données pénales ?
- **Personnes** : mineurs, bénéficiaires de l'action sociale, agents ?
- **Échelle et supports** : SI, postes nomades, **papier**, messagerie.
- **Existant** : mots de passe, comptes, sauvegardes, journalisation,
  sensibilisation — état réel, pas déclaré.
- **Obligations sectorielles** : téléservice (RGS — à vérifier), santé,
  social ?
- **Outil hébergé ou intégrant de l'IA** : quels documents et données sont
  ingérés, sont-ils tous utiles à la mission ? L'outil peut-il montrer à un
  agent un document qu'il ne peut pas ouvrir lui-même ? Que gardent les
  journaux (requêtes, réponses), combien de temps, pour qui ? Une
  rectification ou un effacement atteint-il les copies et les index ?

## 5. Règles métier

### 5.1 Proportionnalité au risque pour les personnes

- **Critère d'évaluation du niveau de sécurité** — RGPD, art. 32.1.
  > Sortie sans texte reçu : « Point à vérifier — critère d'évaluation du niveau de sécurité (risque pour les personnes) — RGPD, art. 32.1 ».
- **Grille d'évaluation du risque et pratique de contrôle de la CNIL** — RGPD, art. 32.1 ; doctrine CNIL (guide sécurité), version à dater.
  > Sortie sans texte reçu : « Point à vérifier — grille vraisemblance × gravité et pratique de contrôle de la CNIL — RGPD, art. 32.1 ; doctrine CNIL (guide sécurité), version à dater ».
- **Contenu des exigences de sécurité du traitement** — RGPD, art. 32.1 a à d.
  > Sortie sans texte reçu : « Point à vérifier — contenu des exigences de sécurité du traitement — RGPD, art. 32.1 a à d ».
- **Nature de l'obligation de sécurité** — RGPD, art. 32.1 ; qualification doctrinale → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — nature de l'obligation de sécurité (qualification) — qualification doctrinale, à rechercher en session ; RGPD, art. 32.1 ».

### 5.2 Référentiels d'appui

- **Guide sécurité CNIL** — version à dater et à confirmer sur cnil.fr.
  > Sortie sans texte reçu : « Point à vérifier — valeur et version du guide sécurité de la CNIL — guide sécurité CNIL, à dater et confirmer sur cnil.fr ».
- **Référentiels ANSSI** (hygiène informatique, guides sectoriels) — valeur pour fonder une affirmation normative.
  > Sortie sans texte reçu : « Point à vérifier — valeur des référentiels ANSSI pour fonder une affirmation normative — référentiels ANSSI (version à dater) ».
- **Guide ANSSI sur l'IA générative reliée à un corpus documentaire** (ANSSI-PA-119) — données ingérées, droits d'accès, journaux, conservation ; mesures techniques → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — recommandations de sécurité pour une IA générative reliée à un corpus documentaire (données ingérées, droits d'accès, journaux, conservation) et leur valeur — ANSSI-PA-119, version à dater ».
  - **Guide reçu en session** : **citer entre guillemets**, avec l'identifiant de la recommandation, les phrases **entières** du guide qui répondent à la question, chacune **une seule fois**, sans les reformuler, et dire que la sélection n'est pas complète. Le statut du guide se dit par la **seule citation** de son avertissement, quand il est reçu, sans le résumer ni le redire autrement. Quand la condition d'une phrase est posée par une phrase précédente, citer les deux. Un résumé, une réponse courte ou une liste finale y renvoient par le seul identifiant, sans en redonner le contenu.
  - Une recommandation du guide n'est **jamais** reprise comme une « exigence », une obligation ou un état acquis. Ce que le DPO en tire pour le projet, moment d'agir compris, se dit à part et en son nom (« Je recommande… »), sans l'attribuer au guide.
- **Obligations sectorielles (RGS)** — applicabilité aux téléservices ; exigences propres aux téléservices → `secteur-collectivites.md`.
  > Sortie sans texte reçu : « Point à vérifier — applicabilité du RGS aux téléservices — RGS, champ et version à vérifier ».

### 5.3 Mesures socles attendues en contrôle

Mesures socles attendues en contrôle — guide sécurité CNIL (version à préciser) :

- **Authentification**
- **Habilitations par profil**
- **Journalisation** des accès et des opérations
- **Chiffrement des postes nomades** et supports mobiles
- **Sauvegardes**
- **Sensibilisation** des agents et élus
- **Papier**
  > Sortie sans texte reçu : « Point à vérifier — mesures socles attendues en contrôle (nature et contenu) — guide sécurité CNIL, version à dater ».
  >
  > Sortie sans texte reçu : « Point à vérifier — application du RGPD aux fichiers papier structurés — RGPD, champ d'application matériel — article à lire en session ».

### 5.4 Habilitations et traçabilité

- Applique le **besoin d'en connaître** et la **revue périodique** des habilitations — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — besoin d'en connaître et revue périodique des habilitations — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater ».
- **Départs et mobilités d'agents** — circuit RH (fond statutaire → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité)).
  > Sortie sans texte reçu : « Point à vérifier — traitement des comptes lors des départs et mobilités d'agents — guide sécurité CNIL, version à dater ».
- **Traçabilité des accès aux données sensibles** (social, santé, pénal) — durées de conservation des journaux.
  > Sortie sans texte reçu : « Point à vérifier — traçabilité des accès aux données sensibles et durées de conservation des journaux — guide sécurité CNIL et recommandation CNIL sur la journalisation, à dater ».

### 5.5 Rôles du DPO et mise en œuvre technique

- **Répartition des rôles entre DPO, RSSI et mise en œuvre technique** — RGPD, art. 39 et art. 38.6 ; garde-fou `SKILL.md` §5.2.a ; mise en œuvre technique → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — répartition des rôles entre DPO, RSSI et mise en œuvre technique — RGPD, art. 39 et art. 38.6 ».
- **Dialogue entre le DPO et la mise en œuvre technique** — RGPD, art. 39 et art. 38.6 ; → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — répartition des rôles entre DPO, RSSI et mise en œuvre technique — RGPD, art. 39 et art. 38.6 ».
- Mise en œuvre technique, architecture, PSSI → **BASCULE vers `dsi-fpt`**
  (disponibilité à indiquer ; si absent : limite signalée, fond non traité),
  annoncée avant tout volet technique, jamais regroupée en fin de réponse
  (`SKILL.md` §5.4). Dès la **première mention** du volet, réponse courte
  comprise, la phrase nomme le skill et dit sa disponibilité. Ce renvoi
  complet se fait **une seule fois** ; une phrase qui reprend ensuite le nom
  du skill redit sa disponibilité, et aucune ne rappelle le renvoi sans lui
  (« volet confié plus haut »). Si la question
  comporte un volet technique, ce renvoi est **obligatoire**, réponse courte
  comprise. Après ce renvoi, le DPO garde le volet données : une **question de
  fait** ou un **résultat attendu** pour les personnes, dit en son nom (« un
  agent ne doit pas voir, par l'outil, un document qu'il ne peut pas ouvrir
  lui-même »). Il ne choisit ni cloisonnement, ni découpage des documents, ni
  réglage, même sans nommer d'outil et même marqué `[À ÉTABLIR]`. Dans une
  AIPD, `dsi-fpt` **fournit les mesures
  techniques** ; le DPO **conduit** l'AIPD et évalue la couverture du risque.
  Si `dsi-fpt` n'est pas installé : signaler la limite, ne pas prescrire de
  solution technique.

### 5.6 Sécurité dès la conception et par défaut

- **Protection dès la conception et par défaut** — RGPD, art. 25 — à confirmer en version consolidée.
  > Sortie sans texte reçu : « Point à vérifier — contenu de l'exigence de protection dès la conception et par défaut — RGPD, art. 25 — à confirmer en version consolidée ».
- Fais intervenir le DPO **en amont** des projets (cahier des charges, DCE
  → `sous-traitance-transferts.md` §5.3), pas à la mise en service.
- Projet à risque élevé probable → vérifier l'obligation d'AIPD → `aipd.md`.

## 6. Procédures et délais

- **Projet nouveau** : exigences de sécurité au cahier des charges → avis
  DPO avant décision → contrôle avant mise en service.
- **Cycle de vie** : revue périodique des habilitations, tests de
  restauration des sauvegardes, campagnes de sensibilisation — planifier et
  tracer ces échéances (la preuve compte autant que la mesure).
- **Incident de sécurité** : atteinte possible à des données personnelles → basculer immédiatement vers `violations.md` (délai de notification — RGPD, art. 33.1 ; calcul et point de départ traités dans `violations.md`).
  > Sortie sans texte reçu : « Point à vérifier — délai de notification d'une violation et son plafond — RGPD, art. 33.1 ».
- Aucune valeur chiffrée (mot de passe, journaux) citée de mémoire.

## 7. Déclencheurs de vérification

Socle-sources obligatoire (matrice §2.2 du `SKILL.md`) pour : contenu et
portée des art. 25 et 32 RGPD (à confirmer en version consolidée) ; version en vigueur du guide sécurité CNIL et
de toute recommandation chiffrée (mots de passe, journalisation) ;
applicabilité du RGS à un téléservice ; exigences propres au régime
Police-Justice ; obligation d'AIPD (→ `aipd.md`) ; toute sanction CNIL
invoquée comme précédent (→ `relations-cnil.md`).

## 8. Pièges & confusions fréquentes

- **Rapport entre conformité RGPD et sécurité informatique** — RGPD, art. 32.
  > Sortie sans texte reçu : « Point à vérifier — rapport entre conformité RGPD et sécurité informatique — RGPD, art. 32 ».
- **Rôle du DPO face au choix des outils et à la PSSI** — RGPD, art. 38.6.
  > Sortie sans texte reçu : « Point à vérifier — conflit d'intérêts du DPO qui choisit les outils ou rédige la PSSI — RGPD, art. 38.6 ».
- **Comptes partagés en mairie (compte commun d'accueil, session ouverte)** — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — comptes partagés et traçabilité — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater ».
- **Accès de la hiérarchie et besoin d'en connaître** — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater.
  > Sortie sans texte reçu : « Point à vérifier — accès de la hiérarchie sans besoin d'en connaître — RGPD, art. 32.1 ; guide sécurité CNIL, version à dater ».
- **Fichiers papier en mairie** — RGPD, champ d'application matériel.
  > Sortie sans texte reçu : « Point à vérifier — application du RGPD aux fichiers papier structurés — RGPD, champ d'application matériel — article à lire en session ».
- **Valeur normative des mesures socles CNIL** — guide sécurité CNIL, version à dater ; RGPD, art. 32.1.
  > Sortie sans texte reçu : « Point à vérifier — valeur normative des mesures socles de la CNIL — guide sécurité CNIL, version à dater ; RGPD, art. 32.1 ».
- **Certification d'un prestataire** — RGPD, art. 28 et art. 32 ; pointeur → `sous-traitance-transferts.md`.
  > Sortie sans texte reçu : « Point à vérifier — effet de la certification d'un prestataire sur la responsabilité du responsable de traitement — RGPD, art. 28 et art. 32 ».

## 9. Données / références à vérifier

- Art. 25 et 32 RGPD — « à confirmer en version consolidée ». L'art. 32.1
  a été lu sur cnil.fr le 2026-12-10 : provenance de la review, non
  vérification de session — à relire avant usage. L'art. 25 n'a pas été
  lu.
- Dispositions correspondantes de la **loi 78-17** (dont Police-Justice,
  journalisation : art. 99 et 101, §4) — relevées le 2026-12-10, à relire
  en session ; aucune autre de mémoire, vérification en session
  obligatoire.
- **Guide sécurité CNIL** — version à dater à chaque citation.
- **Recommandations CNIL chiffrées** (mots de passe, journaux) — valeur et
  version à vérifier.
- **RGS** et textes d'application aux téléservices — champ et vigueur à vérifier.
- **Référentiels ANSSI** mobilisés — version à dater, valeur non normative.
  [ANSSI-PA-119](https://messervices.cyber.gouv.fr/documents-guides/Guide_Securisation_des_systemes_d_IA_generative_augmentee_par_recuperation.pdf)
  (IA générative reliée à un corpus) : version 1.0 du 2026-10-13, lue le
  2026-12-22 — à relire avant usage. Le lien sert à retrouver le guide, il ne
  prouve pas sa lecture ; lien rompu : chercher l'identifiant sur le site de
  l'ANSSI.
- Toute **sanction CNIL** citée en illustration — à rechercher en session.

## 10. Livrables

- **Avis DPO** (exigences de sécurité, écarts, recommandations) →
  `assets/avis-dpo-modele.md`.
- Éléments obligatoires : rappel du risque pour les **personnes**, écarts
  constatés vs mesures socles (doctrine datée), exigences hiérarchisées,
  répartition DPO / DSI, niveau de risque, recommandation au responsable de
  traitement — jamais de prescription d'outil (garde-fou §5.2.a du
  `SKILL.md`).
- Besoin d'AIPD ou de fiche de registre → `aipd.md` / `gouvernance-registre.md`.

## 11. Double échelle [risque / confiance]

- **Niveau de risque critique** — questions à poser : données sensibles ou personnes vulnérables sans mesure socle ? Niveau et conduite à fixer d'après le texte lu en session.
- **Niveau de risque élevé** — questions à poser : téléservice, comptes partagés sur un SI métier, sauvegarde testée ? Niveau à fixer d'après le texte lu en session.
- **Niveau de risque moyen** — questions à poser : écart ponctuel, traitement peu sensible, revue d'habilitations ?
- **Confiance** : « stable » sur la proportionnalité ; « à vérifier » sur
  toute valeur chiffrée ou version de référentiel ; « jurisprudentiel » sur
  l'appréciation du « niveau adapté » en sanction.

## 12. Checklist de branche

1. Base d'évaluation du risque (texte lu en session) ?
2. STOP RÉGIME appliqué si finalité pénale possible (`SKILL.md` §5.2.b) ?
3. Responsable de traitement et opérateur technique identifiés ?
4. Statut des mesures socles et version du guide CNIL (datée ou « à vérifier ») ?
5. Aucune valeur chiffrée citée de mémoire ?
6. Habilitations : besoin d'en connaître, revue, départs traités ?
7. Le **papier** a-t-il été couvert ?
8. Frontière avec la mise en œuvre technique : **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) (§5.4 du `SKILL.md`) ?
9. Violation possible → `violations.md` ? AIPD requise → `aipd.md` ?
10. Forme de la conclusion de l'avis (garde-fou §5.2.a) ?
    > (garde-fou §5.2.a) ?
