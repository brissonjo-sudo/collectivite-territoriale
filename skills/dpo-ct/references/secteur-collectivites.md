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
d'emploi de la vidéoprotection → **BASCULE vers `dpm-fpt`** ; le fond
statutaire RH → **BASCULE vers `drh-fpt`** ; le fond budgétaire et comptable
(régies, facturation, paiements, subventions, fiscalité locale, incidence
financière d'un traitement) → **BASCULE vers `dirfi-fpt`** ; la mise en œuvre
technique (outils, terminaux, paramétrage) → **BASCULE vers `dsi-fpt`**
(disponibilité à indiquer pour chacun ; si absent : limite signalée, fond non
traité) ; la qualification du régime → `analyse-situation.md`.

**Renvoi à un skill voisin** : annoncer la BASCULE avant la phrase qui
confie le volet ; si le skill n'est pas installé, le dire (« non installé —
limite signalée, fond non traité ») et ne pas traiter son fond.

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

- **Responsable de traitement réel** : statut du CCAS, responsabilité de traitement de la commune, du CCAS et de l'État — CASF ; RGPD, art. 4 point 7 et art. 26.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS,
  > responsabilité de traitement de la commune, du CCAS et de l'État — CASF ;
  > RGPD, art. 4 point 7 et art. 26 ».
  Formule de statut d'un établissement (CCAS, etc.) : écrite seulement si la
  demande nomme l'établissement ; aucune condition (« si », « s'il s'agit de »)
  dans l'objet, de fait ou de droit.
- **Régime** : RGPD ou Police-Justice → `analyse-situation.md` §2.
- **Texte sectoriel applicable** et ce qu'il fixe (durée, publicité,
  destinataires, caractère obligatoire).
- **Personnes concernées** : mineurs, bénéficiaires de l'action sociale,
  personnes âgées incidence sur le niveau de risque et l'AIPD — listes CNIL (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — incidence de la catégorie de personnes concernées sur l'AIPD — listes de l'autorité de contrôle (RGPD, art. 35.4) ».
- **Catégories de données** : sensibles, infractions, NIR.
- **Sous-traitants** : éditeur métier, portail familles, prestataire de
  paiement, hébergeur — et localisation.
- **Diffusion envisagée** : publication, transmission, open data →
  occultation ou anonymisation préalable ?

---

## 5. Règles métier — par famille de traitements

### 5.1 État civil et affaires générales

- **Rôle du maire en état civil et répartition des responsabilités État / commune** — code civil ; IGREC.
- **Textes propres aux registres d'état civil et articulation avec le RGPD** — code civil ; IGREC ; socle §1.
  > Sortie sans texte reçu : « Point à vérifier — rôle du maire (État ou
  > commune) en état civil et articulation des textes propres aux registres
  > avec le RGPD — code civil, IGREC ; socle §1 ».
- **COMEDEC et recensement citoyen** : convention et rôle de la commune ; base légale et transmission au ministère — textes à lire en session.
  > Sortie sans texte reçu : « Point à vérifier — convention et rôle de la
  > commune pour COMEDEC ; base légale et transmission au ministère pour le
  > recensement citoyen — textes à lire en session ».
- **Délais de communicabilité des registres d'état civil** — code du patrimoine, art. L. 213-2.
  > Sortie sans texte reçu : « Point à vérifier — délais de communicabilité
  > des registres d'état civil — code du patrimoine, art. L. 213-2 ».
- **Délivrance d'actes à des tiers, généalogistes (§5.8), sécurité des registres, accès aux actes et droit d'accès RGPD** (→ `droits-personnes.md`) — textes à lire en session.
  > Sortie sans texte reçu : « Point à vérifier — conditions de délivrance
  > d'actes à des tiers, sécurité des registres, articulation de l'accès aux
  > actes et du droit d'accès RGPD — textes à lire en session ».

### 5.2 Élections

- **Listes électorales** : rôles de l'INSEE et de la commune, délai de transmission des informations — code électoral, art. L. 16.
  Qualifier les rôles **INSEE / commune** traitement par traitement.
  > Sortie sans texte reçu : « Point à vérifier — rôles INSEE et commune dans
  > la tenue des listes électorales, délai de transmission des informations —
  > code électoral, art. L. 16 ».
