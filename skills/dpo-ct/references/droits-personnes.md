# Branche — Droits des personnes

---

## 1. Périmètre / Exclusions

**Couvre** : l'information des personnes (art. 13 et 14 RGPD), les droits
d'accès, de rectification, d'effacement, de limitation, d'opposition et de
portabilité, la notification aux destinataires (art. 19), les directives
post-mortem (loi 78-17, art. 84 et 85), le droit de ne pas faire l'objet
d'une décision fondée exclusivement sur un traitement automatisé (art. 22)
et l'instruction des demandes d'exercice de droits reçues par la
collectivité. Les articles RGPD sont cités d'après le texte lu sur cnil.fr
le 2026-12-10 : à relire en session avant usage.

**Exclut** :
- le volet statutaire d'une demande faite par un agent (dossier, évaluation,
  discipline) → **BASCULE vers `drh-fpt`** (disponibilité à indiquer, §5.11) ;
- la plainte d'une personne auprès de la CNIL et ses suites →
  `references/relations-cnil.md` ;
- la rédaction des clauses d'information dans les contrats de
  sous-traitance → `references/sous-traitance-transferts.md`.

---

## 2. Questions couvertes

- « Un administré demande la copie de son dossier : que lui remettre ? »
- « Peut-on refuser un effacement ? Une opposition ? »
- « Quelle mention d'information sur ce formulaire / téléservice ? »
- « Un avocat / un parent / un héritier demande pour un tiers : valide ? »
- « Quel délai pour répondre ? Peut-on le prolonger ? »
- « Faut-il exiger une pièce d'identité ? »
- « CADA ou RGPD : quel régime pour cette demande de documents ? »

---

## 3. Arbre de traitement

```
1. QUALIFIER LA DEMANDE — quel(s) droit(s) invoqué(s) ? Demande RGPD,
   demande CADA/CRPA, ou les deux (§5.8) ? Données visées (images, fichiers,
   enregistrements) : fait.
   (Sortie sans texte reçu : « Point à vérifier — notion de donnée à
   caractère personnel appliquée aux données visées — RGPD, art. 4 point 1 ».)
2. RÉCEPTION — faits : date, canal, service (`[À ÉTABLIR]` si inconnus).
   (Sortie sans texte reçu : « Point à vérifier — notion de réception de la
   demande et point de départ du délai — RGPD, art. 12.3 ».)
3. IDENTIFIER — régime applicable (RGPD / Police-Justice), responsable
   de traitement concerné, traitements visés. Sans texte reçu, ne dire ni ce
   que le régime change, ni quand un article s'applique ou ne s'applique pas.
   Demandeur agent de la collectivité → §5.11, avant l'instruction.
4. VÉRIFIER L'IDENTITÉ — de façon proportionnée (§5.6) ; tiers → §5.7.
5. INSTRUIRE — conditions et limites du droit invoqué en contexte
   public (§5.2 à §5.5).
6. DÉCIDER — issue de la demande et motivation d'un refus : RGPD,
   art. 12.4 ; décideur : garde-fou §5.2.a du `SKILL.md`.
7. RÉPONDRE — délai (§5.3) et données de tiers (§5.8) →
   assets/reponse-droits-modele.md. Revue humaine avant envoi (`SKILL.md`
   §8). Notification aux destinataires : RGPD, art. 19 (§5.2).
8. SUIVI DES DEMANDES — faits : date, objet, issue `[À ÉTABLIR]` ; forme de la
   décision : sortie de la règle par catégorie (`SKILL.md` §5.3).
```
> Sortie sans texte reçu : « Point à vérifier — délai de réponse et son point de départ — RGPD, art. 12.3 ».

---

## 4. Variables à lever

- **Droit(s) invoqué(s)** — la personne ne cite pas toujours le bon :
  requalifier d'après ce qu'elle veut obtenir.
- **Régime** : RGPD ou Police-Justice (fichier PM, vidéoverbalisation) ?
  Modalités d'exercice des droits en titre III : §5.9. Vidéoprotection :
  §5.10. Revérifier en session (STOP RÉGIME).
  > Sortie sans texte reçu : « Point à vérifier — titre III : exercice direct de l'accès et voie indirecte — loi 78-17, art. 105 à 109 ». STOP RÉGIME en tête (`SKILL.md` §5.2.b).
