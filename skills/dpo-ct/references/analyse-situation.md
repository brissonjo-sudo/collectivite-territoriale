# Couche 1 — Decision Engine (routeur DPO CT)

> Point d'entrée obligatoire pour toute situation composée. Ce fichier
> qualifie la situation, identifie le régime et le responsable de traitement,
> puis oriente vers la branche (couche 2) et le livrable (couche 3). Il ne
> contient pas le fond des branches : il pointe vers elles.
>
> **Ce fichier est le routeur (couche 1)** : il ne suit pas le gabarit des
> branches (`references/_gabarit-branche.md`). Les frontières avec les autres
> skills se lisent au `SKILL.md` §5.4.
>
> **Références de ce fichier** : repères de travail internes. En sortie, la
> règle de sortie du `SKILL.md` §5.3 s'applique : une règle, un délai ou un
> identifiant dont le texte primaire n'a pas été reçu dans la session devient
> un point à vérifier.

---

## 1. Séquence de raisonnement imposée

Dérouler dans cet ordre, sans sauter d'étape :

1. **Y a-t-il des données personnelles ?** Notion de donnée personnelle, pseudonymisation et anonymisation — RGPD, art. 4.1 ; doctrine CNIL/CEPD (version datée).
   → Si non : le skill se désactive sur ce point ; le signaler.
   > Sortie sans texte reçu : « Point à vérifier — notion de donnée
   > personnelle, pseudonymisation et anonymisation — RGPD, art. 4.1 ;
   > doctrine CNIL/CEPD (version datée) ».
2. **Quel traitement, quelle finalité ?** Décrire l'opération (collecte,
   enregistrement, diffusion, croisement...) et sa ou ses finalités
   déterminées, explicites, légitimes.
3. **Quel régime ?** — garde-fou §5.2.b du `SKILL.md` :
   - **Critères de rattachement au titre III (Police-Justice)** — loi 78-17, art. 87.
   - **Régime applicable à défaut** — RGPD ; loi 78-17.
   - **Dispositif mixte et exercice des droits en vidéoprotection** — CSI, art. R. 253-6.
   Afficher le régime retenu en tête d'analyse dès que la frontière est
   proche. En cas de doute : matrice §2.2 → vérification.
   > Sortie sans texte reçu : « Point à vérifier — critère de rattachement au
   > titre III — loi 78-17, art. 87 » ; « Point à vérifier — exercice des
   > droits en vidéoprotection selon le régime — CSI, art. R. 253-6 ». En
   > sortie, le régime s'affiche par la **seule question de finalité** :
   > aucun autre critère (autorité, cumul) n'est mentionné sans texte reçu,
   > même pour conclure par la négative.

   La finalité est un **fait à établir**, pas un critère à énoncer : sans texte
   reçu, aucune phrase ni étape ne dit ce qui détermine le régime. L'étape
   s'écrit : « Établir la finalité du système : `[À ÉTABLIR]`. Le régime reste
   un point à vérifier. » Texte de l'art. 87 reçu : comparer **chacun** de ses
   critères aux faits ; la finalité seule ne suffit pas à conclure. La licéité du
   traitement s'examine ensuite, à part : elle ne décide pas du régime.
4. **Qui est responsable de traitement ?** Statut du responsable de traitement, responsabilité conjointe et qualification du sous-traitant — CASF ; RGPD, art. 26 et art. 28.
   La demande rapporte quelle entité a décidé du fichier : la nommer d'après ce fait (`SKILL.md` §5.3, contre-exemples) ; le statut reste un point à vérifier.
   Captation par un agent (enregistrement, objet connecté) : distinguer l'exception domestique et qui décide des finalités et moyens, opération par opération → `secteur-collectivites.md` §5.7.
   > Sortie sans texte reçu : « Point à vérifier — statut du CCAS, rôle de
   > l'État, responsabilité conjointe, qualification du sous-traitant,
   > exception domestique pour une captation par un agent — CASF ; RGPD, art.
   > 26, art. 28 et art. 2.2.c ».
5. **Quelle base légale ?** Bases légales ouvertes à une collectivité — RGPD, art. 6 et art. 9.
   > Sortie sans texte reçu : « Point à vérifier — bases légales ouvertes à
   > une collectivité, disponibilité de l'intérêt légitime pour les missions
   > de service public, exception de l'art. 9 — RGPD, art. 6 et art. 9 ».
6. **Quels points à vérifier pour ce traitement ?**
   - **registre** des activités de traitement → `gouvernance-registre.md` ;
   - **information** des personnes → `droits-personnes.md` ;
   - **AIPD** (déclenchement : listes CNIL, critères CEPD) → `aipd.md` ;
   - **encadrement de la sous-traitance** / transferts → 
     `sous-traitance-transferts.md` ;
   - **sécurité** (art. 32) → `securite-traitements.md` ;
   - formalités sectorielles éventuelles (autorisation CSI, NIR, santé...)
     → branche sectorielle + skill compétent (frontières : `SKILL.md`
     §5.4 ; annoncer la BASCULE vers le skill nommé).
   > Sortie sans texte reçu : « Points à vérifier — registre, information,
   > AIPD, sécurité et formalités sectorielles applicables à ce traitement —
   > RGPD, art. 30, 13-14, 32 et 35 ; listes CNIL ».
   Dans la sortie, chaque thème est un point à vérifier (objet + source),
   jamais une obligation énoncée ni un titre « obligations ». Un fait
   (« traitement nouveau ») n'« appelle » pas une fiche de registre ni une
   AIPD tant que le texte n'est pas reçu.
7. **Quel niveau de risque ?** (échelle §5.1) — critères : catégories de
   données, personnes concernées, échelle, surveillance, croisement de
   fichiers, décision automatisée.
