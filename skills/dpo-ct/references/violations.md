# Branche — Violations de données

> **Branche d'URGENCE.** Le délai de notification prime tout le reste, mais
> son point de départ (T0, §5.2) est un point à établir et à vérifier à la
> source. Commencer par l'arbre de traitement (§3), qualifier
> ensuite. Dater chaque étape. Incident cyber en cours : **BASCULE vers
> `dsi-fpt`** avant tout volet technique (disponibilité à indiquer ; si
> absent : limite signalée, fond non traité) (§3).

---

## 1. Périmètre / Exclusions

**Couvre** : la qualification d'une violation de données, la
documentation des violations (art. 33.5 RGPD), la notification à l'autorité de contrôle (art. 33
RGPD), la communication aux personnes concernées (art. 34 RGPD) et la
coordination de la remédiation. Les art. 33 et 34 sont cités d'après le
texte lu sur cnil.fr le 2026-12-10 (§9) : à relire en session avant usage.
> Sortie sans texte reçu : « Point à vérifier — délai de notification d'une violation et son point de départ — RGPD, art. 33.1 ; art. 34 pour la communication aux personnes ».

**Exclut** :
- le confinement, la remédiation et l'investigation techniques d'un incident
  cyber → **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent :
  limite signalée, fond non traité, §3) ;
- les mesures techniques et organisationnelles de fond (art. 32) →
  `references/securite-traitements.md` ;
- les suites données par la CNIL (contrôle, mise en demeure, sanction) →
  `references/relations-cnil.md`.

---

## 2. Questions couvertes

- « Est-ce une violation de données ? Faut-il notifier ? »
- « Un agent a envoyé un mail collectif en CC : que faire ? »
- « Ransomware sur le SI : quelles obligations, dans quel ordre ? »
- « Le prestataire nous signale un incident : qui notifie ? »
- « Faut-il prévenir les personnes concernées ? »
- « Comment tenir le registre des violations ? »

---

## 3. Arbre de traitement (urgence — dérouler dans cet ordre)