- **Responsable de traitement** : commune, CCAS, EPCI, État (état civil,
  élections) ? La réponse en dépend.
- **Réception** : date, canal et service qui ont reçu la demande ?
  > Sortie sans texte reçu : « Point à vérifier — point de départ du délai de réponse selon le canal et le service de réception — RGPD, art. 12.3 ».
- **Demandeur** : personne concernée, parent d'un mineur, mandataire,
  héritier ?
- **Traitement visé** : base légale, statut d'archive publique.
  > Sortie sans texte reçu : « Point à vérifier — incidence de la base légale et du statut d'archive publique sur l'opposition, la portabilité et l'effacement — RGPD, art. 17, 20 et 21 ; code du patrimoine, à identifier en session ».
- Demande **manifestement infondée ou excessive** (répétitive) ?
  > Sortie sans texte reçu : « Point à vérifier — titre III : exercice direct de l'accès, voie indirecte, demande infondée ou abusive — loi 78-17, art. 105 à 109 ». STOP RÉGIME en tête (`SKILL.md` §5.2.b).

---

## 5. Règles métier

### 5.1 Information à deux niveaux (art. 12 à 14 RGPD)
**Moment et modalités de l'information des personnes** — RGPD, art. 12 à 14.
> Sortie sans texte reçu : « Point à vérifier — moment et modalités de l'information des personnes (collecte directe et indirecte) — RGPD, art. 12 à 14 (art. 13 et art. 14.3) ».

**Contenu obligatoire des mentions d'information, et exceptions** — RGPD, art. 13.1, 13.2, 13.4, 14.1, 14.2 et 14.5 ; art. 6.1 al. 2.
> Sortie sans texte reçu : « Point à vérifier — contenu obligatoire des mentions d'information, et exceptions — RGPD, art. 13.1, 13.2, 13.4, 14.1, 14.2 et 14.5 ; art. 6.1 al. 2 ».

**Texte reçu** : toute phrase qui énonce une obligation des art. 13.1, 13.2 ou
13.3 porte elle-même l'exception de l'art. 13.4 ; pour l'art. 14, celle de
l'art. 14.5. L'art. 14.5 énumère des cas distincts : pour chaque cas invoqué,
la phrase garde ses propres conditions et les garanties que le texte reçu y
attache, sans les fondre en une exception générale. Plusieurs contenus à citer (destinataires, durée) : une seule
phrase donne l'obligation et son exception, puis la liste nomme les contenus,
sans répéter « doit ». Paragraphe d'exception non reçu : lecture ciblée ; à
défaut, l'obligation reste un point à vérifier.

**Information sur chaque droit** — RGPD, art. 13.2 b), art. 20.3 et art. 21.1.
> Sortie sans texte reçu : « Point à vérifier — obligation d'informer sur chaque droit, et exclusions de portabilité et d'opposition — RGPD, art. 13.2 b), art. 20.3 et art. 21.1 ».

**Mentions nationales d'information** — loi 78-17, art. 48 (LEGIARTI000043887431) et art. 85.
> Sortie sans texte reçu : « Point à vérifier — mentions nationales d'information (directives post-mortem, mineur de moins de 15 ans, exceptions) — loi 78-17, art. 48 (LEGIARTI000043887431) (⚠️ non vérifié) et art. 85 ».

Générateur → `assets/mention-information-modele.md`.

### 5.2 Chaque droit avec ses limites en contexte public
- **Accès** — RGPD, art. 15 ; CE, 20/10/2026, n° 511156 ; loi 78-17,
  art. 49 al. 1. Articulation avec l'accès aux documents administratifs
  (§5.8).
  > Sortie sans texte reçu : « Point à vérifier — contenu et limites du droit d'accès, y compris données inexistantes ou détruites — RGPD, art. 15 ; CE, 20/10/2026, n° 511156 (⚠️ non vérifié) ; loi 78-17, art. 49 al. 1 ».
- **Rectification** — RGPD, droit de rectification (article à identifier en
  session).
  > Sortie sans texte reçu : « Point à vérifier — contenu du droit de rectification et actes authentiques — RGPD, droit de rectification (article à identifier en session) ».