- **Communication des listes électorales** — bénéficiaires, conditions et masquage — code électoral, art. L. 37 ; code civil, art. 515-11.
  > Sortie sans texte reçu : « Point à vérifier — bénéficiaires, conditions et
  > masquage de la communication des listes électorales — code électoral, art.
  > L. 37 ; code civil, art. 515-11 ».
- **Usage des fichiers de la collectivité à des fins de propagande électorale** — doctrine CNIL élections (version datée).
  > Sortie sans texte reçu : « Point à vérifier — usage de fichiers de la
  > collectivité à des fins de propagande électorale — doctrine CNIL élections
  > (version datée) ».
- **Période préélectorale, demandes de listes, prospection par les candidats** — doctrine CNIL élections (version datée).
  > Sortie sans texte reçu : « Point à vérifier — période préélectorale,
  > demandes de listes et prospection par les candidats — doctrine CNIL
  > élections (version datée) ».

### 5.3 Scolaire, périscolaire, petite enfance

- **Mineurs et personnes vulnérables : niveau de risque et AIPD** — listes CNIL en vigueur (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — caractère obligatoire
  > d'une AIPD pour un traitement concernant des mineurs — listes de
  > l'autorité de contrôle (RGPD, art. 35.4) ».
- **Inscriptions, transports, cantine, portails familles et paiement en ligne** (→ `sous-traitance-transferts.md`) — RGPD, art. 9.
  > Sortie sans texte reçu : « Point à vérifier — catégorie des données de
  > cantine, sous-traitance des portails familles et du paiement en ligne —
  > RGPD, art. 9 ».
- **PAI et données de santé** : catégorie de données et conditions de traitement — RGPD, art. 9.
  > Sortie sans texte reçu : « Point à vérifier — catégorie de données d'un
  > PAI et conditions de traitement — RGPD, art. 9 ».
- **Photos des enfants** : autorisation parentale et cumul avec la protection des données — droit à l'image ; RGPD (§5.9, piège §8).
  > Sortie sans texte reçu : « Point à vérifier — autorisation parentale pour
  > les photos d'enfants et cumul avec la protection des données — droit à
  > l'image ; RGPD (§5.9, piège §8) ».
- **Base élèves / ONDE** : répartition des responsabilités entre Éducation nationale et commune — code de l'éducation.
  > Sortie sans texte reçu : « Point à vérifier — répartition des
  > responsabilités entre Éducation nationale et commune pour ONDE et base
  > élèves — code de l'éducation ».
- Renvois : information des familles → `droits-personnes.md` ; durées →
  référentiels CNIL datés + archives §5.11.

### 5.4 Action sociale (CCAS / CIAS)

- **Statut du CCAS et responsabilité de traitement** — CASF.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et
  > responsabilité de traitement qui en découle — CASF ».
- **Catégorie des données d'action sociale et AIPD** — RGPD, art. 9 ; listes CNIL (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — catégorie des données
  > d'action sociale au regard de l'art. 9 et caractère obligatoire de
  > l'AIPD — RGPD, art. 9 ; listes de l'autorité de contrôle (RGPD,
  > art. 35.4) ».
- **Registre des personnes âgées et handicapées (« canicule »)** : base légale, finalités, destinataires, opposition et radiation — CASF, art. L. 121-6-1, R. 121-5 et R. 121-8.
  > Sortie sans texte reçu : « Point à vérifier — base légale, finalités,
  > destinataires, conditions d'opposition et radiation du registre des
  > personnes âgées et handicapées — CASF, art. L. 121-6-1, R. 121-5 et R.
  > 121-8 ».
- **Référentiel CNIL** : un référentiel relatif au suivi social et
  médico-social des personnes âgées, en situation de handicap ou en
  difficulté existe (titre seul vu, non lu, non daté) : à lire et dater.
- **Aides, paiements, régies** : le volet financier et comptable → **BASCULE
  vers `dirfi-fpt`** (disponibilité à indiquer ; si absent : limite signalée,
  fond non traité) ; ne traiter ici que la conformité des données.
- **Domiciliation** : procédure de domiciliation et régime de l'aide sociale légale ou facultative — CASF.
  > Sortie sans texte reçu : « Point à vérifier — procédure de domiciliation, textes, destinataires et durées de l'aide sociale légale ou facultative — CASF ».
- **Secret professionnel des travailleurs sociaux** : cumul avec le RGPD, règles de partage d'informations — CASF.
  > Sortie sans texte reçu : « Point à vérifier — cumul du secret
  > professionnel des travailleurs sociaux et du RGPD, règles de partage
  > d'informations — CASF ».
- Renvois : demandes de tiers → `droits-personnes.md` ; logiciels métier
  → `sous-traitance-transferts.md`.

### 5.5 Urbanisme, logement, GRU

- **Autorisations d'urbanisme** : obligations de dématérialisation (SVE, ADS) — CRPA ; textes de dématérialisation.
  Qualifier les rôles (commune, centre instructeur, plateformes).
  > Sortie sans texte reçu : « Point à vérifier — obligations de dématérialisation des autorisations d'urbanisme (SVE, ADS) — CRPA ; textes de dématérialisation ».
- **Publicité vs données des pétitionnaires** : publicité des dossiers d'urbanisme et occultation des données personnelles — CRPA ; doctrine CNIL/CADA (version datée).
  > Sortie sans texte reçu : « Point à vérifier — publicité des dossiers
  > d'urbanisme et occultation des données personnelles avant mise en ligne —
  > CRPA ; doctrine CNIL/CADA (version datée) ».
- **Signalements des administrés** : information de l'auteur et de la personne visée, durées, qualification du régime d'une finalité répressive — RGPD, art. 14 ; `analyse-situation.md` §2.
  > Sortie sans texte reçu : « Point à vérifier — information de l'auteur et
  > de la personne visée par un signalement ; qualification du régime d'une
  > finalité répressive — RGPD, art. 14 ; loi 78-17, art. 87 ».
- **GRU et courriers** : champs libres et commentaires ; **durées de conservation** — référentiels CNIL (version datée) ; formulaires et hébergement → §5.9.
  > Sortie sans texte reçu : « Point à vérifier — durées de conservation des demandes et courriers en GRU — référentiels CNIL (version datée) ».

### 5.6 Vidéoprotection et sécurité

- **Renvoi principal** : autorisation préfectorale (CSI), doctrine d'emploi,
  déport aux forces de l'État → **BASCULE vers `dpm-fpt`** (disponibilité à
  indiquer ; si absent : limite signalée, fond non traité). Ne pas dérouler ici.
  Un dossier d'autorisation absent ou cité comme pièce manquante porte cette
  BASCULE, avec la disponibilité, dès sa première mention : il ne s'écrit
  pas comme simple champ.
