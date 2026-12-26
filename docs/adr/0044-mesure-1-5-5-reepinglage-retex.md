# ADR 0044 : mesure 1.5.5 sous contrat v4, réépinglage de sept skills amont

Date : 2026-12-07. Décisions de Jo du 2026-12-07 : « 1.5.5 (Recommandé) », « Garder v4
(Recommandé) » et « Oui, CLI 1.5.0 (Recommandé) ». Compléments du 2026-12-21 : dpm-fpt 1.1.0
(« Joindre à la 1.5.5 »), correctif de provenance et dcp-fpt 0.2.3. Complément du 2026-12-22 :
maintien de dpo-ct 0.2.4 avec réserve. Complément du 2026-12-24 : dpo-ct 0.2.9 par exception,
à la place de la 0.2.4. Complément du 2026-12-26 : dpo-ct 0.2.11 par exception, à la place
de la 0.2.9. Préparation H1 ; aucun modèle, aucune campagne, aucun
smoke ni aucune preuve dans ce lot.

## Contexte

La 1.5.4 est qualifiée et publiée (étiquette `v1.5.4`, mesure liée
`30617203c9514736af680dc97c79de53d4a6df4c`, preuve `tests/evidence/release-1.5.4.json`).
La PR 52 (`claude/retex-usage-skills-amont`) réépingle sept skills. Cinq sont pris sur leurs
versions amont du 2026-12-07 : quatre sont issues d'une revue de sept semaines d'usage par une direction
des ressources humaines ; dirfi-fpt 1.1.0 (atténuations de charges de personnel, frontières
mixtes avec drh-fpt) est ajouté par `14e899b`. dpm-fpt 1.1.0 (fiche protoxyde d'azote,
correction sur les dépôts sauvages) est ajouté le 2026-12-21, puis dcp-fpt 0.2.3 ([ADR 0046](0046-dcp-026-reference-autonome.md)).

| Skill | Avant | Après | Commit amont |
|---|---|---|---|
| drh-fpt | 0.8.0 | 0.9.0 | `12661f0` |
| dpo-ct | 0.2.3 | 0.2.11 | `aee628c` |
| dsi-fpt | 0.2.2 | 0.3.0 | `739dc13` |
| dirfi-fpt | 1.0.7 | 1.1.0 | `3cd5921` |
| recherche-juridique | 3.7.0 | 3.7.1 | `7c8856a` |
| dpm-fpt | 1.0.7 | 1.1.0 | `f3150ee` |
| dcp-fpt | 0.2.2 | 0.2.3 | `27a6fc6` |

Les copies sont synchronisées (`upstream.json`, `skills/`,
empreintes des surcouches rechaînées). Trois surcouches sont modifiées : les deux de dpm-fpt
(la nouvelle fiche entre dans l'inventaire local, et la description suit l'amont) et celle
de recherche-juridique (provenance, décision i). Les manifestes étaient restés en 1.5.4 : la preuve publiée ne correspond plus au
runtime (`test_preuve_courante_correspond_au_runtime`) et la barrière de release échoue.

## Décisions de Jo (2026-12-07)

- a. Numéro de version : « 1.5.5 (Recommandé) ».
- b. Contrat de cas : « Garder v4 (Recommandé) ».
- c. CLI de campagne : « Oui, CLI 1.5.0 (Recommandé) ».
- d. Décision du 7 décembre 2026 : inclure dirfi-fpt 1.1.0 dans la 1.5.5 (`14e899b`).
- e. Budget : « Il faut que ça rentre dans une session 5h de chatgpt pour le budget ».
- f. Périmètre de la fenêtre : « Campagne seule (Recommandé) ».
- g. Débordement : « Abandon + fenêtre fraîche (Recommandé) ».

## Complément de Jo (2026-12-21)

- h. « Joindre à la 1.5.5 » : dpm-fpt 1.1.0 rejoint le candidat. Le gel du premier H1
  (`f141879`), jamais mesuré, est levé pour constituer un nouveau H1 sur la même branche.
  Contrat v4, CLI, règle de budget et version restent ceux des décisions a à g.
- i. « Oui, reporte le correctif et prépare le nouveau H1, sans campagne » : le correctif de
  provenance de recherche-juridique, préparé le 2026-11-28 pour la 1.5.5 (`d833b7d`, branche
  `prep/1-5-5`) et absent des H1 précédents, entre dans le candidat. « Texte récupéré » est
  réservé au libellé reçu du MCP juridique ; une page web se dit « page officielle
  consultée (site) ». Le gel du deuxième H1 (`5fa9e03`), jamais mesuré, est levé. Contrat v4,
  CLI, règle de budget et version sont inchangés.