**Méthode** — Avant toute réponse sur une violation, si un outil de lecture
est disponible, récupérer les art. 33 et 34 du RGPD et lister en fin de
réponse les dispositions récupérées et non récupérées. Si la restitution de
l'art. 33.1 ne contient pas le délai et son point de départ, relancer une
lecture ciblée par une demande neutre (« Restitue mot à mot l'art. 33,
paragraphe 1 »), sans écrire dans la demande les mots attendus ; si la
relance n'est pas faite, le signaler dans la ligne « Dispositions » ; à
défaut, dates en champs (« date de l'incident », « date de connaissance »)
sans phrase qui les relie au délai. Ne jamais compléter la restitution par
la carte. Tant que la qualification reste ouverte, restituer les
dispositions reçues sans les appliquer à l'indice ni dire ce qu'elles ne
prévoient pas, puis : « Je n'applique pas ces textes à votre cas : la
qualification reste ouverte. »

```
0. INCIDENT CYBER EN COURS (ransomware, intrusion, exfiltration) ?
   Alerte conservatoire immédiate, écrite comme action (« Alerter :
   responsable de traitement, direction du service — date et heure :
   [À ÉTABLIR] »), puis BASCULE vers `dsi-fpt` (disponibilité dans la même
   phrase) pour le confinement, la remédiation, l'investigation technique,
   le gel, la collecte et l'analyse des traces et tout rappel ou blocage d'un
   message envoyé par erreur — annoncée avant toute phrase qui traite ce
   volet. Ce volet n'apparaît qu'**une seule fois** dans la réponse, dans
   cette BASCULE : aucune phrase n'y revient ensuite, plan d'action compris
   (ni « indiquée plus haut », ni « cette même BASCULE »).
   Le DPO ne remédie pas : il qualifie la violation, conseille le
   responsable de traitement. Si `dsi-fpt` n'est pas
   disponible : le dire et s'arrêter sur ce fond technique. La conservation
   des traces jusqu'à la qualification est une recommandation du DPO (volet
   données) : elle se dit hors de la BASCULE, sans reparler de leur gel, de
   leur collecte ni de leur analyse.
1. FIGER LES FAITS — que s'est-il passé, quand, sur quelles données,
   qui sait quoi ? Point de départ du délai de notification (T0) : RGPD,
   art. 33.1.
2. QUALIFIER — qualification de l'événement (incident de sécurité,
   violation de données) : RGPD, définition de la violation.
3. ÉVALUER LE RISQUE — grille §5.4.
4. FICHE — proposée en une phrase (« je peux préparer la fiche de
   documentation »), produite seulement si l'utilisateur la demande ; jamais
   « je prépare » sans la produire. La formule « Point à vérifier —
   documentation des violations — RGPD, art. 33.5 » se place seule, hors de
   la liste des actions.
5. NOTIFICATION À L'AUTORITÉ DE CONTRÔLE — conditions, délai et informations transmises après
   la notification initiale : RGPD, art. 33.1 et 33.4.
6. COMMUNICATION AUX PERSONNES — conditions et délai : RGPD, art. 34.1.
7. FAIRE REMÉDIER — la remédiation technique est déjà confiée à l'étape 0 :
   ne pas y revenir. Si elle ne l'est pas : BASCULE vers `dsi-fpt`
   (disponibilité à indiquer ; si absent : limite signalée, fond non traité),
   une seule fois. Dépôt de plainte et déclaration
   à l'assureur : décisions du responsable de traitement (§5.6).
8. RETEX — volet organisationnel seul (carte securite-traitements.md) ; la
   mise en œuvre technique suit la règle de l'étape 7.
```
> Sortie sans texte reçu : « Point à vérifier — point de départ du délai de notification (T0) — RGPD, art. 33.1 ; lignes directrices du CEPD sur la notification des violations (version à dater, non relues) ».

> Sortie sans texte reçu : « Point à vérifier — seuils de notification à l'autorité de contrôle et de communication aux personnes, et leur indépendance — RGPD, art. 33.1 et art. 34.1 ».

> Sortie sans texte reçu : « Point à vérifier — qualification d'une violation et distinction avec un incident de sécurité — RGPD, définition de la violation de données (article des définitions, à identifier en session) ».

À chaque étape : rappeler que la **décision** de notifier ou de communiquer
appartient au **responsable de traitement** ; le DPO instruit, évalue et
recommande (garde-fou §5.2.a du `SKILL.md`).

---

## 4. Variables à lever

- **Date et heure de l'incident** (faits) et, **séparément**, **date et
  heure de connaissance (T0)**, avec la personne qui en a eu connaissance
  (responsable de traitement, DPO, DSI, prestataire). Deux variables
  distinctes ; le point de départ du délai de notification se fixe d'après
  la source (§5.2, point ouvert).
- **Connaissance des faits** : « Quand et comment le responsable de
  traitement a-t-il eu connaissance des faits ? (date, heure, personne) »,
  sans substitut. La notion de connaissance reste le point à vérifier
  « point de départ du délai de notification et notion de connaissance —
  RGPD, art. 33.1 ». Quand l'art. 33.1 est restitué avec son point de
  départ, le point à vérifier ne porte plus que sur la notion de
  connaissance ; l'heure de connaissance reste un fait `[T0 À ÉTABLIR]` ;
  le point de départ restitué n'est pas remis en doute.
- **Destinataire erroné** (identité, interne ou externe) : `[À ÉTABLIR]` ;
  aucun qualificatif de son identité ou de son habilitation dans les faits
  établis.
- **Responsable de traitement** concerné : commune, CCAS, EPCI, État (état
  civil, élections) ? Entité qui a décidé du fichier rapportée par la demande :
  la nommer d'après ce fait (`SKILL.md` §5.3, contre-exemples).
  > Sortie sans texte reçu : « Point à vérifier — responsable de traitement concerné — RGPD, art. 4 point 7 et art. 26. » Formule de statut d'un établissement (CCAS, etc.) : seulement si la demande nomme l'établissement.
- **Régime** : la finalité du traitement est-elle pénale ? Question de fait
  seule ; ce qui rattache à un régime reste un point à vérifier. Régime de notification en titre III : loi 78-17, art. 102 (§5.8) (STOP
  RÉGIME, `SKILL.md` §5.2.b).
  > Sortie sans texte reçu : « Point à vérifier — régime de notification des violations en titre III — loi 78-17, art. 102 (LEGIARTI000037817673) (⚠️ non vérifié) ; art. 31, 33 et 34 RGPD ».
- **Nature de l'atteinte** : confidentialité / intégrité / disponibilité.
- **Catégories de données** : sensibles (art. 9 — à confirmer), sociales,
  NIR, données de mineurs ?
- **Personnes concernées** : nombre, vulnérabilité (mineurs, bénéficiaires
  CCAS, personnes âgées).
- **Sous-traitant impliqué** ? A-t-il notifié la collectivité ? Quand ?
- **Données chiffrées ou pseudonymisées** ? Sauvegardes intactes ?
- **Faits continus** (exfiltration en cours) ou clos ?

Donnée manquante = la demander. Ne jamais présumer T0. Point de départ du
délai de notification (T0) : RGPD, art. 33.1 (§5.2, point ouvert).
> Sortie sans texte reçu : « Point à vérifier — point de départ du délai de notification (T0) — RGPD, art. 33.1 ; lignes directrices du CEPD sur la notification des violations (version à dater, non relues) ».

---

## 5. Règles métier

### 5.1 Définition large de la violation
- **Faits établis** : destinataire erroné en champ (« Destinataire erroné
  (identité, interne ou externe) : `[À ÉTABLIR]` ») ; aucun qualificatif de
  son identité ou de son habilitation.
- **Rattachement d'un indice nouveau à un incident antérieur** — RGPD,
  art. 4 (définition de la violation de données) ; art. 33.
  > Sortie sans texte reçu : « Point à vérifier — rattachement d'un indice nouveau à un incident antérieur — RGPD, art. 4 (définition de la violation de données) ; art. 33 ».
- **Définition de la violation de données** — RGPD, définition de la
  violation de données (article des définitions, à identifier en session).
  > Sortie sans texte reçu : « Point à vérifier — définition de la violation de données (nature accidentelle ou illicite, rôle de la malveillance) — RGPD, définition de la violation de données (article des définitions, à identifier en session) ».

### 5.2 Le délai de notification et T0
- **Délai de notification à l'autorité de contrôle, exception à l'obligation de
  notifier et motifs du retard** — RGPD, art. 33.1.
  > Sortie sans texte reçu : « Point à vérifier — délai de notification, exception à l'obligation de notifier, plafond et motifs du retard — RGPD, art. 33.1 ».

  **Texte reçu** : obligation, délai, point de départ et exception vont dans
  **une seule phrase**, l'exception juste après le délai ; quand la
  restitution les donne dans des passages séparés, les réunir. Les motifs du
  retard viennent après, dans une autre phrase.

T0 :
- **Point de départ du délai de notification et notion de connaissance** —
  RGPD, art. 33.1 ; point ouvert (lignes directrices du CEPD).
  > Sortie sans texte reçu : « Point à vérifier — point de départ du délai de notification et notion de connaissance — RGPD, art. 33.1 ; lignes directrices du CEPD sur la notification des violations (version à dater, non relues) ».
- **Ne jamais présumer T0.** T0 inconnu ou non établi : écrire
  `[T0 À ÉTABLIR]` ; **aucune échéance calendaire n'est calculée** ;
  poursuivre la qualification. La date de prise de connaissance reste un
  champ distinct.

- **Informations transmises après la notification initiale, condition et
  limite** — RGPD, art. 33.4.
  > Sortie sans texte reçu : « Point à vérifier — transmission d'informations après la notification initiale, sa condition et sa limite — RGPD, art. 33.4 ».

- **Week-ends et jours fériés dans le décompte du délai** — RGPD, art. 33 ;
  règlement (CEE, Euratom) n° 1182/71 ; lignes directrices du CEPD (non lus).
  > Sortie sans texte reçu : « Point à vérifier — week-ends et jours fériés dans le décompte du délai — RGPD, art. 33 ; règlement (CEE, Euratom) n° 1182/71 (non lu) ; lignes directrices du CEPD (non lues) ».

### 5.3 Seuils de notification et de communication
- **Seuil de notification à l'autorité de contrôle et documentation des violations** —
  RGPD, art. 33.1 et art. 33.5.
  > Sortie sans texte reçu : « Point à vérifier — seuil de notification à l'autorité de contrôle et documentation des violations — RGPD, art. 33.1 et art. 33.5 ».
- **Seuil et exceptions de la communication aux personnes** — RGPD,
  art. 34.1, 34.3 et 34.4.
  > Sortie sans texte reçu : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4 ».

  **Texte reçu** : l'art. 34.1 ne se restitue **jamais seul**. La phrase qui le
  donne renvoie aux cas de l'art. 34.3, restitués juste après, chacun avec sa
  condition entière **dans une seule phrase**, même si la restitution la donne
  en deux (la mesure, puis son objet ou son effet). Si l'art. 34.3 n'est pas
  reçu, l'art. 34.1 reste un point à vérifier.
- **Étapes de décision** : **deux étapes séparées**, « Notifier ou non
  l'autorité de contrôle », puis « Communiquer ou non aux personnes ». Dans
  chacune, l'alternative est entre faire et ne pas faire, jamais entre
  notifier et communiquer. La condition de fond **renvoie** aux paragraphes
  restitués, exceptions comprises, sans les redire en raccourci
  (« il faut … ») ; sans texte reçu, elle renvoie au point à vérifier.
  Chaque étape nomme ses textes à relire en version officielle avant de
  décider : RGPD, art. 33 pour la première ; RGPD, art. 34 pour la seconde.
  Une réponse qui nomme la communication aux personnes, même en une phrase,
  garde l'art. 34 parmi les textes à lire.
- **Articulation entre notification à la CNIL et communication aux
  personnes** — RGPD, art. 33 et art. 34.
  > Sortie sans texte reçu : « Point à vérifier — articulation entre notification à l'autorité de contrôle et communication aux personnes — RGPD, art. 33 et art. 34 ».
- **Notification d'une violation signalée par la CNIL** — CE,
  22/07/2022, n° 449694 ; art. 32 et 33 RGPD.
  > Sortie sans texte reçu : « Point à vérifier — notification d'une violation signalée par la CNIL — CE, 22/07/2022, n° 449694 (⚠️ non vérifié) ; art. 32 et 33 RGPD ».

### 5.4 Grille d'évaluation du risque
- **Grille d'évaluation du risque et de la gravité** — méthodologie ENISA et
  doctrine CNIL de gravité (version à dater).
  Qualifier le risque sur les **données effectivement connues** : distinguer
  faits connus, facteurs aggravants possibles et informations à obtenir. Ne
  pas conclure à un risque élevé sur des catégories supposées : « données
  sociales » ne prouve ni des données de santé, ni une vulnérabilité des
  personnes.
  > Sortie sans texte reçu : « Point à vérifier — méthode d'évaluation du risque et de la gravité d'une violation — méthodologie ENISA et doctrine CNIL de gravité (version à dater) ».

### 5.5 Rôle du sous-traitant
- **Rôle du sous-traitant dans la notification d'une violation** — RGPD,
  art. 33.1, art. 33.2 et art. 28 ; renvoi
  `references/sous-traitance-transferts.md`.
  Exiger du sous-traitant les éléments factuels (périmètre, données,
  chronologie, mesures).
  > Sortie sans texte reçu : « Point à vérifier — rôle du sous-traitant dans la notification d'une violation, destinataire et délai de son information — RGPD, art. 33.1, art. 33.2 et art. 28 ; lignes directrices du CEPD sur la notification des violations (version à dater, non relues) ».

### 5.6 Canal et articulations
- **Canal et formulaire** : seulement après la décision du responsable de
  traitement de notifier ; aucune autre formule tant que l'art. 33 n'est pas
  reçu.
  > Sortie sans texte reçu : « Point à vérifier — autorité compétente et canal — RGPD, art. 55 ».
- **ANSSI / dispositifs cyber** : articulation entre déclaration d'incident
  cyber et notification à la CNIL (appui technique : CSIRT régional,
  cybermalveillance.gouv.fr).
  > Sortie sans texte reçu : « Point à vérifier — articulation entre déclaration d'incident cyber et notification à l'autorité de contrôle — régimes de déclaration d'incident applicables à la collectivité (ANSSI), à identifier en session ».
- **Dépôt de plainte et déclaration à l'assureur** : décisions du
  responsable de traitement ; aucun titulaire ni coordinateur désigné.
  > Sortie sans texte reçu : « Point à vérifier — dépôt de plainte et déclaration à l'assureur — décision du responsable de traitement ; contrat d'assurance, à lire ».
- **Paiement d'une rançon** : position publique : références ANSSI et CNIL,
  à dater.
  > Sortie sans texte reçu : « Point à vérifier — position publique sur le paiement d'une rançon — références ANSSI et CNIL, à dater ».

### 5.7 Cas fréquents en collectivité
- **Ransomware sur le SI mairie** : qualification de l'atteinte (RGPD,
  définition de la violation) ; **BASCULE vers `dsi-fpt`** pour le volet
  technique (disponibilité à indiquer ; si absent : limite signalée, fond
  non traité, §3) ; risque à qualifier sur les données réellement affectées
  (§5.4) ; dérouler §5.6 en parallèle du délai de notification.
  > Sortie sans texte reçu : « Point à vérifier — qualification d'une atteinte par ransomware — RGPD, définition de la violation de données (article des définitions, à identifier en session) ».
