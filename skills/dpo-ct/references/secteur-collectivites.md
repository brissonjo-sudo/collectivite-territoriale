# Branche — Traitements sectoriels des collectivités

> **Table des matières** — fichier long (environ 450 lignes) : lire le §1 (périmètre)
> puis aller **directement** à la sous-famille concernée en §5 plutôt que de
> tout relire. Les §6 à 12 (procédures, pièges, livrables, checklist)
> s'appliquent transversalement à toutes les familles.
>
> §1 Périmètre/exclusions · §2 Questions couvertes · §3 Arbre de traitement ·
> §4 Variables à lever · **§5 Règles métier par famille** : 5.1 état civil ·
> 5.2 élections · 5.3 scolaire/périscolaire · 5.4 action sociale (CCAS) ·
> 5.5 urbanisme/GRU · 5.6 vidéoprotection · 5.7 RH · 5.8 cimetières ·
> 5.9 téléservices/communication · 5.10 open data · 5.11 archives ·
> §6 Procédures et délais · §7 Déclencheurs de vérification · §8 Pièges ·
> §9 Données à vérifier · §10 Livrables · §11 [risque/confiance] ·
> §12 Checklist.

## 1. Périmètre / Exclusions

**Couvre** : la conformité des familles de traitements communaux — état
civil, élections, scolaire, action sociale, urbanisme et GRU,
vidéoprotection (volet données), RH (volet conformité), funéraire,
téléservices et communication, open data, archives. Branche « terrain » :
elle applique les branches transverses aux métiers de la collectivité.

**Exclut** : le fond des obligations transverses (registre →
`gouvernance-registre.md` ; AIPD → `aipd.md` ; droits et information →
`droits-personnes.md` ; sous-traitance → `sous-traitance-transferts.md` ;
sécurité → `securite-traitements.md`) ; le volet autorisation et doctrine
d'emploi de la vidéoprotection → skill **dpm-fpt** ; le fond statutaire RH →
skill **drh-fpt** ; la qualification du régime → `analyse-situation.md`.

---

## 2. Questions couvertes

- « Ce traitement communal est-il conforme ? Que régulariser ? »
- « Qui est responsable de traitement (commune, CCAS, État) ? »
- « Peut-on publier / transmettre / réutiliser ces données d'administrés ? »
- « Faut-il une AIPD ? Quelle durée de conservation ? »
- « Le maire / un élu peut-il utiliser ce fichier pour communiquer ? »

---

## 3. Arbre de traitement

`question → variables à lever → décision → vérification → livrable`

1. Passer par le routeur (`analyse-situation.md`) : données personnelles ?
   finalité ? **régime** ? **responsable de traitement** ?
2. Identifier la **famille sectorielle** (§5) et lire sa sous-section.
3. Repérer le **texte sectoriel** qui impose ou encadre le traitement : il
   peut fixer base légale, durées, destinataires, publicité.
4. Dérouler les points de conformité (base légale, registre, information,
   durées, destinataires, sécurité, AIPD) ; vérifier les points de la
   matrice §2.2 du `SKILL.md` (déclencheurs §7).
5. Conclure par le livrable adapté (§10) — recommandation, jamais décision
   (garde-fou §5.2.a du `SKILL.md`).

---

## 4. Variables à lever

- **Responsable de traitement réel** : commune, EPCI, CCAS (personne morale
  distincte), État (maire agissant en son nom), responsabilité conjointe —
  point décisif, source de la moitié des erreurs sectorielles.
- **Régime** : RGPD ou Police-Justice → `analyse-situation.md` §2.
- **Texte sectoriel applicable** et ce qu'il fixe (durée, publicité,
  destinataires, caractère obligatoire).
- **Personnes concernées** : mineurs, bénéficiaires de l'action sociale,
  personnes âgées → risque relevé, AIPD probable.
- **Catégories de données** : sensibles, infractions, NIR.
- **Sous-traitants** : éditeur métier, portail familles, prestataire de
  paiement, hébergeur — et localisation.
- **Diffusion envisagée** : publication, transmission, open data →
  occultation ou anonymisation préalable ?

---

## 5. Règles métier — par famille de traitements

### 5.1 État civil et affaires générales

- Le maire agit comme **officier d'état civil au nom de l'État** :
  répartition des responsabilités État / commune à **vérifier au cas par
  cas** — ne pas inscrire d'office la commune comme responsable unique.