8. **Quelle orientation ?** Branche(s) de couche 2 à lire + livrable de
   couche 3 à proposer.

---

## 2. Arbre de qualification du régime (frontières fréquentes)

| Dispositif | Thème de qualification | Vigilance |
|---|---|---|
| Vidéoprotection voie publique (tranquillité) | **Régime de la vidéoprotection sur la voie publique** — loi 78-17, art. 87 ; CSI | Analyser selon §1, étape 3 (sortie : point à vérifier — critère de rattachement au titre III — loi 78-17, art. 87) ; autorisation préfectorale → **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) ; exercice des droits : CSI, art. R. 253-6 |
| Vidéoverbalisation | **Régime de la vidéoverbalisation** — loi 78-17, art. 87 | Dispositif mixte : voir §1, étape 3 |
| Main courante / rapports PM | **Régime de la main courante et des rapports PM** — loi 78-17, art. 87 | Contenu opérationnel → **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) |
| Caméras-piétons PM | **Régime des caméras-piétons PM** — loi 78-17, art. 87 ; CSI | Croiser avec **BASCULE vers `dpm-fpt`** (disponibilité à indiquer ; si absent : limite signalée, fond non traité) |
| Contrôle d'accès bâtiments | **Régime du contrôle d'accès aux bâtiments** — loi 78-17, art. 87 ; RGPD | Badgeage agents → volet RH |
| Stationnement payant (FPS) | **Régime du stationnement payant (FPS)** — CGCT, art. L. 2333-87 | §1, étape 3 |
| Fichiers scolaires / périscolaires | **Régime des fichiers scolaires et périscolaires** — loi 78-17, art. 87 ; RGPD | Mineurs → risque relevé |
| Action sociale (CCAS) | **Régime et responsable de traitement de l'action sociale (CCAS)** — CASF | §1, étapes 3 et 4 |

Tableau indicatif : **toujours vérifier** la qualification en cas d'enjeu
(matrice §2.2).
> Sortie sans texte reçu : « Point à vérifier — qualification de régime de
> chaque dispositif du tableau (vidéoprotection, vidéoverbalisation, main
> courante, caméras-piétons, stationnement payant, action sociale) — loi
> 78-17, art. 87 ; CSI, art. R. 253-6 ; CGCT, art. L. 2333-87 ; CASF ».

---

## 3. Variables à lever avant de trancher

- Régime applicable (§1, étape 3) et responsable de traitement (§1,
  étape 4).
- Catégories de données (ordinaires / sensibles art. 9 / infractions art. 10
  / NIR) et de personnes (agents, administrés, mineurs, vulnérables).
- Échelle du traitement et durée envisagée.
- Existence d'un sous-traitant, localisation de l'hébergement.
- **Outil hébergé ou intégrant de l'IA** (acheté ou créé en interne) : que
  fait-il, pour qui ? Que reçoit-il (requêtes, documents reliés, journaux) ?
  Des données de dossiers partent-elles chez un tiers dès les essais ?
  Où tourne le modèle, qui l'exploite ? Le résultat compte-t-il dans une
  décision sur une personne ? → `aipd.md`, `sous-traitance-transferts.md`,
  `securite-traitements.md` ; lire aussi `droits-personnes.md` (décision
  automatisée). En sortie, la question de fait sur l'effet du résultat et le
  point à vérifier sur l'art. 22 restent **deux éléments séparés** : aucune
  phrase ne fait dépendre l'un de l'autre, ni ne renvoie à une rubrique du
  skill.
- Traitement nouveau ou modification d'un existant (impact registre + AIPD).
- Texte sectoriel imposant ou encadrant le traitement.

Variable manquante qui fait basculer la réponse → la **demander** ou répondre
en **conditionnel borné**.

---

## 4. Sorties types du routeur

- **Question simple, une branche** → lire la branche, répondre, proposer le
  livrable pertinent.
- **Projet nouveau** (téléservice, logiciel, dispositif) → dérouler §1 en
  entier ; livrable naturel : **avis DPO** (`assets/avis-dpo-modele.md`),
  nourri des branches registre + AIPD + sous-traitance + sécurité.
- **Incident** (« on a perdu / envoyé / exposé des données ») → réflexe
  immédiat `violations.md` : **point de départ et durée du délai de notification** — RGPD, art. 33.1.
  Traiter l'urgence avant la pédagogie.
  > Sortie sans texte reçu : « Point à vérifier — point de départ et durée
  > du délai de notification d'une violation à l'autorité de contrôle —
  > RGPD, art. 33.1 ».
- **Demande d'un administré ou d'un agent** (accès, effacement...) → `droits-personnes.md` (agent : §5.11, BASCULE du volet statutaire vers `drh-fpt`, disponibilité à indiquer) ; **délai de réponse et son point de départ** — RGPD, art. 12.3.
  > Sortie sans texte reçu : « Point à vérifier — délai de réponse à une
  > demande d'exercice de droits et son point de départ — RGPD, art. 12.3 ».
- **Contrôle ou courrier CNIL** → `relations-cnil.md` ; niveau de risque à
  situer.

---

## 5. Checklist du routeur

1. Données personnelles confirmées (ou hors champ signalé) ?
2. Finalité(s) explicitée(s) ?
3. Régime identifié — STOP RÉGIME affiché si frontière proche ?
4. Responsable de traitement et sous-traitants nommés ?
5. Base légale pressentie : source lue en session (RGPD, art. 6 ; socle §4) ?
6. Thèmes à vérifier (registre, information, AIPD, sécurité) listés comme points à vérifier ?
7. Risque coté et branches + livrable annoncés ?