- **Mail collectif en CC au lieu de CCI** : qualification et risque à
  évaluer selon la liste réelle des destinataires (§5.4).
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un mail collectif en CC — RGPD, définition de la violation de données (article des définitions, à identifier en session) ».
- **Perte de dossiers CCAS** : risque à confirmer selon les données réelles,
  le nombre de personnes et les mesures d'atténuation (§5.4) ; statut du
  CCAS et responsable de traitement concerné.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles ».

### 5.8 Régime Police-Justice (titre III)
- **Régime de notification des violations en titre III** — loi 78-17,
  art. 102 (LEGIARTI000037817673) ; art. 31, 33 et 34 RGPD.
  > Sortie sans texte reçu : « Point à vérifier — régime de notification des violations en titre III — loi 78-17, art. 102 (LEGIARTI000037817673) (⚠️ non vérifié) ; art. 31, 33 et 34 RGPD ».

Afficher le STOP RÉGIME (`SKILL.md` §5.2.b) ; la ligne de régime pose la seule
question de fait de la finalité, sans dire ce qui détermine le régime.

---

## 6. Procédures et délais

| Étape | Acteur | Échéance | Point de contrôle |
|---|---|---|---|
| Connaissance datée | Acteur : art. 33.1 | Point de départ du délai (art. 33.1) | Trace de la connaissance (§5.2) |
| Incident cyber : confinement, remédiation | **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée) | Immédiat | Le DPO ne remédie pas |
| Qualification + évaluation | DPO ; volet technique : **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée) | Immédiat | Grille §5.4 appliquée aux données connues ; documentation : point à vérifier (RGPD, art. 33.5) |
| Documentation | Acteur : art. 33.5 ; le DPO prépare et conseille | Point à vérifier (art. 33.5) | Objet seul ; brouillon de fiche (a) sur demande |
| Notification CNIL | Acteur : art. 33.1 | Délai de notification (art. 33.1) | Canal et modalités (art. 33.1 et 33.4) |
| Informations après la notification initiale | Acteur : art. 33.4 | Échéance : art. 33.4 | Modalités : art. 33.4 |
| Communication aux personnes | Acteur : art. 34 | Délai de la communication (art. 34.1) | Condition et articulation avec la notification CNIL (art. 34.1) |
| RETEX + remédiation organisationnelle | DPO, responsable de traitement ; volet technique : **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée) | À froid | Renvoi securite-traitements.md |