- Registres d'état civil : **textes propres** — code civil et IGREC
  (durées, publicité, délivrance), à vérifier en version en vigueur. Le
  RGPD ne les écrase pas (*lex specialis*, socle §1).
- **COMEDEC** : dispositif national encadré — vérifier la convention et le
  rôle de la commune. **Recensement citoyen** : traitement imposé, base
  légale et transmission au ministère à situer dans les textes (à vérifier).
- Vigilances : délivrance d'actes à des tiers (conditions strictes, à
  vérifier), généalogistes (§5.8), sécurité des registres. Accès aux
  actes ≠ droit d'accès RGPD → `droits-personnes.md`.

### 5.2 Élections

- **Listes électorales** : tenues via le répertoire électoral unique (REU) ;
  répartition des rôles **INSEE / commune** à vérifier avant de qualifier.
- **Communication des listes** : droit de communication organisé par le
  code électoral (électeurs, candidats) sous conditions — finalité
  électorale, non-usage commercial — à vérifier en version consolidée. Ce
  régime spécial prime le raisonnement générique.
- **Frontière stricte fichiers collectivité / usage politique** : les
  fichiers de la collectivité (administrés, GRU, invités) ne servent
  **jamais** la propagande d'un candidat ou d'un élu — **détournement de
  finalité**. Doctrine CNIL élections : à citer **avec sa date de version**.
- Vigilances : période préélectorale (tracer les demandes de listes) ; la
  prospection par les candidats relève de leur propre conformité.

### 5.3 Scolaire, périscolaire, petite enfance

- **Mineurs = personnes vulnérables** : risque relevé d'office ; **AIPD
  fréquente** — vérifier les listes CNIL → `aipd.md`.
- Points de conformité : inscriptions, transports, cantine (régimes
  alimentaires = données révélatrices possibles de convictions ou de
  santé), **portails familles** et **paiement en ligne**
  (→ `sous-traitance-transferts.md`).
- **PAI et données de santé** : données sensibles (art. 9 RGPD — à
  confirmer en version consolidée) ; accès limité au personnel habilité,
  pas de diffusion large des protocoles.
- **Photos des enfants** : autorisation parentale distincte par usage ;
  cumul droit à l'image + données personnelles (§5.9, piège §8).
- **Base élèves / ONDE** : traitement de l'Éducation nationale — la commune
  reste responsable de ses fichiers et de ses transmissions (à vérifier).
- Renvois : information des familles → `droits-personnes.md` ; durées →
  référentiels CNIL datés + archives §5.11.

### 5.4 Action sociale (CCAS / CIAS)

- **Le CCAS est une personne morale distincte** : responsable de traitement
  à part entière (registre, mentions propres) ; ne pas le fondre dans la
  commune.
- **Données sensibles par nature** (santé, précarité, vie familiale) :
  risque élevé par défaut ; AIPD à examiner systématiquement → `aipd.md`.
- **Registre canicule / personnes vulnérables** : base légale propre, CGCT
  et textes du plan d'alerte — à vérifier. Information obligatoire ;
  destinataires limités (transmission au préfet encadrée — à vérifier).
- **Domiciliation** : procédure CASF (à vérifier) ; population très
  vulnérable, confidentialité renforcée. **Aide sociale légale /
  facultative** : distinguer — textes, destinataires et durées diffèrent.
- **Secret professionnel des travailleurs sociaux** : s'ajoute au RGPD ; le
  partage d'informations obéit à ses propres règles (CASF — à vérifier).
  Les deux cadres se cumulent.
- Renvois : demandes de tiers → `droits-personnes.md` ; logiciels métier
  → `sous-traitance-transferts.md`.

### 5.5 Urbanisme, logement, GRU

- **Autorisations d'urbanisme** : téléservice SVE et dématérialisation ADS —
  obligations issues du CRPA et des textes de dématérialisation, à
  vérifier. Qualifier les rôles (commune, centre instructeur, plateformes).
- **Publicité vs données des pétitionnaires** : documents publics dans les
  conditions des textes, mais la mise en ligne impose l'**occultation des
  données personnelles** non nécessaires (coordonnées, signatures) —
  doctrine CNIL/CADA à dater. Ne jamais publier un dossier brut.
- **Signalements des administrés** : données sur l'auteur ET la personne
  visée ; information des deux à examiner (art. 14 — à confirmer) ; durées
  courtes ; finalité répressive → STOP RÉGIME (`analyse-situation.md` §2).