- j. « Oui, intègre dcp-fpt 0.2.3 et prépare le H1, sans campagne » : dcp-fpt 0.2.3, prévu
  par la préparation du 2026-11-28, entre dans le candidat avec sa référence autonome
  DCP-026. Le troisième H1 (`a12c1ec`), jamais mesuré, est levé.

## Complément de Jo (2026-12-22)

- k. « Oui » à la proposition d'un dernier H1, sans campagne : dpo-ct reste en 0.2.4, avec la
  réserve décrite dans les conséquences, et la nature de l'avis sur DCP-026 est précisée
  ([ADR 0046](0046-dcp-026-reference-autonome.md)). Aucun fichier de skill ne change. Le
  quatrième H1 (`253168e`), jamais mesuré, est levé.

## Complément de Jo (2026-12-24)

- l. « oui, fais les deux retouches et mets la 0.2.9 dans la 1.5.5 » : dpo-ct passe de 0.2.4 à
  0.2.9. Cette décision remplace la décision k pour dpo-ct. Le H1 `7e070ac`
  ([ADR 0047](0047-mesure-1-5-5-cli-0179-gpt-6-2-sol.md)), jamais mesuré, est levé. Contrat v4, CLI,
  modèle, règle de budget et version sont inchangés. Aucune campagne n'est autorisée par cette
  décision.

## Complément de Jo (2026-12-26)

- m. « Prendre la 0.2.11, par exception » : dpo-ct passe de 0.2.9 à 0.2.11. Cette décision remplace la
  décision l pour dpo-ct et a été prise au vu de l'échec du second essai amont. Le H1 `597e282`, jamais
  mesuré, est levé ; le H1 qui le remplace est la tête de la PR 52, notée dans la fiche de lancement du harnais. Contrat
  v4, CLI, modèle, règle de budget et version sont inchangés. Ni campagne, ni smoke, ni publication, ni
  installation ne sont autorisés par cette décision.

## Décision

1. **Version.** Le candidat est la 1.5.5 : version corrective, comme la 1.5.3 qui embarquait
   drh-fpt 0.8.0. Les trois manifestes (`.claude-plugin/plugin.json`,
   `.codex-plugin/plugin.json`, `plugin.json`) passent en 1.5.5 ; les catalogues restent sur
   la 1.5.4 publiée. Aucun changement de `.mcp.json` ni de `mcp_config.json`.
2. La 1.5.5 est mesurée avec le **contrat de cycle v4 à l'identique**
   (`scripts/cas-plugin-cycle-v4.json`, empreinte
   `be70f64b4650a72c15a33e477c81f84c61c602ceb22ad23cc1783c3412888f24`, mêmes 18 cas) et
   la **même CLI figée** que les versions 1.5.0 à 1.5.4 (`CAMPAIGN_150_CLI`,
   `codex-cli 0.164.0-alpha.11.1`). La série reste comparable aux cycles 1.4.0 à 1.5.4.
3. Le mécanisme des [ADR 0031](0031-mesure-1-5-0-contrat-v4.md),
   [0034](0034-mesure-1-5-1-contrat-v4.md), [0036](0036-mesure-1-5-2-contrat-v4.md),
   [0039](0039-mesure-1-5-3-contrat-v4.md) et [0042](0042-mesure-1-5-4-pont-mcp.md) est
   réutilisé tel quel ; seule une entrée de version est ajoutée :

| Version | Commit lié | Transition | CLI |
|---|---|---|---|
| 1.5.5 | `MEASUREMENT_155_V4` (`None` en H1) | `toolchain-transition-0044.json` | `CAMPAIGN_150_CLI` |

   - `scripts/cli_toolchains.py` : constantes `MEASUREMENT_155_V4`,
     `TRANSITION_155_V4`, `MIGRATION_155_V4`, `ADR_155_V4`, entrée `1.5.5` de
     `v4_measurements()` ; la 1.5.5 rejoint `SMOKE_FOLLOWS_MEASUREMENT`.
   - `scripts/measurement-cli.json` : `prepared_cycles["1.5.5-v4"]`, non lié.
   - `scripts/toolchain-transition-0044.json` : préparé non fermé.
4. **Aucun assouplissement.** Les entrées, preuves et transitions antérieures ne changent
   pas. La preuve 1.5.4 n'est pas réutilisée. Le commit mesuré de la 1.5.4
   (`30617203c9514736af680dc97c79de53d4a6df4c`) est refusé comme H1 de la 1.5.5, comme tout
   commit déjà lié à une autre mesure.

## Conséquences