Textes relus à la source le 2026-12-10 (§9) : à relire en session avant
tout usage en acte (matrice §2.2 du `SKILL.md`). Aucune échéance
calendaire n'est calculée.
> Sortie sans texte reçu : « Point à vérifier — acteurs, échéances et conditions du tableau de procédure de notification — RGPD, art. 33 et art. 34 ».

---

## 7. Déclencheurs de vérification (socle-sources)

Vérifier la source officielle avant de conclure sur :
- le contenu de la notification (art. 33.3) ;
- la documentation des violations (art. 33.5) ;
- les exceptions à la communication aux personnes (art. 34) ;
- le régime de notification en Police-Justice (art. 102 loi 78-17 —
  revérifier en session) ;
- toute règle de calcul du délai (week-ends, jours fériés) : doctrine non
  vérifiée ;
- les obligations de déclaration cyber applicables à la collectivité ;
- la version en vigueur de la méthodologie ENISA / doctrine CNIL de gravité.

---

## 8. Pièges & confusions fréquentes

- **Informations transmises après la notification initiale, condition et
  limite** — RGPD, art. 33.4.
  > Sortie sans texte reçu : « Point à vérifier — transmission d'informations après la notification initiale, sa condition et sa limite — RGPD, art. 33.4 ».
- **Établissement de T0 et échéance calendaire** — RGPD, art. 33.1.
  > Sortie sans texte reçu : « Point à vérifier — point de départ du délai de notification (T0) — RGPD, art. 33.1 ».
