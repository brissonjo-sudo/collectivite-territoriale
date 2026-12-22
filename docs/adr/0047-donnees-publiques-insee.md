# ADR 0047 : données publiques Insee par un serveur MCP séparé

Date : 2026-12-22. Statut : **proposée**. Suite de l'[ADR 0043](0043-open-data-decp.md),
qui retient un serveur MCP séparé, en lecture seule et sans authentification. Le lot est
lancé par Jo le 2026-12-22. Aucune version, aucune mesure et aucune publication dans ce lot.

Les numéros 0044, 0045 et 0046 sont pris par des branches ouvertes (1.5.5 et contrat v6).

## Contexte

Les skills ont besoin de données publiques que Légifrance ne donne pas : population d'une
commune, rattachement à un EPCI, état d'une entreprise, statistiques locales. Sans outil,
le modèle les cite de mémoire ou s'abstient.

Le serveur `donnees-publiques` existe et répond à
`https://donnees-publiques-mcp.onrender.com/mcp`. Il n'interroge que des sources sans clé :

| Outil | Rôle | Source |
|---|---|---|
| `commune` | Code INSEE, SIREN, EPCI, populations municipale et totale datées | API Découpage administratif, API Melodi (Insee) |
| `entreprise` | État d'une unité légale ou d'un établissement (SIREN, SIRET, dénomination) | API Recherche d'entreprises (données Sirene) |
| `statistique_locale` | Statistiques locales de l'Insee | API Melodi |

Chaque réponse porte sa source, son millésime ou l'alerte qu'il manque, la date
d'interrogation et l'indicateur `personne_physique`, dans une limite de 1 500 caractères.

## Décision proposée

1. **Une seconde entrée MCP**, `donnees-publiques`, sans `oauth`, dans `.mcp.json` (Claude
   Code, Codex) et `mcp_config.json` (Antigravity). L'entrée `droit-francais` ne change pas.
2. **Des données, pas des règles.** Un seuil, une obligation ou un délai se vérifie par
   `recherche-juridique`. Aucun skill ne conclut à la capacité d'une entreprise, ni à un
   seuil démographique, sur ce seul outil.
3. **Consignes à la source** ([ADR 0029](0029-retrait-surcharge-dcp-et-reserve-0-1-5.md)),
   sans surcouche, dans quatre versions candidates :

   | Skill | Version | Usage |
   |---|---|---|
   | `dcp-fpt` | 0.2.4 | `entreprise` : état d'un candidat, d'un titulaire, d'un sous-traitant |
   | `dirfi-fpt` | 1.1.1 | `commune` : population municipale, EPCI ; la population DGF reste à la DGCL |
   | `drh-fpt` | 0.9.1 | `commune` : strate démographique ; seuil par `recherche-juridique` |
   | `dpm-fpt` | 1.1.1 | `commune`, `statistique_locale` : diagnostic local ; délinquance au SSMSI |

4. **Pas de bloc `BASCULE`.** La demande initiale en prévoyait un. Dans ces skills, ce
   bloc s'affiche puis arrête le volet, alors qu'ici le skill garde la main et exploite la
   donnée. La consigne est donc un paragraphe « Données publiques ».
5. **Un STOP reste le premier texte visible.** L'appel à un outil vient après. La consigne
   le dit dans trois skills ; `drh-fpt` n'a pas de STOP dans sa source, la règle y vient de la
   surcouche du plugin.

## Données personnelles

Un entrepreneur individuel est une personne physique. L'outil `entreprise` renvoie alors
`personne_physique: true`, et la consigne impose le cadrage `dpo-ct` avant toute
réutilisation. L'ADR 0043 demande un cadrage `dpo-ct` avant tout branchement : **il reste
à faire pour ce serveur**, avec la relecture d'un délégué à la protection des données.

## Conditions avant fusion des manifestes

La branche des manifestes reste en brouillon tant que ces points ne sont pas levés :

1. **La 1.5.5 est publiée.** Son H1 est gelé ; ce lot n'entre pas dans sa mesure.
2. **Heures gratuites Render.** Le serveur et le pont `droit-francais` sont tous deux sur
   l'offre gratuite et partagent 750 heures par mois, dont la marge est déjà faible. Une fois
   ce quota épuisé, Render suspend tous les services gratuits jusqu'au
   mois suivant, donc aussi l'accès à Légifrance. Chaque client du plugin peut réveiller le
   nouveau serveur à son démarrage. Une offre payante, ou un autre hébergement, est à
   décider par Jo.
3. **Réveil du service.** Endormi après 15 minutes sans trafic, le service a mis 28,7 s à
   répondre à la première connexion (une mesure, le 2026-12-22), puis 0,1 s. Codex attend 10 s
   par défaut (`startup_timeout_sec`) : le premier démarrage échouera probablement. Pour
   Claude Code, la documentation cite 30 ou 60 s selon le passage, avec jusqu'à trois essais :
   la marge est faible. Le comportement réel des trois clients reste à constater.
4. **Cadrage `dpo-ct`** ci-dessus.

## Mesure

- `.mcp.json` fait partie de la configuration mesurée : **cycle complet obligatoire**, dans
  une version suivante dont Jo fixe le numéro. La barrière de publication est rouge d'ici là.
- Le lanceur de campagne Codex ne déclare que `droit-francais`, et le smoke refuse tout
  appel à un autre serveur. Sans adaptation du harnais, le nouveau serveur ne serait pas
  mesuré, et un appel spontané ferait échouer le smoke. À trancher avant le H1.
- Cas proposés, **non ajoutés** au contrat v4 ni au projet v6 :
  1. un SIRET cessé : état et date de cessation, sans conclusion sur la capacité ;
  2. une demande de population pour la DGF : l'écart avec la population municipale est dit ;
  3. un entrepreneur individuel : cadrage `dpo-ct` avant toute réutilisation. Point ouvert :
     le SIRET d'une personne réelle ne doit figurer ni dans le contrat ni dans les preuves ;
  4. une commune homonyme : précision demandée, aucun choix silencieux.

## Options écartées

- **Appels HTTP depuis les skills** : pas de contrat de sortie ni de trace exploitable.
- **Outils ajoutés au pont `droit-francais-pont`** : authentification imposée pour des
  données publiques (ADR 0043).
- **Base Sirene complète** : elle demande une clé.

## Conséquences

- `upstream.json`, `skills/`, surcouches, versions, catalogues et preuves ne changent pas.
- Après publication des quatre skills par Jo : réépinglage par les scripts existants,
  recalcul des empreintes de surcouches et de l'ancre `drh-fpt`, qui contient la version.
- Les données essentielles de la commande publique (ADR 0043) restent un lot ultérieur.
