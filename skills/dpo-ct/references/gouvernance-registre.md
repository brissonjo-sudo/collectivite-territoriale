# Branche — Gouvernance & registre

## 1. Périmètre / Exclusions

Cette branche couvre la désignation et le positionnement du DPO (art. 37 à
39 RGPD — à confirmer en version consolidée), le registre des activités de
traitement (art. 30 — à confirmer en version consolidée), l'accountability et
la documentation de conformité, la politique de protection des données, la
sensibilisation des agents et des élus, et le pilotage de la conformité (plan
d'action, bilan annuel au responsable de traitement).

**Exclusions** — renvoyer par pointeur, ne pas traiter ici :
- réalisation et opportunité d'une **AIPD** → `aipd.md` ;
- mesures de **sécurité** de fond (art. 32) → `securite-traitements.md` ;
- encadrement de la **sous-traitance** et transferts →
  `sous-traitance-transferts.md` ;
- qualification initiale d'une situation → routeur `analyse-situation.md`.

## 2. Questions couvertes

- « Devons-nous désigner un DPO ? Qui peut l'être ? Où le rattacher ? »
- « Que doit contenir le registre ? Comment le structurer ? »
- « Comment créer / mettre à jour une fiche de registre pour ce projet ? »
- « Comment prouver notre conformité (accountability) ? »
- « Comment sensibiliser les agents et les élus ? »
- « Que mettre dans le bilan annuel et le plan d'action ? »

## 3. Arbre de traitement

1. **Question** : gouvernance (DPO, politique, pilotage) ou registre
   (fiche, mise à jour, structure) ?
2. **Variables à lever** (§4) : responsable de traitement, entités
   satellites, régime, traitement nouveau ou existant.
3. **Décision** : appliquer les règles métier (§5) ; distinguer obligation
   et bonne pratique.
4. **Vérification** : déclencheurs §7 → socle-sources avant de conclure.
5. **Livrable** : fiche de registre, avis DPO, ou plan d'action (§10).

## 4. Variables à lever

- **Responsable de traitement** (l'entité que la demande dit avoir décidé du fichier est nommée d'après ce fait, `SKILL.md` §5.3) : statut du CCAS et des entités satellites, tenue d'un registre par personne morale — CASF ; RGPD, art. 30.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et des
  > entités satellites, tenue d'un registre par personne morale — CASF ; RGPD,
  > art. 30 ».
- **Régime** : RGPD ou Police-Justice (STOP RÉGIME, `SKILL.md` §5.2.b) ? Place des traitements Police-Justice au registre — RGPD, art. 30 (§5.3).
  > Sortie sans texte reçu : « Point à vérifier — place des traitements Police-Justice au registre — RGPD, art. 30 ».
- **Rôle** : la collectivité agit-elle en responsable de traitement ou en
  sous-traitant (ex. prestation pour une autre collectivité) ? Registre du sous-traitant — RGPD, art. 30.2.
  > Sortie sans texte reçu : « Point à vérifier — registre du sous-traitant — RGPD, art. 30.2 ».
- **Traitement nouveau ou modifié** : impact registre immédiat ; impact
  AIPD → `aipd.md`.
- **Existence** d'un DPO désigné, de ses moyens, de son rattachement.
- Traitements **papier** et traitements portés par des tiers (logiciels
  métiers, téléservices mutualisés) inclus dans l'inventaire ?

## 5. Règles métier

### 5.1 Désignation du DPO

- **Désignation du DPO par une autorité ou un organisme public** — RGPD, art. 37.1.
  > Sortie sans texte reçu : « Point à vérifier — conditions de désignation
  > d'un DPO par une autorité ou un organisme public — RGPD, art. 37.1 ».
- **Formes de désignation du DPO** — RGPD, art. 37.
  La posture de DPO mutualisé n'est pas couverte par ce skill (`SKILL.md` §8) ; signaler la limite si le cas se présente.
  > Sortie sans texte reçu : « Point à vérifier — formes de désignation du DPO — RGPD, art. 37 ».
- **Publication et communication à la CNIL des coordonnées du DPO** — RGPD, art. 37.7.
  > Sortie sans texte reçu : « Point à vérifier — publication et communication
  > à la CNIL des coordonnées du DPO — RGPD, art. 37.7 ; téléservice CNIL
  > (version datée) ».
- **Désignation d'un DPO unique pour plusieurs entités** — RGPD, art. 37.3.
  > Sortie sans texte reçu : « Point à vérifier — désignation d'un DPO unique
  > pour plusieurs entités publiques — RGPD, art. 37.3 ».

### 5.2 Positionnement et moyens

- **Indépendance du DPO** — RGPD, art. 38.3.
  > Sortie sans texte reçu : « Point à vérifier — indépendance du DPO et
  > protection contre les sanctions liées à ses missions — RGPD, art. 38.3 ».
- **Compatibilité des autres fonctions du DPO (conflit d'intérêts)** — RGPD, art. 38.6 ; lignes directrices DPO du G29/CEPD (WP243, version datée).
  Signaler tout conflit (garde-fou `SKILL.md` §5.2.a).
  > Sortie sans texte reçu : « Point à vérifier — compatibilité des autres
  > fonctions du DPO avec l'absence de conflit d'intérêts — RGPD, art. 38.6 ;
  > lignes directrices DPO du G29/CEPD (WP243, version datée) ; page CNIL «
  > Devenir délégué » ».
- **Précédents de sanction et jurisprudence CJUE sur le conflit d'intérêts du DPO** — registre des sanctions CNIL/CEPD ; jurisprudence CJUE.
  Quand la question se pose, **signaler que ces précédents existent et les rechercher en session** (registre des sanctions CNIL/CEPD, jurisprudence CJUE) — ne jamais citer un numéro de décision ou d'arrêt de mémoire : l'attribution erronée d'une jurisprudence est l'erreur la plus dommageable dans un avis (règle de provenance, socle §6).
  > Sortie sans texte reçu : « Point à vérifier — sanctions européennes et
  > jurisprudence CJUE sur le conflit d'intérêts du DPO — registre des
  > sanctions CNIL/CEPD ; jurisprudence CJUE ».
- **Rattachement du DPO** — RGPD, art. 38.3.
  > Sortie sans texte reçu : « Point à vérifier — rattachement du DPO à la
  > direction du responsable de traitement — RGPD, art. 38.3 ».
- **Moyens** : moyens mis à disposition du DPO — RGPD, art. 38.
  > Sortie sans texte reçu : « Point à vérifier — moyens mis à disposition du DPO — RGPD, art. 38 ».
- **Rôle du DPO dans les livrables** — RGPD, art. 39 ; garde-fou §5.2.a.
  > Sortie sans texte reçu : « Point à vérifier — missions du DPO — RGPD,
  > art. 39 ».

### 5.3 Registre des activités de traitement

- **Obligation de registre et dérogation applicable aux petits organismes** — RGPD, art. 30.5.
  > Sortie sans texte reçu : « Point à vérifier — obligation de registre et
  > dérogation applicable aux petits organismes — RGPD, art. 30.5 ».
- **Veille — « Omnibus » (art. 30.5)** — JOUE (non lu).
  > Sortie sans texte reçu : « Point à vérifier — modification annoncée de la
  > dérogation de l'art. 30.5 du RGPD — JOUE (non lu) ».
- **Unité de base du registre** — RGPD, art. 30.1.
  > Sortie sans texte reçu : « Point à vérifier — unité de base du registre
  > (traitement, finalité, outil) — RGPD, art. 30.1 ».
- **Contenu d'une fiche de registre** — RGPD, art. 30.1.
  > Sortie sans texte reçu : « Point à vérifier — contenu obligatoire d'une
  > fiche de registre — RGPD, art. 30.1 (a à g) ; art. 27, art. 32.1 et art.
  > 49.1 al. 2 ».
- **Registre du sous-traitant** — RGPD, art. 30.2.
  > Sortie sans texte reçu : « Point à vérifier — contenu et tenue du registre
  > du sous-traitant — RGPD, art. 30.2 ».
- **Périmètre du registre (traitements papier, traitements Police-Justice)** — §5.3.
  > Sortie sans texte reçu : « Point à vérifier — périmètre du registre (traitements papier, traitements Police-Justice) — RGPD, art. 2 et art. 30 ».
- **Mise à jour du registre** : circuits existants (marchés, délibérations) — RGPD, art. 30.
  > Sortie sans texte reçu : « Point à vérifier — mise à jour du registre —
  > RGPD, art. 30 ».
- **Statut du modèle de registre CNIL** — modèle CNIL (version datée).
  > Sortie sans texte reçu : « Point à vérifier — statut du modèle de registre
  > CNIL — modèle CNIL (version datée) ».

### 5.4 Accountability et documentation

- **Principe de responsabilité (accountability)** — RGPD, art. 5.2 et art. 24.
  > Sortie sans texte reçu : « Point à vérifier — principe de responsabilité
  > (accountability) du responsable de traitement — RGPD, art. 5.2 et art. 24
  > ».
- Dossier de conformité type : registre + AIPD (→ `aipd.md`) + mentions
  d'information (→ `droits-personnes.md`) + contrats art. 28
  (→ `sous-traitance-transferts.md`) + procédures internes (violations,
  droits, habilitations) + preuves de sensibilisation.
- **Politique de protection des données** : document-chapeau validé par le
  responsable de traitement ; engagement, organisation, rôles, procédures.
  > Sortie sans texte reçu : « Point à vérifier — statut de la politique de
  > protection des données — RGPD, art. 24 ».

### 5.5 Sensibilisation et pilotage

- **Sensibilisation des agents et des élus** — accountability (§5.4).
  > Sortie sans texte reçu : « Point à vérifier — sensibilisation des agents
  > et des élus au titre de l'accountability — RGPD, art. 5.2 et art. 24 ».
- **Plan d'action** : priorisation par le risque pour les personnes
  (échelle `SKILL.md` §5.1), échéances, porteurs. Livrable de pilotage.
- **Bilan annuel** au responsable de traitement : état du registre, AIPD
  menées, violations, demandes de droits, actions réalisées et restantes.
  > Sortie sans texte reçu : « Point à vérifier — rôle du DPO dans le bilan
  > annuel — RGPD, art. 39 ».

## 6. Procédures et délais

- **Désignation CNIL** : formalité de désignation du DPO auprès de la CNIL — RGPD, art. 37.7 ; cnil.fr (version datée).
  > Sortie sans texte reçu : « Point à vérifier — formalité de désignation du
  > DPO auprès de la CNIL — RGPD, art. 37.7 ; cnil.fr (version datée) ».
- **Calendrier de mise à jour du registre** — RGPD, art. 30.
  > Sortie sans texte reçu : « Point à vérifier — calendrier de mise à jour du
  > registre — RGPD, art. 30 ».
- **Communication du registre** : mise à disposition de la CNIL et communicabilité à un tiers — RGPD, art. 30 ; CRPA.
  > Sortie sans texte reçu : « Point à vérifier — mise à disposition du
  > registre à la CNIL et communicabilité à un tiers — RGPD, art. 30 ; CRPA ;
  > doctrine CADA/CNIL (version datée) ».
- **Délais propres à cette branche** — `violations.md` ; `droits-personnes.md`.
  > Sortie sans texte reçu : « Point à vérifier — délais applicables aux obligations de cette branche — texte propre à chaque obligation, à lire en session ».

## 7. Déclencheurs de vérification

Appliquer le socle-sources (`socle-sources-verification.md`) avant de
conclure sur :

- contenu **obligatoire** d'une fiche de registre ou du registre
  sous-traitant (matrice §2.2 : contenu obligatoire d'un document) ;
- portée exacte de la **dérogation art. 30.5** ;
- règles d'**incompatibilité** et de positionnement du DPO (art. 38, lignes
  directrices CEPD sur les DPO — à dater) ;
- **procédure de désignation** CNIL en vigueur ;
- communicabilité du registre (CRPA, doctrine CADA/CNIL — à dater) ;
- toute question de base légale ou de durée portée par une fiche (matrice
  §2.2).

## 8. Pièges & confusions fréquentes

- **DPO porteur de projet** : compatibilité de la fonction de DPO avec le portage d'un projet — RGPD, art. 38.6.
  > Sortie sans texte reçu : « Point à vérifier — compatibilité de la fonction
  > de DPO avec le portage d'un projet — RGPD, art. 38.6 ; lignes directrices
  > DPO du G29/CEPD (WP243, version datée) ».
- **Registre et inventaire d'applications** — RGPD, art. 30.1.
  > Sortie sans texte reçu : « Point à vérifier — distinction entre registre
  > et inventaire d'applications — RGPD, art. 30.1 ».
- **Fiche de registre et logiciel** — RGPD, art. 30.1.
  > Sortie sans texte reçu : « Point à vérifier — fiche de registre par
  > finalité ou par logiciel — RGPD, art. 30.1 ».
- **Registre des petites communes** : obligation de registre pour une petite commune — RGPD, art. 30.5 (§5.3).
  > Sortie sans texte reçu : « Point à vérifier — obligation de registre pour une petite commune — RGPD, art. 30.5 ».
- **CCAS et caisse des écoles** : statut du CCAS et de la caisse des écoles — CASF ; RGPD, art. 30 et art. 37.
  > Sortie sans texte reçu : « Point à vérifier — statut du CCAS et de la
  > caisse des écoles, registre et désignation de DPO propres — CASF ; RGPD,
  > art. 30 et art. 37 ».
- **Traitements papier** (cahiers, dossiers, listes) : champ du RGPD pour les fichiers papier — RGPD, art. 2.
  > Sortie sans texte reçu : « Point à vérifier — champ du RGPD pour les
  > fichiers papier — RGPD, art. 2 ».
- **Registre et AIPD** → `aipd.md` — RGPD, art. 30 et art. 35.
  > Sortie sans texte reçu : « Point à vérifier — distinction entre registre
  > et AIPD — RGPD, art. 30 et art. 35 ».
- **Statut de l'avis du DPO** (garde-fou §5.2.a) — RGPD, art. 39.
  > Sortie sans texte reçu : « Point à vérifier — statut de l'avis du DPO —
  > RGPD, art. 39 ».

## 9. Données / références à vérifier

Ne jamais citer de mémoire sans réserve :

- Art. 30, 37, 38, 39, 5.2, 24 RGPD — structure stable, citer avec
  « à confirmer en version consolidée » sauf vérification en session. Les
  art. 30.1, 30.2, 30.5, 37.1, 37.3, 37.7, 38.3 et 38.6 ont été lus sur
  cnil.fr le 2026-12-10 : provenance de la review, non vérification de
  session — à relire avant usage. Ces pages reproduisent le texte de 2016
  et son rectificatif : elles ne permettent pas de constater une
  modification postérieure.
- **Veille** : modification de l'art. 30.5 (« Omnibus ») annoncée par des
  sources secondaires, non en vigueur, non constatée sur source
  officielle. Vérifier au JOUE le texte final et la portée pour les
  autorités publiques avant de modifier §5.3.
- Loi 78-17 : **aucun article de mémoire** (numérotation remaniée) —
  vérifier en session toute disposition nationale invoquée.
- Lignes directrices CEPD (ex-G29) sur les délégués à la protection des
  données : **dater la version**.
- Modèles, guides et téléservice de désignation CNIL : vérifier en ligne,
  **dater**.
- Doctrine CADA / CNIL sur la communicabilité du registre : à dater.

## 10. Livrables

- **Fiche de registre** (création ou mise à jour) →
  `assets/fiche-registre-modele.md`. Éléments obligatoires : ceux de
  l'art. 30.1 (§5.3), régime signalé, date de mise à jour.
- **Avis DPO** (désignation, organisation, arbitrage de gouvernance) →
  `assets/avis-dpo-modele.md`. Comporte toujours : rappel du rôle
  consultatif, analyse, niveau de risque, recommandation au responsable de
  traitement.
- **Plan d'action / bilan annuel** : pas de générateur dédié ; structurer
  selon §5.5 (état des lieux, priorités par risque, échéances, porteurs).
- Cas incomplet → ne jamais halluciner : produire un brouillon marqué
  `[INCOMPLET]` listant les champs manquants (`SKILL.md` §6).

## 11. Double échelle [risque / confiance]

- **Niveau de risque et confiance par sujet de la branche** — échelle de `SKILL.md` §5.1.
  > Sortie sans texte reçu : « Point à vérifier — niveau de risque et de
  > confiance du sujet traité — méthode d'évaluation du DPO, non
  > normative ».

## 12. Checklist de branche

1. Responsable de traitement nommé — statut du CCAS et des satellites
   vérifié (CASF) ?
2. Régime identifié pour chaque traitement inscrit (STOP RÉGIME si
   frontière proche) ?
3. Fiche de registre : unité de construction vérifiée (RGPD, art. 30.1) ?
4. Contenu obligatoire complet ou champs manquants listés `[INCOMPLET]` ?
5. Traitements papier et sous-traitances couverts ?
6. Registre du sous-traitant : cas de la collectivité traitant pour un tiers
   (RGPD, art. 30.2) ?
7. Conflit d'intérêts DPO vérifié et signalé le cas échéant (§5.2.a) ?
8. Références citées avec réserve « à confirmer en version consolidée » ;
   doctrine CNIL/CEPD datée ?
9. Sortie formulée en **recommandation** au responsable de traitement,
   jamais en décision ?
10. Renvois AIPD / sécurité / sous-traitance faits par pointeur, sans
    duplication ?