- Volet données traité ici : **registre** (→ `gouvernance-registre.md`) ;
  **information du public** — CSI, art. R. 253-6 ; doctrine CNIL (version datée) ;
  **durées de conservation** — CSI ;
  **droits des personnes filmées** — CSI, art. R. 253-6 (→ `droits-personnes.md` §5.10) ;
  **AIPD** — listes CNIL (→ `aipd.md`).
  > Sortie sans texte reçu : « Point à vérifier — information du public,
  > exercice des droits des personnes filmées et AIPD en vidéoprotection —
  > CSI, art. R. 253-6 ; doctrine CNIL (version datée) ; listes de
  > l'autorité de contrôle (RGPD, art. 35.4) ».
  > Sortie sans texte reçu : « Point à vérifier — autorité et acte qui fixent la durée de conservation en vidéoprotection — CSI ».
- **Caméras-piétons et vidéoverbalisation** : régime applicable — loi 78-17, art. 87 (→ `analyse-situation.md` §1, étape 3) ; opérationnel → **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — régime applicable aux
  > caméras-piétons et à la vidéoverbalisation — loi 78-17, art. 87 ».

### 5.7 Ressources humaines

- **Renvoi principal** : fond statutaire (carrière, paie, discipline) →
  **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite
  signalée, fond non traité). Ne pas dérouler ce fond ici.
- Conformité RH traitée ici : **SIRH et dossiers agents** (registre,
  durées — référentiels CNIL datés + archives §5.11, habilitations) ;
  **badgeage** — finalités admises et proportionnalité ; **géolocalisation des véhicules** — doctrine CNIL (version datée) ;
  **vidéosurveillance des locaux** — doctrine CNIL (version datée) ; **données syndicales** — catégorie de données, RGPD, art. 9.
  > Sortie sans texte reçu : « Point à vérifier — finalités admises pour
  > badgeage, géolocalisation et surveillance des locaux ; catégorie des
  > données syndicales — doctrine CNIL (version datée) ; RGPD, art. 9 ».