- **GRU et courriers** : minimiser les champs libres (proscrire les
  commentaires subjectifs) ; durées liées à la demande, référentiels CNIL
  datés ; formulaires et hébergement → §5.9.

### 5.6 Vidéoprotection et sécurité

- **Renvoi principal** : autorisation préfectorale (CSI), doctrine d'emploi,
  déport aux forces de l'État → skill **dpm-fpt**. Ne pas dérouler ici.
- Volet données traité ici : **registre** (→ `gouvernance-registre.md`) ;
  **information du public** (CSI, art. R. 253-6 I : affiches ou panonceaux
  avec pictogramme de caméra, mentionnant au moins le responsable, les
  finalités et les droits, le reste par tout autre moyen ; doctrine CNIL à
  dater) ; **durées** (fixées par l'autorisation et les textes — aucune
  valeur de mémoire) ; **droits des personnes filmées** (CSI, art.
  R. 253-6 : exercice direct auprès du responsable selon le titre de la loi
  78-17, droit de visionnage, pas d'opposition → `droits-personnes.md`
  §5.10) ; **AIPD** (surveillance systématique d'un lieu
  public = risque élevé, listes CNIL à vérifier → `aipd.md`).
- **Caméras-piétons et vidéoverbalisation** : régime **Police-Justice**
  probable → `analyse-situation.md` §2 ; opérationnel → **dpm-fpt**. Un
  même parc peut relever de **deux régimes selon la finalité** : découper.

### 5.7 Ressources humaines

- **Renvoi principal** : fond statutaire (carrière, paie, discipline) →
  skill **drh-fpt**. Ne pas dérouler ce fond ici.
- Conformité RH traitée ici : **SIRH et dossiers agents** (registre,
  durées — référentiels CNIL datés + archives §5.11, habilitations) ;
  **badgeage** (finalité, proportionnalité) ; **géolocalisation des
  véhicules** (finalités admises limitées, désactivation hors service —
  doctrine CNIL à dater) ; **vidéosurveillance des locaux** (pas de
  surveillance permanente des postes) ; **données syndicales** = **données
  sensibles** (art. 9 — à confirmer) — cloisonner, hors dossier de carrière.
- Tout dispositif de contrôle **mis en place par l'employeur** :
  **information des personnes concernées** (RGPD, art. 13 si collecte
  auprès de la personne, art. 14 sinon ; modalités : `droits-personnes.md`
  §5.1) et **consultation de l'instance** : le CST connaît du
  fonctionnement des services et des dispositifs de régulation de
  l'utilisation des outils numériques (CGFP, art. L. 253-5 1° et 7°) et
  est saisi pour avis des projets de décision relatifs au fonctionnement et
  à l'organisation des services (art. R. 253-7 1°) — lus le 07/12/2026 ;
  nécessité de la saisine au cas par cas →
  **drh-fpt**. Accès de l'agent à son dossier → `droits-personnes.md`.