- **Date de l'incident et date de connaissance** — RGPD, art. 33.1.
  > Sortie sans texte reçu : « Point à vérifier — point de départ du délai de notification (T0) — RGPD, art. 33.1 ».
- **Remédiation d'un incident cyber** — **BASCULE vers `dsi-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité).
  > Sortie sans texte reçu : « Point à vérifier — remédiation technique d'un incident cyber — RGPD, art. 32 ».
- **Articulation entre communication aux personnes et notification CNIL** — RGPD, art. 33 et art. 34.
  > Sortie sans texte reçu : « Point à vérifier — articulation entre notification à l'autorité de contrôle et communication aux personnes — RGPD, art. 33 et art. 34 ».
- **Qualification du risque selon les catégories de données** — méthodologie ENISA et doctrine CNIL de gravité (version à dater).
  > Sortie sans texte reçu : « Point à vérifier — méthode d'évaluation du risque et de la gravité d'une violation — méthodologie ENISA et doctrine CNIL de gravité (version à dater) ».
- **Incident de sécurité et violation de données** — RGPD, définition de la violation de données (article des définitions, à identifier en session).
  > Sortie sans texte reçu : « Point à vérifier — qualification d'un incident de sécurité ou d'une violation — RGPD, définition de la violation de données (article des définitions, à identifier en session) ».