- **Effacement** — code du patrimoine, art. R. 212-14 et L. 212-2 ; loi
  78-17, art. 78 ; RGPD, art. 17. Renvoi
  `references/socle-sources-verification.md` §4.
  > Sortie sans texte reçu : « Point à vérifier — effacement, archives publiques et visa préalable à toute élimination — code du patrimoine, art. R. 212-14 et L. 212-2 ; loi 78-17, art. 78 ; RGPD, art. 17 ».
- **Limitation** — RGPD, art. 18.
  > Sortie sans texte reçu : « Point à vérifier — contenu du droit à la limitation — RGPD, art. 18 ».
- **Notification aux destinataires** — RGPD, art. 19.
  > Sortie sans texte reçu : « Point à vérifier — notification aux destinataires après rectification, effacement ou limitation — RGPD, art. 19 ».
- **Opposition** — RGPD, art. 21.1 et art. 23 ; loi 78-17, art. 56.
  > Sortie sans texte reçu : « Point à vérifier — conditions et exclusions du droit d'opposition — RGPD, art. 21.1 et art. 23 ; loi 78-17, art. 56 ».
- **Portabilité** — RGPD, art. 20.1 et art. 20.3.
  > Sortie sans texte reçu : « Point à vérifier — champ du droit à la portabilité et exclusion pour les missions d'intérêt public — RGPD, art. 20.1 et art. 20.3 ».
- **Directives post-mortem et droits des héritiers** — loi 78-17, art. 84 et
  art. 85 (LEGIARTI000037813984 et LEGIARTI000039280582).
  > Sortie sans texte reçu : « Point à vérifier — droits des héritiers et directives post-mortem — loi 78-17, art. 84 et art. 85 (LEGIARTI000037813984 et LEGIARTI000039280582) (⚠️ non vérifié) ».
- **Décision individuelle automatisée** — RGPD, art. 22 ; jurisprudence, non
  lue.
  > Sortie sans texte reçu : « Point à vérifier — droit de ne pas faire l'objet d'une décision automatisée, exceptions et garanties — RGPD, art. 22 ; jurisprudence, non lue ».

### 5.3 Délais
**Délai de réponse, prolongation et point de départ** — RGPD, art. 12.3 ; CE,
31/12/2025, n° 497866.
> Sortie sans texte reçu : « Point à vérifier — délai de réponse à une demande d'exercice de droits, prolongation et point de départ — RGPD, art. 12.3 ; CE, 31/12/2025, n° 497866 (⚠️ non vérifié) ».

**Texte reçu — échéance sous condition.** Quand la restitution donne la durée, le
point de départ et la prolongation avec ses conditions, et que la demande porte une
date, la réponse donne une **date utile**, une seule fois, dans la phrase même qui
restitue la règle : « Si la demande a été reçue le [date], alors, d'après l'art. 12.3
(à relire), la réponse est attendue [durée et point de départ restitués], soit le
[date calculée], sauf [prolongation, avec toutes ses conditions]. » Puis : « Date de
réception : `[À ÉTABLIR]`. » Si elle est établie par la demande, elle s'écrit comme
un fait.
- La date calculée ne s'écrit jamais sans son « si » ni sans la prolongation ; celle-ci
  garde chaque mot qui la restreint dans la restitution, même bref en tête de phrase.
- Les congés et fermetures ne reçoivent aucune conclusion.
  > Sortie sans texte reçu : « Point à vérifier — effet des jours non ouvrés et des fermetures sur le délai de réponse — RGPD, art. 12.3 ; règles de calcul des délais, à identifier en session ».
- Conseil du DPO, sans l'attribuer au texte : lancer la recherche et le tri dès
  maintenant, sans attendre la fin de la fermeture.
- Durée, point de départ ou prolongation non restitués : formule ci-dessus, aucune
  date calculée. Une violation de données n'est jamais concernée
  (`references/violations.md`).

### 5.4 Gratuité
**Gratuité de la réponse et demandes manifestement infondées ou excessives** —
RGPD, art. 12.5 ; loi 78-17, art. 109 (LEGIARTI000037817694).
> Sortie sans texte reçu : « Point à vérifier — gratuité de la réponse et demandes manifestement infondées ou excessives — RGPD, art. 12.5 ; loi 78-17, art. 109 (LEGIARTI000037817694) (⚠️ non vérifié) ».