- **Captation par un agent** (enregistrement audio ou vidéo, objet connecté
  porté en service : lunettes, montre, dictaphone) — distinguer le champ du
  RGPD de la responsabilité. Identifier qui décide des **finalités et moyens**
  pour chaque opération (captation, conservation, réutilisation, diffusion) :
  art. 4.7 et, en cas de décisions conjointes, art. 26. Ni le port par un agent
  ni la propriété de l'appareil ne suffisent à qualifier le responsable.
  - **l'agent, à ses propres fins** : l'art. 2.2.c exclut l'activité
    « strictement personnelle ou domestique ». Cette exception **n'est pas
    acquise** au travail. La [déclaration 1/2026 du CEPD](https://www.edpb.europa.eu/system/files/2026-11/20261013_edpb_012026_statement_smart-glasses_en.pdf)
    (13/10/2026, points 13–14) écarte l'exception si des lunettes connectées
    sont utilisées dans une activité professionnelle, officielle ou politique.
    Le CEPD présente ce texte comme des réflexions préliminaires et demande
    une appréciation au cas par cas : c'est son interprétation sur les
    lunettes, pas une décision de justice ni une règle propre à tous les
    objets. CJUE, 4e ch., 11/12/2014,
    C-212/13 (directive 95/46 ;
    points 29, 31 et 33 lus par extraits sur EUR-Lex le 07/12/2026) :
    dérogation d'interprétation stricte, limitée à la sphère
    « exclusivement » personnelle ou domestique ; une caméra couvrant même
    partiellement l'espace public n'en relève pas — sa transposition au
    travail est une inférence. Ne donner à l'agent aucune assurance que son
    enregistrement échappe au RGPD ;
  - **la collectivité** : si elle détermine les finalités et moyens d'une
    captation (ex. réunion enregistrée pour établir le compte rendu), examiner
    base légale, minimisation, information, durée, accès et registre. Une
    captation prise de sa propre initiative par un agent ne rend pas la
    collectivité responsable d'office et ne l'exonère pas d'office non plus.
    Distinguer une éventuelle utilisation ultérieure par la collectivité
    (conservation, instruction d'un dossier ou diffusion) : qualifier cette
    opération et sa base légale avant usage, sans en déduire la licéité de
    l'enregistrement initial. Si les rôles restent incertains → DPO et
    `recherche-juridique`.
- **Règle interne** (note encadrant appareils et enregistrements) :
  inférence du dossier — une note qui interdit ou restreint des appareils ne
  crée pas en soi de traitement ; une note qui organise l'enregistrement en
  crée un (volet traité ici). Vérifier finalité, minimisation (art. 5.1.c)
  et base légale. Pour une mission d'intérêt public, rattacher la nécessité
  du traitement à une mission fondée en droit (art. 6.1.e et 6.3) ; l'intérêt
  légitime de l'art. 6.1.f est exclu pour les autorités publiques **dans
  l'exécution de leurs missions**, pas par le seul statut public. L'art. 88
  permet des règles nationales plus spécifiques pour les relations de
  travail ; vérifier leur existence et leur champ. Informer les personnes
  et vérifier la saisine de l'instance. **Règle de prudence,
  non prouvée** : une interdiction générale se motive par les besoins du
  service et se limite (lieux, moments, fonctions). Auteur, opposabilité,
  obligations de l'agent, discipline et preuve → **drh-fpt** ; outils
  d'enregistrement approuvés et terminaux → **dsi-fpt** ; qualification
  pénale → `recherche-juridique`.
- **Doctrine datée** : CNIL, « Les lunettes connectées : la CNIL appelle à
  la vigilance » (11/05/2026) — vise les utilisateurs, rien sur l'employeur.
  La fiche CNIL de 2009 sur l'écoute des appels au travail est indiquée
  « obsolète » par la CNIL : ne pas la citer comme doctrine actuelle.
- **Listes nominatives d'agents** (affichage, diffusion, organigramme) :
  minimisation (art. 5.1.c) : ne diffuser que ce que la finalité exige.
  **Candidatures au CST** : distinguer la liste régulièrement déposée
  (mentions prévues à [R. 211-58](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050546957))
  des déclarations signées qui accompagnent le dépôt : ne pas afficher ces
  pièces. [R. 211-88](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050547025)
  impose l'affichage dans la collectivité ou l'établissement auprès duquel
  le CST est placé, avec la répartition des suffrages en cas de candidature
  commune. Limiter l'affichage aux mentions nécessaires ; ne pas en déduire
  une autorisation de mise en ligne ou de rediffusion plus large. CAP, CCP
  et autres listes : vérifier leurs textes propres. Fond électoral → **drh-fpt**.

### 5.8 Cimetières et funéraire

- **Concessions et registres** : encadrés par le CGCT (à vérifier) ; durées
  longues (concessions + archives §5.11) — pas de minimisation standard.
- Le RGPD protège les **vivants** ; les données des défunts relèvent d'un
  régime particulier (directives post-mortem, loi 78-17 — à vérifier) et
  révèlent souvent des données sur les vivants (filiation).
- **Généalogistes** : distinguer archives publiques communicables (délais
  du code du patrimoine — à vérifier) et fichiers vivants de gestion.
  Tracer les communications.

### 5.9 Téléservices, site web, communication

- **Cookies et traceurs** : consentement préalable sauf exemptions —
  doctrine CNIL à citer **avec sa date de version** ; auditer le site réel,
  pas la promesse de l'éditeur.
- **Formulaires en ligne** : minimisation, mention d'information (art. 13 —
  à confirmer) au point de collecte, champs facultatifs signalés.
- **Newsletters** : cas où le **consentement est la bonne base légale**
  (exception au socle §4) — inscription libre, pas de pré-cochage.
- **Photos et vidéos d'événements** : **droit à l'image ET protection des
  données cumulés** (piège §8) ; autorisation par support ; mineurs → §5.3.
- **Réseaux sociaux de la commune** : la commune répond de ses pages
  (statistiques d'audience — jurisprudence CJUE via `recherche-juridique`) ;
  modérer les commentaires nominatifs ; aucun ciblage depuis les fichiers.
- **Bulletin municipal** : publications nominatives à fonder ; la rubrique
  état civil suppose l'accord des intéressés — doctrine à vérifier et dater.
- Renvois : hébergeur, éditeur, emailing → `sous-traitance-transferts.md` ;
  sécurité du site → `securite-traitements.md`.

### 5.10 Open data et réutilisation

- **Obligation d'ouverture** : CRPA et loi pour une République numérique —
  périmètre et seuils à vérifier. L'ouverture ne neutralise **jamais** la
  protection des données ; les deux corpus s'articulent.
- **Règle d'or avant publication** : anonymisation réelle (démontrable —
  doctrine CNIL/CEPD à dater), occultation, ou texte permettant la
  diffusion — à vérifier au cas par cas.
- **Délibérations et actes en ligne** : occulter les données personnelles
  avant mise en ligne — doctrine CNIL/CADA à dater. La transparence de
  l'acte n'exige pas l'exposition des personnes.
- **Subventions** : publication des données essentielles encadrée par des
  textes propres (à vérifier) ; distinguer personnes morales et physiques.
- Vigilance : un jeu « pseudonymisé » reste personnel ; la réidentification
  par croisement est le risque central à l'échelle communale.

### 5.11 Archives

- **Renvoi sans duplication** : appliquer le réflexe « archives publiques »
  du socle (`socle-sources-verification.md` §4) — effacement RGPD articulé
  avec le code du patrimoine et le visa d'élimination (à confirmer).
- Une seule consigne ici : **aucune conclusion « supprimer / purger » sans
  ce croisement**. Une durée d'utilité courante débouche sur un sort final
  (élimination visée ou versement), pas sur une suppression sèche.

---

## 6. Procédures et délais

- Pas de délai propre : 72 h, 1 mois, consultation → branches transverses.
- Séquence **mise en conformité d'un service existant** : cartographier →
  registre → bases légales et durées (textes sectoriels d'abord) →
  information → sous-traitants et sécurité → prioriser par risque (§11).
  Annoncer les hypothèses ; demander ce qui manque.

---

## 7. Déclencheurs de vérification

Appliquer le socle-sources (matrice §2.2 du `SKILL.md`) avant de conclure
sur :

- la **base légale** et toute **durée de conservation** d'un traitement
  sectoriel (texte imposant le traitement, référentiel CNIL daté) ;
- le **régime de publicité ou de communication** d'un document (état civil,
  listes électorales, urbanisme, actes en ligne) ;
- la **répartition des responsabilités** commune / État / CCAS / EPCI ;
- le caractère **obligatoire d'une AIPD** (listes CNIL en vigueur) ;
- toute **doctrine CNIL ou CADA** mobilisée (version à dater) ;
- la **qualification de régime** aux frontières PM (`analyse-situation.md`) ;
- l'**exception domestique** et le responsable d'une captation par un agent
  (§5.7 : doctrine datée, aucune décision lue sur le lieu de travail).

---

## 8. Pièges & confusions fréquentes

- **« Traitement imposé par l'État = commune dispensée »** : faux. La
  commune conserve des obligations sur son périmètre (registre, sécurité,
  information). Déterminer qui fait quoi, jamais « personne ».
- **Publier des délibérations ou arrêtés nominatifs sans occultation**
  (§5.10) : transparence de l'acte ≠ exposition des personnes.
- **Réutiliser un fichier de service pour la communication ou les vœux du
  maire** : détournement de finalité, aggravé en période électorale (§5.2).
  Bloquer ; proposer la voie licite (consentement dédié).
- **Confondre droit à l'image et protection des données** : les deux
  s'appliquent — une autorisation d'image ne vaut pas conformité RGPD, et
  inversement.
- **Fondre le CCAS dans la commune** (§5.4) : registres, mentions et
  réponses aux personnes erronés en cascade.
- **Retenir le consentement pour un service public obligatoire** :
  requalifier (socle §4) ; pertinent pour le seul facultatif.
- **Conclure « supprimer » sans le croisement archives** (§5.11).
- **Analyser la vidéoverbalisation sous le seul RGPD** : erreur de régime →
  `analyse-situation.md` §2.
- **Faire de la collectivité, d'office, le responsable d'un enregistrement
  fait par un agent** (§5.7), ou écrire qu'un enregistrement de réunion est
  « illégal » sans la qualification pénale de `recherche-juridique`.

---

## 9. Données / références à vérifier

Ne jamais citer de mémoire ; vérifier en version consolidée ou dater :

- Code civil et IGREC (état civil : tenue, publicité, délivrance).
- Code électoral (REU, communication des listes, conditions).
- Code de l'éducation (transmissions scolaires, ONDE).
- CGCT (registre canicule, cimetières, publicité des actes).
- CASF (domiciliation, aide sociale, partage d'informations).
- Code de l'urbanisme + CRPA (SVE, ADS, publicité, open data) ; loi pour
  une République numérique (seuils).
- CSI (vidéoprotection, caméras-piétons — via `dpm-fpt`).
- Code du patrimoine (communicabilité, élimination).
- Référentiels et durées CNIL sectoriels (collectivités, GRU, RH, vidéo) ;
  doctrine élections, cookies et traceurs, publication des documents
  administratifs (CNIL/CADA) ; listes AIPD — **toujours dater la version**.
- [RGPD consolidé](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504),
  art. 2.2.c, 4.7, 5.1.c, 6, 13, 14, 26 et 88 (consultés le 07/12/2026) ;
  CJUE C-212/13 ; CNIL 11/05/2026 ; déclaration CEPD 1/2026 du 13 octobre
  2026, points 13–14 (consultée le 07/12/2026) — captation par un agent (§5.7).

---

## 10. Livrables

- **Avis DPO sectoriel** → `assets/avis-dpo-modele.md`.
- **Fiche de registre** par traitement → `assets/fiche-registre-modele.md`.
- **AIPD** (scolaire, action sociale, vidéo) → `assets/aipd-modele.md`.
- **Mention d'information** → `assets/mention-information-modele.md`.
- **Réponse à une demande de droits** → `assets/reponse-droits-modele.md`.
- Éléments obligatoires communs : responsable de traitement exact, régime,
  base légale sourcée ou « à vérifier », renvois aux branches mobilisées,
  recommandation finale au responsable de traitement.

---

## 11. Double échelle [risque / confiance]

Repères par famille (cf. `SKILL.md` §5.1) :

- **Critique** : action sociale (données sensibles + personnes
  vulnérables), données de santé scolaires (PAI), régime mal qualifié.
- **Élevé** : scolaire et petite enfance (mineurs, grande échelle),
  vidéoprotection, publication non occultée, fichiers en période
  électorale, données syndicales, captation par un agent (collègues ou
  usagers enregistrés à leur insu).
- **Moyen** : GRU, urbanisme courant, téléservices standard, funéraire.
- **Faible** : traitements internes sans donnée sensible ni diffusion.
- **Confiance** : « stable » pour les principes ; « à vérifier » pour toute
  durée, publicité, répartition État/commune et doctrine non datée en
  session ; « jurisprudentiel » pour réseaux sociaux et open data fins.

---

## 12. Checklist de branche

1. Routeur passé : régime et **responsable de traitement** (commune, CCAS,
   État, EPCI) désignés ?
2. Texte sectoriel identifié — « à confirmer en version consolidée » si
   non vérifié en session ?
3. Base légale sans consentement par défaut (sauf facultatif réel) ?
4. Personnes vulnérables ou données sensibles → risque relevé, AIPD
   examinée ?
5. Publication ou transmission → occultation / anonymisation traitée ?
6. Frontière fichiers de service / usage politique vérifiée si élu en cause ?
7. Cumul droit à l'image + données personnelles traité si images ?
   Captation par un agent : responsable qualifié (agent, collectivité, hors
   champ) avant tout conseil (§5.7) ?
8. Croisement archives fait avant toute conclusion d'effacement ?
9. Doctrine CNIL / CADA citée **avec sa date** ?
10. Renvois `dpm-fpt` / `drh-fpt` et branches transverses sans duplication ?
11. Sortie = recommandation au responsable de traitement, pas décision
    (garde-fou §5.2.a) ?