- **Évaluation du risque avant notification** — RGPD, art. 33.1.
  > Sortie sans texte reçu : « Point à vérifier — seuil de notification à l'autorité de contrôle — RGPD, art. 33.1 ».
- **Documentation des violations** — RGPD, art. 33.5.
  > Sortie sans texte reçu : « Point à vérifier — documentation des violations — RGPD, art. 33.5 ».
- **Notification par le sous-traitant et date de sa connaissance** — RGPD, art. 33.2 ; point ouvert (§5.5).
  > Sortie sans texte reçu : « Point à vérifier — rôle du sous-traitant dans la notification d'une violation, destinataire et délai de son information — RGPD, art. 33.1, art. 33.2 et art. 28 ; lignes directrices du CEPD sur la notification des violations (version à dater, non relues) ».
- **Point de départ du délai selon la personne qui a connaissance** — RGPD, art. 33.1 ; point ouvert (§5.2).
  > Sortie sans texte reçu : « Point à vérifier — point de départ du délai de notification et notion de connaissance — RGPD, art. 33.1 ; lignes directrices du CEPD sur la notification des violations (version à dater, non relues) ».
- **Seuil de la communication aux personnes** — RGPD, art. 34.1.
  > Sortie sans texte reçu : « Point à vérifier — seuil et exceptions de la communication aux personnes — RGPD, art. 34.1, 34.3 et 34.4 ».
- **Statut du CCAS** — code de l'action sociale et des familles.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles ».

---

## 9. Données / références à vérifier

- Art. 33.1, 33.2, 33.4, 33.5, 34 RGPD : texte lu sur cnil.fr le
  2026-12-10 (rectificatif JOUE du 23/05/2018 ; vigueur d'une modification
  ultérieure non constatable par cette source) — à relire en session avant
  usage.