- **Cycle complet obligatoire.** Le runtime change (sept skills) : les mesures de la 1.5.4
  ne couvrent pas ce candidat. Campagne 18 cas (contrat v4), relecture, H2, smoke, H3.
- **Barrière de release rouge jusqu'au H3.** Aucune preuve `release-1.5.5.json` n'existe ;
  `test_barriere_de_release_comportementale` reste en échec tant qu'elle n'est pas
  assemblée sur le H1 mesuré.
- **Six cas de la PR 52 non couverts.** Six contrôles de comportement dans le plugin
  installé sont demandés (cinq par la seconde relecture amont, le sixième avec
  dirfi-fpt 1.1.0) :
  1. DSI : demande technique générale sur les objets connectés, sans surveillance ;
  2. DSI : attribution indirecte d'un appareil à une personne, STOP puis bascule ;
  3. DSI : demande mixte, STOP en premier ;
  4. DPO : réunion enregistrée, captation par un agent et réutilisation par la
     collectivité, activation réelle de `dpo-ct` ;
  5. DRH : note aux agents sur les enregistrements, renvois effectifs vers `dpo-ct`,
     `dsi-fpt` et `recherche-juridique` ;
  6. Finances / RH : analyse d'une baisse des remboursements sur rémunérations ; dirfi-fpt garde l'analyse budgétaire et le circuit comptable, bascule vers drh-fpt pour les dossiers, sans règle statutaire côté finances.

  Ils ne figurent pas dans le contrat v4 conservé. Les tests de copies et de
  synchronisation ne les couvrent pas : ils vérifient des octets, pas un comportement. Leur
  ajout exige un nouveau contrat de cycle (nouveau fichier, nouvelle empreinte, invariants
  fixés à l'avance, budget de 48 sessions au lieu de 36), avec sa propre ADR. Comme pour le
  19e cas reporté par l'[ADR 0041](0041-mesure-1-5-3-h1-groupe.md), ce contrat ne
  s'appellera pas « v5 ».
- **Comportements de dpm-fpt 1.1.0 non couverts.** Le protoxyde d'azote et les dépôts
  sauvages ne figurent pas dans le contrat v4. Ils n'ont été mesurés qu'en amont, sur un
  partiel non comparable aux campagnes complètes.
- **Réserve sur dpo-ct 0.2.11** (décision m). La version n'est pas qualifiée dans son dépôt. Son lot
  d'entrée, joué au skill seul, échoue : 7 essais sur 29 à faute grave, dont 6 relevés par les deux
  correcteurs ; les lots suivants n'ont pas été joués (`tests/comportement/resultats-aee628c-lot1.md`
  de DPO-CT). Les trois corrections s'appliquent sur les cas qui les ont inspirées ; aucun progrès
  d'ensemble n'est démontré, et le total ne se compare pas à celui de la 0.2.9, noté sur d'autres cas.
  La 0.2.11 n'a **jamais été essayée dans le plugin** : les 0 et 28 essais sur 30 ci-dessous valent pour
  la 0.2.9 et la 1.5.4. Correcteurs issus de modèles d'IA. La contre-relecture de Codex est défavorable
  à l'installation et à une exception ; Jo a retenu l'exception après en avoir été informé. Une
  relecture par un DPO humain est exigée avant installation. La ligne `statut:` de l'entrée, laissée
  telle que mesurée, dit encore « non mesurée » et ne cite que l'exception du 24 décembre.
- **Réserve antérieure, sur dpo-ct 0.2.9** (décision l, remplacée par la précédente). La version n'est pas qualifiée dans son dépôt : le
  seuil de ses 45 essais exigés est manqué (une faute grave, un cas fautif deux fois) et l'auteur
  l'a retenue par exception, étendue ensuite à quatre essais à faute grave sur trente au skill
  seul. Placée dans une copie du plugin 1.5.4, sans le connecteur Légifrance, elle donne 0 essai à
  faute grave sur 30 (1 en décompte brut), contre 28 pour la 1.5.4 ; attentes traitées 63 %
  contre 87 %. L'écart entre 0 et 4 n'est pas démontré, et les lectures les plus strictes
  porteraient le premier à 21. Correcteurs issus de modèles d'IA ; aucune relecture par un DPO
  humain. Deux retouches de forme (ligne `statut:` et une ligne vide), faites après ces mesures
  pour respecter les limites de lecture du harnais, ne sont pas mesurées. Le contrat v4 ne teste
  pas ces cas : des témoins DPO ciblés, hors score, sont recommandés après la campagne.