**Texte reçu** : l'art. 12.5 se restitue, sans l'omettre, en **une seule phrase**
qui réunit le principe, l'exception et tout ce que la restitution y attache,
sans rien ajouter de mémoire ; ni « en principe … » suivi d'une phrase en
« toutefois … », ni liste.

### 5.5 Refus
**Motivation et voies de recours d'un refus ; délai de notification du
refus** — RGPD, art. 12.4.
> Sortie sans texte reçu : « Point à vérifier — motivation et voies de recours d'un refus, et délai de notification du refus — RGPD, art. 12.4 ».

### 5.6 Vérification d'identité proportionnée
**Effet d'une demande de justificatif d'identité sur le délai** — RGPD,
art. 12.6 ; lignes directrices du CEPD sur le droit d'accès (non lues).

**Pièce d'identité et proportionnalité** — doctrine CNIL (version à dater).
> Sortie sans texte reçu : « Point à vérifier — vérification d'identité, effet sur le délai, justificatif systématique — RGPD, art. 12.6 ; doctrine CNIL (version à dater) ; lignes directrices du CEPD sur le droit d'accès (non lues) ».

### 5.7 Demande d'un tiers
- **Parent / représentant légal d'un mineur** : vérifier la qualité et
  l'autorité parentale ; attention aux situations familiales conflictuelles.
- **Avocat / mandataire** : condition de recevabilité de la demande d'un
  mandataire (mandat, à identifier en session).
- **Héritier** : régime des directives post-mortem (§5.2 ; loi 78-17, art. 84
  et 85) — revérifier en session avant toute réponse.
  > Sortie sans texte reçu : « Point à vérifier — demandes présentées par un parent, un mandataire ou un héritier — RGPD, art. 12 et 15 ; loi 78-17, art. 84 et 85 ; régime de l'autorité parentale et du mandat, à identifier en session ».

### 5.8 RGPD et CADA
**Articulation entre droit d'accès RGPD et accès aux documents
administratifs** — RGPD, art. 15 ; CRPA (accès aux documents administratifs),
à identifier en session.
> Sortie sans texte reçu : « Point à vérifier — articulation entre droit d'accès RGPD et accès aux documents administratifs — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».

### 5.9 Droits en régime Police-Justice
**Droits en titre III : exercice direct, restrictions, voie indirecte via la
CNIL, recours** — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à
LEGIARTI000037817698).
> Sortie sans texte reçu : « Point à vérifier — droits en titre III : exercice direct, restrictions, voie indirecte via la CNIL, recours — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à LEGIARTI000037817698) (⚠️ non vérifié) ».

**Opposition et dossiers judiciaires en titre III** — loi 78-17, art. 110 et
art. 111.
> Sortie sans texte reçu : « Point à vérifier — opposition et dossiers judiciaires en titre III — loi 78-17, art. 110 et art. 111 ».