- Art. 102 loi 78-17 (LEGIARTI000037817673, relevé le 2026-12-10) :
    régime de notification en titre III — à relire en session avant usage.
- CE, 22/07/2022, n° 449694 (CETATEXT000046082429, relevé le 2026-12-10 —
    à relire en session avant usage) : art. 32 et 33 RGPD.
- Formulaire et téléservice CNIL de notification : vérifier l'état en ligne.
- Méthodologie ENISA de gravité et doctrine CNIL violations : **dater la
  version citée**.
- Lignes directrices CEPD sur la notification des violations : dater la
  version (la page CNIL « notifier une violation » cite les lignes
  directrices 01/2021 sur les exemples de notification — version et date
  non lues).
- Règle « week-ends et jours fériés » : doctrine non vérifiée.
- Régimes de déclaration d'incident cyber (ANSSI) applicables : à vérifier
  au cas d'espèce.

---

## 10. Livrables

- **Notification de violation + fiche de documentation (sur demande)** →
    `assets/notification-violation-modele.md`. Contenu de la notification :
  RGPD, art. 33.3 ; documentation des violations : RGPD, art. 33.5 (`[T0 À
  ÉTABLIR]` si T0 inconnu).
  > Sortie sans texte reçu : « Point à vérifier — contenu de la notification — RGPD, art. 33.3 ».
  > Sortie sans texte reçu : « Point à vérifier — documentation des violations — RGPD, art. 33.5 ».
- **Sortie externe** (notification à l'autorité de contrôle, communication aux personnes) :
  brouillon soumis à revue humaine obligatoire avant envoi (`SKILL.md` §8).
- Communication aux personnes : contenu et langage (RGPD, art. 34).
  > Sortie sans texte reçu : « Point à vérifier — contenu et langage de la communication aux personnes — RGPD, art. 34 ».

---

## 11. Double échelle [risque / confiance]

- Qualification « violation ou non » : niveau de risque et conduite en cas de doute, d'après le texte lu en session.
- Décision de notifier / ne pas notifier : niveau de risque, d'après le texte lu en session.
- Notification CNIL en cas de doute sur le risque : niveau de risque et conduite, d'après le texte lu en session.
- Communication aux personnes : niveau de risque et conduite en cas de doute, d'après le texte lu en session.
- Régime Police-Justice : niveau de confiance.

---

## 12. Checklist de branche

0. Incident cyber : BASCULE vers `dsi-fpt` annoncée avec sa disponibilité, une
   seule fois, sans reprise plus bas ;
   ou limite signalée et arrêt sur le fond technique si le skill est absent ?
1. T0 de connaissance daté et tracé, distinct de la date de l'incident —
   ou `[T0 À ÉTABLIR]` et aucune échéance calendaire ? Restitution de
   l'art. 33.1 relancée par une demande neutre si elle ne contient pas le
   délai et son point de départ, ou relance non faite signalée dans la ligne
   « Dispositions » ?
2. Régime identifié (RGPD / Police-Justice) — STOP RÉGIME affiché si
   frontière proche ?
3. Responsable de traitement désigné d'après les faits, sinon « à désigner »
   (jamais une désignation probable ou « à confirmer ») ?
4. Documentation des violations : objet seul, en point à vérifier sans texte reçu (RGPD, art. 33.5) ?
5. Seuils de notification et de communication : articulation lue en session
   (RGPD, art. 33 et art. 34) ? Art. 34 cité parmi les textes à lire dès que
   la communication aux personnes est nommée ? Risque qualifié sur les données
   effectivement connues ?
6. Sous-traitant : notification reçue, éléments factuels exigés, rôle de
   chacun dans la notification clarifié (point ouvert, §5.5) ?
7. Articulations traitées : ANSSI/cyber, plainte, assurance, paiement d'une
   rançon (références ANSSI et CNIL datées) ?
8. Décision renvoyée au responsable de traitement
   (garde-fou §5.2.a) ? Revue humaine rappelée avant toute sortie externe ?
9. Renvois faits : securite-traitements.md (fond technique),
   relations-cnil.md (suites) ?
10. RETEX proposé + entrée `JOURNAL.md` si cas significatif ?
