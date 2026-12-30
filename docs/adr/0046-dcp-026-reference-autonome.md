# ADR 0046 : référence autonome DCP 0.2.3 (DCP-026)

Date : 21 décembre 2026. Décision de Jo : « Oui, intègre dcp-fpt 0.2.3 et prépare le H1,
sans campagne ». La préparation du 28 novembre (`prep/1-5-5`) prévoyait déjà cet épinglage.
Statut : intégration locale ; campagne et smoke du plugin non exécutés.

Cette décision additive supersède la référence active DCP-025 de l'[ADR 0040](0040-dcp-025-reference-autonome.md).
Les décisions et preuves historiques restent conservées. Aucun résultat plugin antérieur ne
mesure les nouveaux octets. Le numéro 0045 est pris par la proposition du contrat v6.

## Motif

La campagne plugin 1.5.4 a laissé deux réserves de forme sur dcp-fpt : la 3e ligne du bloc
BASCULE dirfi-fpt contredisait l'analyse dirfi-fpt qui suit en co-activation, et la
justification d'une frontière produisait un lien vers un fichier du skill. DCP-fpt 0.2.3
(PR 27) les corrige. Seul `SKILL.md` change entre 0.2.2 et 0.2.3.

## Mesure et pin

DCP-fpt 0.2.3 a été mesuré au commit `a7e09d97b0005f4add558853331a35221d09584a` (tentative
`dcp-026-20261130-a`) : 28 RÉUSSITE, aucune DEMI-RÉUSSITE, aucun ÉCHEC ; seuil atteint.
Jo (non praticien) a donné son avis en chat le 1er décembre sur les 28 cas : 25 conformes et
trois réserves (cas-07, cas-15, cas-17). Les textes des réserves ont été proposés par Claude
et repris sans modification ; le choix s'appuie sur des retours d'autres modèles d'IA, qui ne
valent pas avis humain (champ `source` de l'avis public). Les preuves publiques sont
fusionnées dans DCP-fpt (PR 28) au commit `27a6fc61f92cbd9e0ff621a215be28804bbd4800`.

Le pin est le commit de preuve, comme pour les références précédentes : `27a6fc6`. Entre
le commit mesuré et lui, aucun fichier runtime ne change ; les 30 fichiers mesurés sont
égaux aux copies embarquées (`check_dcp_protocol` ; `SKILL.md`, 357 lignes).

## Référence DCP-026, même mécanisme fermé

La pièce `tests/evidence/2026-12-01-dcp-026/dcp-autonome.json` référence
`tests/runs/codex-web-v0.2.3-dcp-026-20261130-a`. Synthèse, avis daté, provenance et statut
sont copiés depuis les blobs Git publics, avec leurs empreintes. Le même gabarit a
reconstruit la pièce DCP-025 à l'octet avant de produire celle-ci. Les quatre empreintes de
sources du contrat (`eval_suite`, `mesure_locale`, cas de test, barème) sont identiques à
0.2.2. `dcp_reference.py` et `check_dcp_protocol.py` ne changent que la décision reconnue.
Aucune tolérance ni exclusion ajoutée.

DCP-025 et son pin `86d9896` sont refusés pour le candidat courant. Son contrat est conservé
dans `scripts/dcp-protocol-0025.json` ; sa batterie de mutations reste exercée sur son
runtime 0.2.2 exact, restauré depuis `main` (`474636e`).

Les champs `human_legal_validation` et `publication_ready` restent faux. L'avis de
Jo sur la mesure autonome ne vaut ni relecture des cas du plugin, ni validation du smoke, ni relecture
praticien.

## Conséquences

- L'entrée DCP passe de 355 à 357 lignes : les tests de lecture installée suivent. Le
  harnais externe devra être réarmé sur ce nombre avant le smoke.
- Réserves de Jo pour une version ultérieure de DCP-fpt : régime du paiement direct non
  signalé comme lacune (cas-07), refus du fractionnement non explicite (cas-15), point de
  départ du délai du référé contractuel simplifié (cas-17).
- Le nouveau H1 de la 1.5.5 est décrit par l'[ADR 0044](0044-mesure-1-5-5-reepinglage-retex.md).