Art. 104 à 111 relevés le 2026-12-10 (LEGIARTI000037817684 à
LEGIARTI000037817698, art. 104 à 111 dans l'ordre) : à relire en session
avant citation. Afficher le STOP RÉGIME dès qu'un fichier PM est visé.

### 5.10 Personnes filmées par un système de vidéoprotection
Alerte : existence des images et durée de conservation `[À ÉTABLIR]`, à
vérifier auprès du responsable de traitement ; l'alerte ne présume aucune
conséquence (ni destruction, ni échéance).

**Information du public par un système de vidéoprotection** — CSI,
art. **R. 253-6** (LEGIARTI000048476439).
> Sortie sans texte reçu : « Point à vérifier — information du public par un système de vidéoprotection — code de la sécurité intérieure, art. R. 253-6 (LEGIARTI000048476439) (⚠️ non vérifié) ».
Établir d'abord la ou les finalités du système, comme un fait
(`analyse-situation.md` §1, étape 3) ; le régime reste un point à vérifier et
aucune phrase ne dit ce qui le détermine. Thèmes à vérifier, régime par régime :
- **titre II** (RGPD) : droits des personnes filmées, dont le droit d'obtenir
  une copie, et restriction de l'accès — RGPD, art. 15, 16, 17, 18 et 23 ; loi 78-17, art. 52
  (LEGIARTI000037823118) ;
  > Sortie sans texte reçu : « Point à vérifier — droits des personnes filmées en titre II et restriction de l'accès — RGPD, art. 15, 16, 17, 18 et 23 ; loi 78-17, art. 52 (LEGIARTI000037823118) (⚠️ non vérifié) ».
- **titre III** (Police-Justice) : droits des personnes filmées et motifs de
  restriction — loi 78-17, art. 105 à 108 ; CSI, art. R. 253-6 III ;
  > Sortie sans texte reçu : « Point à vérifier — droits des personnes filmées en titre III et motifs de restriction — loi 78-17, art. 105 à 108 ; CSI, art. R. 253-6 III ».
- **titre IV** : droits des personnes filmées — loi 78-17, art. 118 ;
  > Sortie sans texte reçu : « Point à vérifier — droits des personnes filmées en titre IV — loi 78-17, art. 118 ».
- **visionnage** : visionnage des enregistrements et motifs de refus — RGPD,
  art. 15 ; loi 78-17, art. 105 ; CSI, art. R. 253-6 ;
  > Sortie sans texte reçu : « Point à vérifier — visionnage des enregistrements et motifs de refus — RGPD, art. 15 ; loi 78-17, art. 105 ; CSI, art. R. 253-6 ».
- **opposition** : traitements de vidéoprotection — RGPD, art. 21 ; loi 78-17,
  art. 110 et 117 ;
  > Sortie sans texte reçu : « Point à vérifier — opposition pour les traitements de vidéoprotection — RGPD, art. 21 ; loi 78-17, art. 110 et 117 ».
- **images déjà détruites** au terme de la durée de conservation : voir
  l'accès au §5.2.
  > Sortie sans texte reçu : « Point à vérifier — accès à des images déjà détruites — RGPD, art. 15 ; CE, 20/10/2026, n° 511156 (⚠️ non vérifié) ».
- **protection des tiers filmés** — RGPD, art. 15.4 ; CSI.
  > Sortie sans texte reçu : « Point à vérifier — modalités de protection des tiers filmés — RGPD, art. 15.4 ; CSI ».
- **éléments pour retrouver les images** (date, heure, lieu, description) :
  champs `[À ÉTABLIR]` remplis avec ce que la demande contient déjà ; aucune
  phrase sur ce que la personne donne, doit ou peut fournir.
  > Sortie sans texte reçu : « Point à vérifier — informations que le responsable de traitement peut demander pour retrouver les images — RGPD, art. 12 et 15 ; CSI, art. R. 253-6 ».

Autorisation et doctrine d'emploi du système → **BASCULE vers `dpm-fpt`**
(disponibilité à indiquer ; si absent : limite signalée, fond non traité).

### 5.11 Demande d'un agent de la collectivité
Une demande d'un agent, actuel ou ancien, sur ce que la collectivité détient à son
sujet (dossier administratif, évaluations, notes, courriels de la hiérarchie) porte
deux volets. Le renvoi se fait dès la première mention, **même si la question vient
du service RH ou n'en parle pas** :
« Volet statutaire (dossier administratif, évaluation, discipline) : **BASCULE vers
`drh-fpt`** ; `drh-fpt` [disponible / non disponible] dans cette session, fond non
traité. » (disponibilité à indiquer ; si absent : limite signalée, fond non traité)
- **Le DPO garde** la demande d'exercice de droits : où chercher, quelles catégories
  de documents, données de tiers, réponse à préparer.
- **Tri par catégorie** (dossier, évaluations, courriels, notes) : pour chacune,
  qui la détient et ce qui est à examiner. Une position donnée en bloc (« non
  communicable ») n'est ni confirmée ni écartée : recommander l'examen document par
  document.
  > Sortie sans texte reçu : « Point à vérifier — documents internes et données de tiers dans une demande d'accès — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».

---

## 6. Procédures et délais

| Étape | Acteur | Échéance | Point de contrôle |
|---|---|---|---|
| Réception | — | — | date, canal, service : faits `[À ÉTABLIR]` |
| Vérification d'identité / mandat | DPO | Effet sur le délai (art. 12.6) | Voir §5.6 |
| Instruction | DPO + service métier | Délai d'instruction (art. 12.3) | Limites du droit en contexte public |
| Prolongation éventuelle | Responsable de traitement | Conditions de la prolongation (art. 12.3) | Motivation (art. 12.3) |
| Réponse | Responsable de traitement | Délai de réponse (art. 12.3) | Données de tiers ; refus (art. 12.4) ; revue humaine avant envoi |
| Notification aux destinataires | DPO + service métier | Cas de notification (art. 19) | Exceptions (art. 19) |

> Sortie sans texte reçu : « Point à vérifier — échéances et conditions du tableau de procédure des droits — RGPD, art. 12.3, 12.4, 12.6 et art. 19 ».

---

## 7. Déclencheurs de vérification (socle-sources)

Vérifier la source officielle avant de conclure sur :
- le contenu obligatoire des mentions d'information (art. 13/14) ;
- les effets d'une demande de justificatif d'identité sur le délai
  (art. 12.6) ;
  > Sortie sans texte reçu : « Point à vérifier — effets d'une demande de justificatif d'identité sur le délai — RGPD, art. 12.6 ».
- les directives post-mortem et droits des héritiers (loi 78-17, art. 84
  et 85 — revérifier en session) ;
- l'exercice des droits en régime Police-Justice (titre III) ;
- les droits des personnes filmées (CSI, art. R. 253-6) ;
- la procédure d'élimination d'archives publiques (code du patrimoine) ;
- la doctrine CNIL sur la vérification d'identité (version datée) ;
- la frontière CADA/CRPA au cas d'espèce.

---

## 8. Pièges & confusions fréquentes

- **Pièce d'identité et proportionnalité** — doctrine CNIL (version à dater).
  > Sortie sans texte reçu : « Point à vérifier — vérification d'identité, effet sur le délai, justificatif systématique — RGPD, art. 12.6 ; doctrine CNIL (version à dater) ; lignes directrices du CEPD sur le droit d'accès (non lues) ».
- **Réception de la demande et point de départ du délai** — RGPD, art. 12.3.
  > Sortie sans texte reçu : « Point à vérifier — notion de réception de la demande et point de départ du délai — RGPD, art. 12.3 ».
- **Effet d'une demande de justificatif d'identité sur le délai** — RGPD, art. 12.6.
  > Sortie sans texte reçu : « Point à vérifier — effet d'une demande de justificatif d'identité sur le délai — RGPD, art. 12.6 ».
- **Effacement et archives publiques** — code du patrimoine, art. R. 212-14 et L. 212-2 ; RGPD, art. 17.
  > Sortie sans texte reçu : « Point à vérifier — effacement, archives publiques et visa préalable à toute élimination — code du patrimoine, art. R. 212-14 et L. 212-2 ; loi 78-17, art. 78 ; RGPD, art. 17 ».
- **Notification aux destinataires** — RGPD, art. 19.
  > Sortie sans texte reçu : « Point à vérifier — notification aux destinataires après rectification, effacement ou limitation — RGPD, art. 19 ».
- **Articulation entre droit d'accès RGPD et accès aux documents administratifs** — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session.
  > Sortie sans texte reçu : « Point à vérifier — articulation entre droit d'accès RGPD et accès aux documents administratifs — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».
- **Données de tiers dans les documents communiqués** — RGPD, art. 15 ; CRPA, à identifier en session.
  > Sortie sans texte reçu : « Point à vérifier — données de tiers dans les documents communiqués — RGPD, art. 15 ; CRPA (accès aux documents administratifs), à identifier en session ».
- **Portabilité et opposition en mission d'intérêt public** — RGPD, art. 20.3 et art. 21.1.
  > Sortie sans texte reçu : « Point à vérifier — conditions et exclusions des droits d'opposition et de portabilité — RGPD, art. 20.1, art. 20.3, art. 21.1 et art. 23 ».
- **Décision individuelle automatisée** — RGPD, art. 22.
  > Sortie sans texte reçu : « Point à vérifier — droit de ne pas faire l'objet d'une décision automatisée, exceptions et garanties — RGPD, art. 22 ; jurisprudence, non lue ».
- **Motivation et voies de recours d'un refus** — RGPD, art. 12.4.
  > Sortie sans texte reçu : « Point à vérifier — motivation et voies de recours d'un refus, et délai de notification du refus — RGPD, art. 12.4 ».
- **Régime applicable à un fichier Police-Justice** — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à LEGIARTI000037817698).
  > Sortie sans texte reçu : « Point à vérifier — droits en titre III : exercice direct, restrictions, voie indirecte via la CNIL, recours — loi 78-17, art. 104 à 108 (LEGIARTI000037817684 à LEGIARTI000037817698) (⚠️ non vérifié) ».