- **Surveillance d'agents (mesures conservatoires)** — suspendre seulement les
  opérations nouvelles sur les données : collecte, consultation, extraction,
  communication. La liste de ce qu'il faut arrêter ne vise que ces opérations :
  ni décision, ni façon dont la surveillance pourrait être conduite. Aucune
  phrase n'annonce ni ne résume les renvois hors de la ligne de BASCULE
  (`SKILL.md` §5.4). Éléments déjà recueillis : champ « Collecte déjà
  commencée : `[À ÉTABLIR]` (qui, quoi, quand) » ; leur sort ne s'écrit que
  par la formule ci-dessous, sans autre consigne.
  > Sortie sans texte reçu : « Point à vérifier — sort des données déjà
  > recueillies — RGPD, art. 5.1 e et 17 ».
- **Information des agents pour un dispositif de contrôle mis en place par l'employeur** — RGPD, art. 13.1, 13.4, 14.1 et 14.5.
  > Sortie sans texte reçu : « Point à vérifier — information des agents pour
  > un dispositif de contrôle — RGPD, art. 13.1, 13.4, 14.1 et 14.5 ».
- **Consultation de l'instance** (saisine, compétences du CST) : hors du
  volet données ; ni point à vérifier ni article dans la réponse du DPO,
  seulement dans la BASCULE : **BASCULE vers `drh-fpt`** — consultation de
  l'instance (disponibilité à indiquer ; si absent : limite signalée, fond
  non traité). Accès de l'agent à son dossier → `droits-personnes.md`.
