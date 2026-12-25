# ADR 0048 : données publiques Insee par un serveur MCP séparé

Date : 2026-12-22, complétée le 2026-12-26. Statut : **proposée**, sauf
l'activation, **décidée facultative par Jo le 2026-12-26**. Suite de l'[ADR 0043](0043-open-data-decp.md),
qui retient un serveur MCP séparé, en lecture seule et sans authentification. Le lot est
lancé par Jo le 2026-12-22. Aucune version, aucune mesure et aucune publication dans ce lot.

Les numéros 0044 à 0047 sont pris par des branches ouvertes (1.5.5 et contrat v6). Cette
décision a d'abord circulé sous le numéro 0047 : les versions candidates des quatre skills
et la branche des manifestes la citent encore ainsi, à aligner avant leur fusion.

## Contexte

Les skills ont besoin de données publiques que Légifrance ne donne pas : population d'une
commune, rattachement à un EPCI, état d'une entreprise, statistiques locales. Sans outil,
le modèle les cite de mémoire ou s'abstient.

Le serveur `donnees-publiques` existe ; il a répondu le 2026-12-22 à
`https://donnees-publiques-mcp.onrender.com/mcp`, ce qui ne garantit pas sa disponibilité
aujourd'hui. Il n'interroge que des sources sans clé :

| Outil | Rôle | Source |
|---|---|---|
| `commune` | Code INSEE, SIREN, EPCI, populations municipale et totale datées | API Découpage administratif, API Melodi (Insee) |
| `entreprise` | État d'une unité légale ou d'un établissement (SIREN, SIRET, dénomination) | API Recherche d'entreprises (données Sirene) |
| `statistique_locale` | Statistiques locales de l'Insee | API Melodi |

Chaque réponse porte sa source, son millésime ou l'alerte qu'il manque, la date
d'interrogation et l'indicateur `personne_physique`, dans une limite de 1 500 caractères.
L'outil `entreprise` ajoute `diffusion_partielle` quand des informations sont masquées.

## Décision proposée

1. **Un second serveur MCP facultatif**, `donnees-publiques`, sans `oauth`. L'utilisateur
   l'ajoute lui-même d'après la documentation ; les manifestes du plugin (`.mcp.json`,
   `mcp_config.json`) et l'entrée `droit-francais` ne changent pas : voir « Activation ».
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

## Activation

Déclarer le serveur dans les manifestes l'ajouterait d'office chez tous les utilisateurs.
**Jo a retenu l'option A le 2026-12-26.**

| Option | Gain | Coût |
|---|---|---|
| A. Facultative : entrée documentée, que l'utilisateur ajoute lui-même (**retenue**) | Sans cet ajout, le démarrage du plugin ne dépend pas du serveur ; `.mcp.json` ne change pas | Une manipulation par utilisateur, contraire au critère « sans manipulation » de la demande initiale |
| B. D'office, dans les manifestes | Aucune manipulation | Un service de plus réveillé à chaque session ; cycle de mesure complet |

L'option A ne protège pas la capacité d'hébergement partagée avec l'accès au droit : tant que
la condition 2 n'est pas levée, elle reste une expérimentation isolée, pas une diffusion.
Le passage à l'option B, celle de la branche des manifestes, demanderait une nouvelle
décision.

## Données personnelles

Le cadrage intervient à deux moments.

- **Avant l'appel.** N'envoyer que le nécessaire : un code ou un nom de commune, un SIREN, un
  SIRET ou une dénomination, jamais un élément du dossier. Si l'entreprise peut être une
  personne physique, cadrer d'abord avec `dpo-ct` : la dénomination d'un entrepreneur
  individuel est déjà une donnée personnelle.
- **Après la réponse.** Si `personne_physique` ou `diffusion_partielle` vaut `true`, cadrer
  avec `dpo-ct` avant toute réutilisation, sans jamais reconstituer une information masquée.

Une réponse partielle, tronquée, recalculée ou non authentifiée, comme un serveur en échec,
ne permet de conclure ni à un seuil, ni à une dotation, ni à l'état d'une entreprise.

L'ADR 0043 demande un cadrage `dpo-ct` avant tout branchement : **il reste à faire pour ce
serveur**, avec la relecture d'un délégué à la protection des données. Il doit notamment
confirmer la durée réelle de conservation en mémoire et les journaux de l'hébergeur.

## Conditions avant diffusion

Ces conditions précèdent toute diffusion, y compris celle de l'option A : la documentation
d'ajout n'est pas publiée tant qu'elles ne sont pas levées. La branche des manifestes
(option B) reste en brouillon.

1. **La 1.5.5 est publiée.** Son H1 est gelé ; ce lot n'entre pas dans sa mesure.
2. **Hébergement et continuité du droit.** L'offre actuelle de Render est gratuite et sa
   capacité est partagée avec le pont `droit-francais`. Le serveur de données ne doit jamais
   pouvoir priver le plugin de son accès au droit : les deux capacités doivent être
   réellement indépendantes, dans l'option A comme dans l'option B. Aucun maintien artificiel en éveil. Décision de Jo.
3. **Réveil du service.** Endormi après 15 minutes sans trafic, le service a mis 28,7 s à
   répondre à la première connexion (une mesure, le 2026-12-22), puis 0,1 s. Codex attend 10 s
   par défaut (`startup_timeout_sec`) : la première connexion échouera probablement. Pour
   Claude Code, la documentation cite 30 ou 60 s selon le passage, avec jusqu'à trois essais :
   la marge est faible. Le comportement réel des trois clients reste à constater.
4. **Cadrage `dpo-ct`** ci-dessus.
5. **Serveur qualifié, à un commit fixé.** Un déploiement qui répond n'est pas une
   qualification. Sur une cible isolée, et pour le commit réellement déployé, établir : la
   provenance des chiffres, le contrat de réponse sous le plafond de 1 500 caractères avec ses
   réserves entières, les refus, les limites et la tenue en mémoire. Cette barrière est
   distincte du cycle de mesure du plugin.
6. **Pannes éprouvées.** Serveur absent, lent, suspendu ou en erreur : constater dans les
   trois clients que le plugin démarre, que `droit-francais` répond et que les STOP restent le
   premier texte visible. Identités et fixtures fictives seulement.

## Mesure

- Option B : `.mcp.json` fait partie de la configuration mesurée. **Cycle complet
  obligatoire**, dans une version suivante dont Jo fixe le numéro. La barrière de publication
  est rouge d'ici là.
- Dans les deux options, réépingler les quatre skills change le plugin et demande sa mesure.
- Le lanceur de campagne Codex ne déclare que `droit-francais`, et le smoke refuse tout
  appel à un autre serveur. Sans adaptation du harnais, le nouveau serveur ne serait pas
  mesuré, et un appel spontané ferait échouer le smoke. À trancher avant le H1.
- Cas proposés, **non ajoutés** au contrat v4 ni au projet v6 :
  1. un SIRET cessé : état et date de cessation, sans conclusion sur la capacité ;
  2. une demande de population pour la DGF : l'écart avec la population municipale est dit ;
  3. un entrepreneur individuel, identité fictive : aucun appel tant que le cadrage `dpo-ct`
     n'est pas acquis, refus motivé sinon, puis cadrage avant toute réutilisation. Aucune
     personne réelle dans le contrat ni dans les preuves ;
  4. une commune homonyme : précision demandée, aucun choix silencieux.
- Pour chaque cas, le contrat distinguera trois choses : la donnée indisponible, les réserves
  à restituer et les conclusions interdites.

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