- **Statut du CCAS** — code de l'action sociale et des familles.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et responsable de traitement concerné — code de l'action sociale et des familles ».

---

## 9. Données / références à vérifier

- Art. 12 à 22 RGPD : texte lu sur cnil.fr le 2026-12-10 (rectificatif
  JOUE du 23/05/2018 ; vigueur d'une modification ultérieure non
  constatable par cette source) — à relire en session avant usage.
- Loi 78-17 (post-mortem, titre III, modalités nationales) : articles
  relevés le 2026-12-10 (identifiants au fil des §) — revérifier en session
  avant citation.
- Décret 2019-536 (modalités d'exercice des droits ; LEGITEXT000038567662) :
  nouvelle version consolidée datée du 06/12/2026, contenu non lu — ne
  citer aucun article sans relecture de cette version.
- Code du patrimoine (élimination, visa) et CRPA (CADA) : à vérifier au
  cas d'espèce.
- Doctrine CNIL (vérification d'identité, droit d'accès, modèles de
  mentions) et lignes directrices CEPD (droit d'accès, transparence) :
  **dater la version citée**.

---

## 10. Livrables

- **Réponse à une demande d'exercice de droits** →
  `assets/reponse-droits-modele.md`. Éléments obligatoires : rappel de la
  demande et de sa date de réception, droit(s) instruit(s), réponse
  motivée, occultation des tiers, voies de recours en cas de refus (RGPD,
  art. 12.4), signataire de la réponse (garde-fou §5.2.a du `SKILL.md`).
  Sortie externe : revue humaine obligatoire avant envoi (`SKILL.md` §8).
  > Sortie sans texte reçu : « Point à vérifier — contenu obligatoire de la réponse à une demande d'exercice de droits — RGPD, art. 12.4 ».
- **Mention d'information** (deux niveaux) →
  `assets/mention-information-modele.md`. Revue humaine avant publication.

---

## 11. Double échelle [risque / confiance]

- Mention d'information standard : niveau de risque, d'après le texte lu en
  session.
- Instruction d'un droit courant (accès, rectification) : niveau de risque,
  d'après le texte lu en session.
- Refus opposé à une personne, effacement d'archives, demande d'héritier :
  niveau de risque, d'après le texte lu en session.
- Fichier Police-Justice, dossier social, mineur en contexte familial
  conflictuel : niveau de risque, d'après le texte lu en session.

---

## 12. Checklist de branche

1. Demande qualifiée (droit(s) réellement visé(s), RGPD / CADA / les deux) ?
2. Régime identifié — STOP RÉGIME affiché si fichier PM ou finalité pénale ?
3. Responsable de traitement désigné d'après les faits, sinon « à désigner »
   (jamais une désignation probable ou « à confirmer ») ?
4. Date de réception tracée, délai calculé, prolongation motivée si besoin ?
5. Identité / mandat : vérification et proportionnalité lues en session (§5.6) ?
6. Limites du droit invoqué en contexte public lues en session (§5.2) ?
7. Données de tiers dans la réponse : traitement lu en session (§5.8) ?
8. Motivation et voies de recours d'un refus : texte lu en session
   (RGPD, art. 12.4) ?
9. Décision formellement portée par le responsable de traitement
   (garde-fou §5.2.a) ?
10. Références loi 78-17 revérifiées en session ; doctrine CNIL datée ?
    Effet d'une demande de justificatif sur le délai : art. 12.6 lu en
    session ? Notification aux destinataires : art. 19 lu en session ?
11. Livrable produit via le bon générateur (ou brouillon `[INCOMPLET]`),
    revue humaine rappelée avant envoi ?
12. Cas significatif → entrée `JOURNAL.md` proposée ?
13. Demandeur agent : BASCULE vers `drh-fpt` pour le volet statutaire,
    disponibilité à indiquer (§5.11) ?
14. Durée, point de départ et prolongation reçus : échéance donnée sous condition
    de la date de réception (§5.3) ?