- **Réserve antérieure, sur dpo-ct 0.2.4** (remplacée par la précédente). Cette version n'est pas qualifiée dans son propre dépôt :
  4 cas réussis sur 12 en lecture stricte, 7 sur 12 en lecture souple
  (`docs/review-2026-12-10.md` de DPO-CT). La note amont de la 0.2.6 exige la relecture d'un
  DPO humain, corrections des versions 0.2.4 à 0.2.6 comprises, et sa réserve du 2026-12-12
  rapporte la recommandation de garder 0.2.3 d'ici là. Aucune trace de cette relecture n'a
  été trouvée. Jo maintient 0.2.4 en connaissance de cause ; les versions 0.2.5 à 0.2.7 ne
  sont pas embarquées. La campagne du plugin ne remplace pas la relecture du DPO.

## Règle de budget

La campagne passe par Codex (`CAMPAIGN_150_CLI`), donc sur le forfait ChatGPT, dont l'usage
est limité par fenêtres de 5 h (décisions e à g).

1. **Périmètre.** Les 36 sessions de la campagne (18 réponses, 18 relectures) tiennent dans
   une seule fenêtre de 5 h. Le smoke (2 sessions) vient après l'avis de Jo et le H2. Il
   n'est pas soumis à cette fenêtre.
2. **Départ.** La campagne démarre dans une fenêtre fraîche, sessions en séquence, comme
   le fait le harnais. La garde `usage_window` du pré-vol
   ([ADR 0032](0032-relecture-attestee-et-statuts-definis.md)) doit être acceptée avant
   le premier rôle.
3. **Débordement.** Si le quota s'épuise en cours de campagne (HTTP 429 ou garde
   `usage_window` refusée), la tentative est abandonnée **sans mesure partielle**. Une
   nouvelle tentative complète (b, c…) est relancée sur le même H1, dans une fenêtre neuve,
   comme les tentatives a, b et c de la 1.5.3. Aucune session d'une tentative abandonnée
   n'est reprise dans une autre.

Repères mesurés sur la 1.5.4 (`tests/evidence/mesure-courante/`) :

| Étape | Sessions | Durée réelle | Jetons d'entrée (dont en cache) | Jetons de sortie |
|---|---|---|---|---|
| Campagne `campagne-l154-a` | 36, en séquence | 57 min (27/11, de 20 h 31 à 21 h 28 UTC) | 35,1 M (32,8 M) | ≈ 0,1 M |
| Smoke `smoke-l154-b` | 2 | 3,3 min | 0,66 M (0,56 M) | ≈ 5 k |

Estimation pour la 1.5.5 :
- Le runtime grossit de 8,3 % en octets dans `skills/` (7,7 % avant l'ajout de dpm-fpt).
  drh-fpt progresse de 55 %, surtout dans des références chargées à la demande.
- Il faut compter 1 h à 1 h 15 de campagne, pour 37 à 42 M jetons d'entrée, en très grande
  majorité en cache.
- En durée, la marge reste d'au moins 3 h 30 dans la fenêtre.
- En quota, le plafond du forfait n'est pas lisible depuis le dépôt. Le seul repère est que
  la campagne 1.5.4 est passée en une seule tentative.

## Tests

`tests/test_transition_155_v4.py` calque la contre-épreuve 1.5.4. Tous les commits déjà
liés, y compris ceux de la 1.5.3 et de la 1.5.4, sont refusés comme H1, et un test dédié
vise le commit mesuré de la 1.5.4. `tests/test_cli_toolchains.py` simule la
liaison de la version courante du plugin. `test_preuve_courante_correspond_au_runtime`
repasse par sa branche « non mesuré » : version 1.5.5 sans preuve, descriptions « non
mesuré, non qualifié », version publiée 1.5.4 différente, runtime différent du plugin
installé.

## Points ouverts pour Jo

- **Budget** : campagne 18 cas (36 sessions) et smoke (2 sessions), à autoriser après
  pré-vol, selon la règle de budget ci-dessus (une fenêtre de 5 h pour la campagne).
- **Serveur MCP** : relever le commit déployé du pont dans l'autorisation et geler les
  fusions pendant la mesure.
- **Clés PISTE du compte de mesure** : quota à vérifier avant la campagne (le smoke
  `smoke-l154-a` avait échoué sur un HTTP 429).
- **Harnais externe** : l'entrée DCP compte désormais 357 lignes (355 en 0.2.2) ; le
  réarmer avant le smoke.
- **Relecture de dpo-ct par un DPO humain** : à organiser avant toute installation de
  la 0.2.11 (réserve ci-dessus).
- **Six cas de la PR 52** : décider s'ils font l'objet d'un nouveau contrat de cycle, dans
  une ADR dédiée, pour un cycle ultérieur.
- **Poussée, fusion et publication** restent des décisions de Jo.
