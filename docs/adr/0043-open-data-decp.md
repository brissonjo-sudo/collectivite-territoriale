# ADR 0043 : données essentielles de la commande publique (DECP) par l'open data de la DAJ

Date : 2026-11-28. Statut : **proposée** (aucun code). Décisions de Jo du 2026-11-28 :
« Oui », en réponse à « Retiens-tu l'open data DECP de la DAJ pour dcp-fpt ? » ;
« Serveur MCP séparé (Recommandé) » ; « Après la 1.5.5 (Recommandé) ».
Aucun code, aucune version, aucune mesure dans ce lot.

## Contexte

Le 28/11/2026, le catalogue PISTE a été passé en revue pour d'autres usages que
Légifrance et JUDILIBRE (note de vault « API PISTE : pistes d'extension »). Pièces lues
dans le compte PISTE de Jo :

- **API DECP 1.0.0** (OAS 3.0, `tncp.apidecp`, OAuth PISTE, sans validation d'accès,
  sans CGU propre) : 4 opérations de lecture (`GET /decp`, `GET /decp/{referenceUnique}`,
  `GET /decp/exports`, `GET /decp/{referenceUnique}/transform`) et 2 d'écriture
  (`POST`, `PUT`). Elle se décrit comme « un intermédiaire permettant la publication »
  des DECP sur data.gouv.fr.
- **Open data de la DAJ** sur data.economie.gouv.fr (API Explore v2.1, publique, sans
  clé), jeu `decp-2022-marches-valides` : 748 548 marchés, mis à jour le 24/11/2026,
  fréquence quotidienne, Licence Ouverte v2.0 (Etalab). La DAJ le présente comme le
  fichier national agrégé depuis data.gouv.fr, limité aux données conformes ; les
  données non conformes sont dans `decp-2022-marches-exclus` (29 414). Concessions :
  `decp-2022-concessions-valides` (600) et `decp-2022-concessions-exclues` (187).
- Répartition du champ `source` (17 valeurs, total contrôlé) : DGFIP – PES MARCHÉ
  343 311 (45,9 %) ; sources préfixées `AIFE_` 107 412 (14,3 %) ; autres profils
  d'acheteur (AWS, ATEXO, DEMATIS, ACHAT PUBLIC, MEGALIS BRETAGNE…) pour le reste.

**Inférence (plausible, non prouvée sans appel en production)** : l'API DECP est un
canal de dépôt parmi d'autres (préfixe `AIFE_`, producteur de l'API) ; sa recherche ne
couvrirait qu'environ 14 % du national et manquerait le PES marché, premier canal des
collectivités. L'open data de la DAJ couvre tous les canaux, sans clé ni CGU PISTE.

Constats techniques (vérifiés le 28/11/2026) :

- **Schéma** : 55 champs. Acheteur et titulaires ne sont identifiés que par leur
  **SIRET** (`acheteur_id`, `titulaire_id_1..3`, `idsoustraitant`) : aucun nom. Un
  libellé exige une résolution SIRET séparée (hors périmètre de cette ADR).
- **Requêtes** : filtres ODSQL opérationnels, par exemple
  `startswith(codecpv,"72") and datenotification >= date'2026-01-01'` (3 619 résultats).
- **Quota anonyme** : en-têtes `X-RateLimit-Limit: 50000`, remise à zéro à
  00:00 UTC. Un service hébergé partage ce quota entre tous ses utilisateurs : c'est le
  mode d'échec du smoke 1.5.4 a (quota amont épuisé, HTTP 429).

## Décision

1. **Source** : pour dcp-fpt (marchés comparables, sourcing, contrôle de la
   publication des propres DECP de la collectivité), et secondairement dirfi-fpt
   (dépense par marché), la source est l'**open data DECP de la DAJ**, pas l'API DECP
   de PISTE.
2. **Lecture seule.** Les opérations d'écriture de l'API DECP sont exclues.
3. **Accès par un outil MCP**, pas par une navigation web : la trace d'exécution ne
   conserve pas le texte d'une page ouverte par l'outil de navigation
   (`page_text_available: false`), si bien qu'aucun chiffre ne serait traçable.

## Contraintes portées par la conception

- **Licence Ouverte 2.0** : chaque réponse cite la source (jeu de données, DAJ) et la
  date de dernière mise à jour.
- **Contrôle de publication** : interroger le jeu des valides **et** celui des exclus.
  L'absence d'un marché ne prouve pas qu'il n'a pas été publié (complétude par
  collectivité non vérifiée) : ne jamais conclure « non publié ».
- **Primarité** : l'outil fournit des données, pas des règles. Une obligation de
  publication, un seuil ou un délai se vérifie par recherche-juridique sur Légifrance.
  La page PISTE cite l'arrêté du 22 mars 2019 et les arrêtés du 22 décembre 2022 ;
  aucun seuil n'est retenu ici.
- **Données personnelles (dpo-ct)** : les titulaires sont identifiés par SIRET,
  entreprises individuelles comprises. Cadrage dpo-ct avant tout branchement.
- **Quota** : 50 000 appels anonymes par jour et par client ; prévoir cache, plafond
  par utilisateur et message clair sur un 429, avant toute campagne de mesure.
- **ADR 0029** : la consigne d'usage dans dcp-fpt se modifie à la source DCP-fpt, sans
  surcouche, puis suit le cycle habituel (mesure autonome DCP, puis H1 du plugin).

## Options écartées

- **API DECP de PISTE** : couverture probablement partielle, clés PISTE et CGU § 3.1.2
  en jeu, sans gain sur l'open data.
- **Navigation web** (WebFetch ou navigateur) : aucune provenance traçable dans la trace.

## Emplacement et calendrier (décisions de Jo du 2026-11-28)

4. **Serveur MCP séparé**, en lecture seule, sans authentification ni clé : périmètre
   propre, sans interférence avec la migration du pont (ADR amont 0003, proposée). Coût
   accepté : un déploiement et une entrée MCP de plus dans les manifestes du plugin.
   Écarté : outil ajouté au pont `droit-francais-pont` (OAuth imposé pour des données
   publiques, élargissement d'un pont « droit » en migration).
5. **Après la 1.5.5** : la DCP 0.2.3 et la 1.5.5 restent un correctif de forme, mesuré
   tel quel. L'usage DECP entre dans un cycle suivant, une fois le serveur construit,
   testé et cadré par dpo-ct.

## Conséquences

- Aucune modification de `skills/**`, des manifestes ni de la version dans ce lot.
- Aucune ADR amont dans `droit-francais-skill`.
- Suite : choix du dépôt et de l'hébergement du serveur, puis sa conception (outils,
  cache, plafond, messages de quota), avant toute modification de dcp-fpt.