- **Captation par un agent** (enregistrement audio ou vidéo, objet connecté
  porté en service : lunettes, montre, dictaphone) — distinguer le champ du
  RGPD de la responsabilité. **Détermination du responsable de traitement pour une captation, opération par opération** — RGPD, art. 4 point 7 et art. 26.1.
  > Sortie sans texte reçu : « Point à vérifier — détermination du responsable
  > de traitement pour une captation par un agent, opération par opération
  > (captation, conservation, diffusion, réutilisation) — RGPD, art. 4 point 7
  > et art. 26.1 ».

  Dans la réponse, le responsable de traitement est « à désigner », sans le
  situer (ni « à la direction », ni « l'exécutif »).
  - **l'agent, à ses propres fins** : exception d'activité personnelle ou domestique pour un agent en service — RGPD, art. 2.2.c ; CJUE, C-212/13 ; déclaration CEPD 1/2026, points 13 et 14.
    > Sortie sans texte reçu : « Point à vérifier — exception d'activité
    > personnelle ou domestique pour un agent en service — RGPD, art. 2.2.c ;
    > CJUE, C-212/13 (⚠️ non vérifié) ; déclaration CEPD 1/2026, points 13 et
    > 14 (⚠️ non vérifié) ».
    Formule reprise mot pour mot, identifiants et mentions « ⚠️ non vérifié »
    compris ; jamais réduite à une mention générique.
  - **la collectivité** : responsabilité de la collectivité pour une captation initiée par un agent, base légale et utilisation ultérieure — RGPD, art. 4 point 7, art. 5.1.c et art. 6.
    > Sortie sans texte reçu : « Point à vérifier — responsabilité de la
    > collectivité pour une captation initiée par un agent, base légale et
    > utilisation ultérieure — RGPD, art. 4 point 7, art. 5.1.c et art. 6 ».
- **Règle interne** (note de service sur les appareils et les enregistrements) — formule seule, sans phrase sur ce que la note organise, interdit ou produit : effet d'une note de service sur l'existence d'un traitement ; base légale, minimisation et intérêt légitime des autorités publiques ; règles nationales sur les relations de travail — RGPD, art. 4 point 2, art. 5.1.c, 6.1, 6.3 et 88.
  **Aucun conseil de rédaction de la note hors volet données.**
  **BASCULE vers `drh-fpt`** (disponibilité à indiquer) : motivation,
  portée et opposabilité d'une interdiction ou d'une note de service ; si
  absent : limite signalée, fond non traité. Auteur, consultation de
  l'instance, obligations de l'agent, discipline et preuve → **BASCULE vers
  `drh-fpt`** ; outils
  d'enregistrement approuvés et terminaux → **BASCULE vers `dsi-fpt`** ;
  qualification pénale → **BASCULE vers `recherche-juridique`** (disponibilité
  à indiquer pour chacun ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — effet d'une note de service
  > sur l'existence d'un traitement — RGPD, art. 4 point 2 ».
  > Sortie sans texte reçu : « Point à vérifier — base légale, minimisation et
  > intérêt légitime des autorités publiques pour une note de service sur
  > les enregistrements, règles nationales sur les relations de travail — RGPD,
  > art. 5.1.c, 6.1, 6.3 et 88 ».
- **Doctrine datée** : contenu et date de la doctrine CNIL sur les lunettes connectées, statut de la fiche CNIL de 2009 sur l'écoute des appels au travail — cnil.fr.
  > Sortie sans texte reçu : « Point à vérifier — contenu et date de la
  > doctrine CNIL sur les lunettes connectées, statut de la fiche CNIL de 2009
  > sur l'écoute des appels au travail — cnil.fr ».
- **Listes nominatives d'agents (affichage, diffusion, organigramme) et candidatures au CST** — R. 211-58 et R. 211-88 ; RGPD, art. 5.1.c.
  Fond électoral → **BASCULE vers `drh-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — mentions et affichage des
  > listes de candidatures au CST, minimisation des listes nominatives
  > d'agents — R. 211-58 et R. 211-88 ; RGPD, art. 5.1.c ».

### 5.8 Cimetières et funéraire

- **Concessions et registres** : texte applicable et durées de conservation — CGCT ; archives (§5.11).
  > Sortie sans texte reçu : « Point à vérifier — texte applicable et durées de conservation des concessions et registres funéraires — CGCT ; archives (§5.11) ».
- **Régime applicable aux données des personnes décédées** — loi 78-17 (directives post-mortem).
  > Sortie sans texte reçu : « Point à vérifier — régime applicable aux
  > données des personnes décédées — loi 78-17 (directives post-mortem) ».
- **Généalogistes** : archives publiques communicables et fichiers de gestion ; délai de communicabilité des registres de naissance et de mariage — code du patrimoine, art. L. 213-2.
  > Sortie sans texte reçu : « Point à vérifier — délai de communicabilité des
  > registres de naissance et de mariage — code du patrimoine, art. L. 213-2
  > ».

### 5.9 Téléservices, site web, communication

- **Cookies et traceurs** : conditions du consentement et exemptions — doctrine CNIL (version datée).
  auditer le site réel, pas la promesse de l'éditeur.
  > Sortie sans texte reçu : « Point à vérifier — conditions du consentement
  > et exemptions pour cookies et traceurs — doctrine CNIL (version datée) ».
- **Formulaires en ligne** : minimisation et mention d'information — RGPD, art. 13.
  Relire une mention : l'obligation d'informer et l'exception de l'art. 13.4
  tiennent dans une seule phrase (`droits-personnes.md` §5.1).
  > Sortie sans texte reçu : « Point à vérifier — minimisation et mention d'information d'un formulaire en ligne — RGPD, art. 13 ».
- **Newsletters** : base légale d'un traitement facultatif de type newsletter — RGPD, art. 6 ; socle §4.
  > Sortie sans texte reçu : « Point à vérifier — base légale d'un traitement
  > facultatif de type newsletter — RGPD, art. 6 ; socle §4 ».
- **Photos et vidéos d'événements** : cumul du droit à l'image et de la protection des données, autorisation — droit à l'image ; RGPD (piège §8).
  mineurs → §5.3.
  > Sortie sans texte reçu : « Point à vérifier — cumul du droit à l'image et
  > de la protection des données pour les photos et vidéos d'événements —
  > droit à l'image ; RGPD (piège §8) ».
- **Réseaux sociaux de la commune** : responsabilité de la commune pour ses pages — jurisprudence CJUE → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — responsabilité de la commune
  > pour ses pages de réseaux sociaux — jurisprudence CJUE, à rechercher en
  > session ».
- **Bulletin municipal** : conditions de publication nominative — doctrine à dater.
  > Sortie sans texte reçu : « Point à vérifier — conditions de publication
  > nominative dans le bulletin municipal — doctrine à dater ».
- Renvois : hébergeur, éditeur, emailing → `sous-traitance-transferts.md` ;
  sécurité du site → `securite-traitements.md`.

### 5.10 Open data et réutilisation

- **Champ de l'obligation d'ouverture des données** — CRPA, art. L. 312-1-1.
  > Sortie sans texte reçu : « Point à vérifier — champ de l'obligation
  > d'ouverture des données (seuils de population et d'agents) et articulation
  > avec la protection des données — CRPA, art. L. 312-1-1 ».
- **Publication en ligne d'un document comportant des données personnelles** — CRPA, art. L. 312-1-2 ; doctrine CNIL/CEPD (version datée).
  > Sortie sans texte reçu : « Point à vérifier — condition de publication en
  > ligne d'un document comportant des données personnelles — CRPA, art. L.
  > 312-1-2 ; doctrine CNIL/CEPD (version datée) ».
- **Délibérations et actes en ligne** : occultation des données personnelles avant mise en ligne — doctrine CNIL/CADA (version datée).
  > Sortie sans texte reçu : « Point à vérifier — occultation des données
  > personnelles des actes mis en ligne — doctrine CNIL/CADA (version datée)
  > ».
- **Subventions** : publication des données essentielles — textes propres.
  > Sortie sans texte reçu : « Point à vérifier — régime de publication des données essentielles des subventions, personnes morales et physiques — textes propres applicables ».
- Vigilance : qualification d'un jeu de données pseudonymisé et risque de réidentification — doctrine CNIL/CEPD (version datée).
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un jeu de données pseudonymisé et risque de réidentification — doctrine CNIL/CEPD (version datée) ».

### 5.11 Archives

- **Renvoi sans duplication** : appliquer le réflexe « archives publiques »
  du socle (`socle-sources-verification.md` §4) — visa préalable à l'élimination des documents des collectivités et sélection des documents — code du patrimoine, art. R. 212-51 et L. 212-2.
  > Sortie sans texte reçu : « Point à vérifier — visa préalable à
  > l'élimination des documents des collectivités et sélection des documents —
  > code du patrimoine, art. R. 212-51 et L. 212-2 ».
- **Sort final des documents au terme de la durée d'utilité courante et croisement archives** — code du patrimoine (§5.11).
  > Sortie sans texte reçu : « Point à vérifier — sort final des documents au terme de la durée d'utilité courante — code du patrimoine ».

---

## 6. Procédures et délais

- **Délais applicables à un traitement sectoriel** — branches transverses (`violations.md`, `droits-personnes.md`).
  > Sortie sans texte reçu : « Point à vérifier — délais applicables à un traitement sectoriel — texte propre à chaque obligation, à lire en session ».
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

- **Partage des obligations entre commune et État pour un traitement imposé par l'État** — RGPD ; `gouvernance-registre.md`.
  > Sortie sans texte reçu : « Point à vérifier — partage des obligations
  > entre commune et État pour un traitement imposé par l'État — RGPD,
  > art. 4 point 7 et art. 26 ».
- **Publication de délibérations ou d'arrêtés nominatifs** (§5.10) : articulation de la publicité des actes et de la protection des personnes — doctrine CNIL/CADA (version datée), §5.10.
  > Sortie sans texte reçu : « Point à vérifier — articulation de la publicité des actes et de la protection des personnes — doctrine CNIL/CADA (version datée) ».
- **Fichier de service et communication ou vœux du maire** : usage d'un fichier de service pour la communication, en période électorale — doctrine CNIL élections (version datée), §5.2.
  > Sortie sans texte reçu : « Point à vérifier — usage d'un fichier de service pour la communication, en période électorale — doctrine CNIL élections (version datée) ».
- **Droit à l'image et protection des données** : articulation du droit à l'image et du RGPD — droit à l'image ; RGPD.
  > Sortie sans texte reçu : « Point à vérifier — articulation du droit à l'image et du RGPD — droit à l'image ; RGPD ».
- **Statut du CCAS et commune** (§5.4) : statut du CCAS — CASF (§5.4).
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et
  > conséquences sur registre, mentions et réponses aux personnes — CASF ».
- **Base légale d'un service public obligatoire** : base légale d'un service public obligatoire — RGPD, art. 6 ; socle §4.
  > Sortie sans texte reçu : « Point à vérifier — base légale d'un traitement
  > relevant d'un service public obligatoire — RGPD, art. 6 ; socle §4 ».
- **Conclusion d'effacement et croisement archives** (§5.11) — code du patrimoine (§5.11).
  > Sortie sans texte reçu : « Point à vérifier — conclusion d'effacement et
  > croisement avec les archives — code du patrimoine (§5.11) ».
- **Régime de la vidéoverbalisation** : régime de la vidéoverbalisation — loi 78-17, art. 87 (→ `analyse-situation.md` §2).
  > Sortie sans texte reçu : « Point à vérifier — régime de la vidéoverbalisation — loi 78-17, art. 87 ».
- **Responsable d'un enregistrement fait par un agent et qualification d'un enregistrement de réunion** (§5.7) : qualification pénale → **BASCULE vers `recherche-juridique`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — responsable de traitement
  > d'un enregistrement fait par un agent, qualification d'un enregistrement
  > de réunion — RGPD, art. 4 point 7 et art. 26.1 (§5.7) ».

---

## 9. Données / références à vérifier

Ne jamais citer de mémoire ; vérifier en version consolidée ou dater :

- Code civil et IGREC (état civil : tenue, publicité, délivrance).
- Code électoral (REU, communication des listes, conditions) : art. L. 16
  et L. 37 relevés le 2026-12-10 (§5.2), à relire en session.
- Code de l'éducation (transmissions scolaires, ONDE).
- CGCT (cimetières, publicité des actes).
- CASF (registre canicule : art. L. 121-6-1, R. 121-5 et R. 121-8 relevés le
  2026-12-10, §5.4 ; domiciliation, aide sociale, partage d'informations).
- Volet budgétaire ou comptable rencontré → **BASCULE vers `dirfi-fpt`**
  (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- Code de l'urbanisme + CRPA (SVE, ADS, publicité, open data) ; loi pour
  une République numérique (seuils).
- CSI (vidéoprotection, caméras-piétons) → **BASCULE vers `dpm-fpt`**
  (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
- Code du patrimoine (communicabilité : art. L. 213-2 ; élimination :
  art. R. 212-51 et L. 212-2) : relevés le 2026-12-10, à relire en session.
- Référentiels et durées CNIL sectoriels (collectivités, GRU, RH, vidéo) ;
  doctrine élections, cookies et traceurs, publication des documents
  administratifs (CNIL/CADA) ; listes AIPD — **toujours dater la version**.
- [RGPD consolidé](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504),
  art. 2.2.c, 4.7, 5.1.c, 6, 13, 14, 26 et 88 : lus par l'auteur du skill le
  07/12/2026 (provenance, non vérification en session). Lecture de la
  review sur cnil.fr le 2026-12-10, à relire en session avant usage, pour
  les art. 2.2, 4 point 7, 5.1, 6.1, 6.3, 13.1, 14.1 et 26.1 ; art. 88
  non lu (⚠️ non vérifié). CJUE C-212/13 ; CNIL 11/05/2026 ; déclaration
  CEPD 1/2026 du 13 octobre 2026, points 13–14 : consultées par l'auteur
  le 07/12/2026 — ⚠️ non vérifiées en session, à reconfirmer par outil
  avant toute citation — captation par un agent (§5.7).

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

- **Niveau de risque et confiance par famille de traitements** — échelle de `SKILL.md` §5.1.
  > Sortie sans texte reçu : « Point à vérifier — niveau de risque et de
  > confiance du traitement concerné — méthode d'évaluation du DPO, non
  > normative ».

---

## 12. Checklist de branche

1. Routeur passé : régime et **responsable de traitement** (commune, CCAS,
   État, EPCI) désignés ?
2. Texte sectoriel identifié — « à confirmer en version consolidée » si
   non vérifié en session ?
3. Base légale : source lue en session (RGPD, art. 6 ; socle §4) ?
4. Personnes concernées et catégories de données : niveau de risque et AIPD
   examinés sur les listes CNIL lues en session (→ `aipd.md`) ?
5. Publication ou transmission : texte et doctrine lus en session (§5.10) ?
6. Fichiers de service et élu en cause : doctrine CNIL élections lue en
   session (§5.2) ?
7. Cumul droit à l'image + données personnelles traité si images ?
   Captation par un agent : responsable qualifié (agent, collectivité, hors
   champ) avant tout conseil (§5.7) ?
8. Archives : texte lu en session avant toute conclusion d'effacement
   (§5.11) ?
9. Doctrine CNIL / CADA citée **avec sa date** ?
10. Renvois `dpm-fpt` / `drh-fpt` / `dsi-fpt` / `dirfi-fpt` (BASCULE annoncée,
    disponibilité indiquée, absence signalée) et branches transverses sans
    duplication ?
11. Sortie = recommandation au responsable de traitement, pas décision
    (garde-fou §5.2.a) ?

