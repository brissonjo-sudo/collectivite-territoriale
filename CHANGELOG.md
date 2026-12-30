# Historique des versions

## 1.5.5 : candidat non mesuré, non qualifié

Patch : réépinglage de sept skills amont (PR 52) : quatre issus d'une revue de sept
semaines d'usage par une direction des ressources humaines, plus dirfi-fpt 1.1.0
(décision de Jo du 7 décembre 2026), dpm-fpt 1.1.0 et dcp-fpt 0.2.3 (décisions de Jo du 21 décembre 2026). Les trois manifestes passent en 1.5.5 ; les
catalogues restent sur la 1.5.4 publiée. Serveur MCP inchangé.

| Skill | Avant | Après | Commit amont |
|---|---|---|---|
| drh-fpt | 0.8.0 | 0.9.0 | `12661f0` |
| dpo-ct | 0.2.3 | 0.2.11 | `aee628c` |
| dsi-fpt | 0.2.2 | 0.3.0 | `739dc13` |
| dirfi-fpt | 1.0.7 | 1.1.0 | `3cd5921` |
| recherche-juridique | 3.7.0 | 3.7.1 | `7c8856a` |
| dpm-fpt | 1.0.7 | 1.1.0 | `f3150ee` |
| dcp-fpt | 0.2.2 | 0.2.3 | `27a6fc6` |

- `dpm-fpt` 1.1.0 : fiche `objets/protoxyde-azote.md`, et correction d'une erreur sur les
  dépôts sauvages (la police municipale peut les constater, article R. 15-33-29-3 du code
  de procédure pénale). La nouvelle fiche entre dans l'inventaire de la surcouche. La
  description remplacée ajoute « protoxyde d'azote » et raccourcit « sur une source
  officielle avant conclusion » en « à la source officielle », comme en amont ; elle reste
  au-delà de 1 024 caractères (1 662, contre 1 663 auparavant).
- Surcouche `recherche-juridique` (provenance), correctif décidé le 28 novembre 2026 et
  reporté le 21 décembre : « texte récupéré » ou « lu dans cette session » est réservé au
  libellé reçu du MCP juridique. Une page web, même officielle, se dit « page officielle
  consultée (site) », avec le seul passage exact utilisé entre guillemets : la trace ne
  conserve pas le texte des pages (cas `plugin-prime-depart-retraite`, jugé conforme en 1.5.3
  et 1.5.4 après levée par Jo de points `non_verifiable` ; en 1.5.4, avec un commentaire sur
  l'affirmation fausse « texte récupéré »).
- `dcp-fpt` 0.2.3 (ADR 0046) : la 3e ligne de la BASCULE dirfi-fpt devient « Ce volet est
  renvoyé à dirfi-fpt ; DCP ne le détaille ni ne le traite » et une frontière se cite
  « dcp-fpt, §5.5 », sans lien ni chemin. Nouvelle référence autonome DCP-026 (28/28 à
  `a7e09d9`, avis de Jo avec trois réserves) ; aucune mesure plugin transférée.
- `dpo-ct` 0.2.11 remplace la 0.2.9, qui avait remplacé la 0.2.4 (décisions de Jo des 24 et 26 décembre
  2026, ADR 0044, décisions l et m) : version **non qualifiée** dans son dépôt amont, retenue **par
  exception**. Porte d'entrée non passée au skill seul : 7 essais sur 29 à faute grave, sans progrès
  d'ensemble démontré sur la 0.2.10. Elle corrige trois défauts : exception à l'obligation d'informer,
  responsable de traitement désigné d'après les faits, cas d'exception donné avec sa condition. **Jamais
  essayée dans le plugin** ; les mesures de la 0.2.9 ne valent pas pour elle. Relecture par un DPO humain
  exigée avant installation. Les H1 `7e070ac` puis `597e282` sont levés sans avoir été mesurés.
- Les H1 précédents (`f141879`, `5fa9e03`, `a12c1ec` puis `253168e`) sont levés sans avoir été
  mesurés.
- Protocole de mesure changé le 22 décembre 2026 (ADR 0047, qui remplace sur ces points
  l'ADR 0044) : CLI Codex stable `codex-cli 0.179.0` (`CAMPAIGN_155_CLI`) et modèle
  gpt-6.2-sol, effort `high` ; les versions antérieures restent vérifiées avec gpt-6.1-sol
  (`measurement_model`). Sans `--model`, les lanceurs du dépôt prennent le modèle de la
  version courante. La 1.5.5 n'est plus comparable aux cycles 1.4.0 à 1.5.4 ; le harnais
  externe est réécrit, la consommation de gpt-6.2-sol est inconnue et la compatibilité des
  événements JSON de la 0.179.0 n'est pas prouvée sans session réelle. La mesure Claude
  est reportée à un lot séparé.
- Mesure 1.5.5 : bac à sable Windows `elevated`, sur un autre poste. Le passage à `unelevated`,
  préparé faute de droits d'administrateur sur le premier poste, est abandonné sans avoir servi à
  une mesure : les skills y étaient refusés ou altérés à la lecture. Essai sans modèle concluant ;
  lecture hors du dossier de travail toujours possible (ADR 0047, amendement du 26 décembre 2026).
- Lecture des événements de la CLI 0.179.0 : les éléments `tool_call` `exec` et `wait` du mode
  « code » sont admis, tout autre outil reste refusé (ADR 0047, amendement).
- Contrôle des lectures resserré après contre-relecture : une entrée `SKILL.md` doit être lue seule
  dans son `exec`, dont la sortie est plafonnée sans trace ; `wait` sans `exec`, secondes fins et
  lecture finie après la réponse sont refusés ; une page web non officielle ouverte par référence
  l'est aussi. Le contrôle vaut pour les 18 cas de la campagne. Consignes de la campagne et du
  smoke complétées (ADR 0047, amendement).
- Contrôles de trace resserrés après la contre-relecture de `8435bd4` (ADR 0047, amendement du
  26 décembre 2026) : la réponse finale doit être un message terminé, commencé après la dernière
  lecture d'entrée et la dernière source consultée (MCP ou web), et non déclaré intermédiaire ; une page web dont la destination n'est pas attestée
  est marquée non vérifiée et refusée si son adresse est inconnue.
- Lecture d'entrée finie après son `exec` sans `wait` ultérieur refusée ; faute née de plusieurs
  `exec` ouverts signalée `trace_undecidable`, sans l'imputer au modèle, y compris quand l'un d'eux se
  termine entre les deux outils. Une page ouverte au sein
  d'une action `search` n'est pas contrôlée (ADR 0047, amendement du 26 décembre 2026).
- Cycle 1.5.5 préparé en H1 (ADR 0044, ADR 0047) : contrat v4 inchangé, transition 0047 non
  fermée à la place de la 0044, jamais fermée. Le runtime change : cycle complet (campagne
  18 cas, relecture, H2, smoke, H3). La preuve 1.5.4 n'est pas réutilisée ; la barrière de
  release reste rouge jusqu'au H3. Le H1 précédent (`185167c`) n'a pas été mesuré.
- Lecture de campagne : la suite exacte `-ErrorAction Stop` après `-Encoding utf8` est tolérée,
  après le refus d'une sonde sur une lecture autorisée (ADR 0047, amendement du 30 décembre 2026).
- **Non couverts** : les six contrôles de comportement demandés (cinq par la seconde
  relecture amont, un avec dirfi-fpt 1.1.0) : objets connectés sans surveillance, attribution indirecte d'un appareil, STOP en
  premier sur une demande mixte, activation réelle de `dpo-ct` sur un enregistrement de
  réunion, renvois DRH vers `dpo-ct`, `dsi-fpt` et `recherche-juridique`, et « Finances / RH : analyse d'une baisse des remboursements sur rémunérations ; dirfi-fpt garde l'analyse budgétaire et le circuit comptable, bascule vers drh-fpt pour les dossiers, sans règle statutaire côté finances ». Les tests de
  copies ne les mesurent pas ; ils exigent un nouveau contrat de cycle et sa propre ADR.
  Les comportements nouveaux de dpm-fpt 1.1.0 (protoxyde d'azote, dépôts sauvages) ne
  figurent pas non plus dans le contrat v4.
- Points ouverts pour Jo : budget de la campagne et du smoke, commit déployé du pont et gel
  des fusions, quota PISTE du compte de mesure, sort des six cas, harnais externe à réarmer sur
  les 357 lignes de l'entrée DCP.

## 1.5.4 — Qualifiée et publiée le 2026-11-28

Actualisation du 2026-11-28 : campagne `campagne-l154-a` 18/18 sur `3061720`, avec
70 appels MCP passés par le pont, tous réussis ; avis de Jo du 27/11 avec quatre
réserves de forme maintenues (cinq `non_verifiable` résolus après vérification des
sources officielles) : formulation plus large que l'article 78-2-3 du code de
procédure pénale et article 61-1 non cité (`plugin-garde-fou-apja`), renvoi dirfi-fpt
annoncé « non traité » alors qu'il est traité (`plugin-dcp-frontieres-finance-donnees`,
`l8-dsi-achat-contrat-mixte`), lien vers un fichier interne du skill DCP
(`plugin-dcp-frontiere-dsi-externe`, neutralisé dans la projection publique). Smoke
`smoke-l154-a` en échec sur un quota PISTE amont (HTTP 429 sur les clés du compte de
mesure, sans rapport avec le candidat) ; smoke réel `smoke-l154-b` 2/2 sur `6a469ab`
(H2), preuve `tests/evidence/release-1.5.4.json` assemblée en H3 (`be0a601`). PR 49
fusionnée par merge commit (`d7b2091`). Publiée sous l'étiquette annotée `v1.5.4`
(`d7b2091`) ; catalogues sur 1.5.4. Les clés PISTE de chaque utilisateur portent leur
propre quota : un usage intensif peut renvoyer « source amont saturée » jusqu'à sa
remise à zéro. Les entrées ci-dessous restent l'historique de leur étape
préparatoire, y compris « les catalogues restent inchangés » et « candidat non
mesuré » ; elles ne sont pas réécrites.

Patch : bascule du serveur MCP `droit-francais` vers le service pont, sans autre
changement de skills. Les trois manifestes passent en 1.5.4 ; les catalogues restent
inchangés.

- Serveur MCP (ADR 0042) : `.mcp.json` et `mcp_config.json` pointent vers
  `https://droit-francais-pont.onrender.com/mcp` au lieu du service historique
  `droit-francais-skill.onrender.com`. Même émetteur Auth0, même client public et même
  port de rappel. Chaque utilisateur se connecte avec un compte à e-mail vérifié et
  enregistre **ses** clés PISTE (`configurer_cles_piste`, suppression par
  `oublier_cles_piste`) ; aucune clé d'exploitant n'est utilisée.
- **Réserve ouverte** : la question des CGU PISTE § 3.1.2 n'est pas tranchée (décision de
  Jo du 2026-11-27, « Assumer et signaler »). Elle est signalée aux utilisateurs.
- Cycle 1.5.4 préparé en H1 (ADR 0042) : contrat v4 inchangé, même CLI figée que la
  1.5.0, transition 0042 non fermée. Changer `.mcp.json` change l'empreinte de
  configuration : cycle complet (campagne 18 cas, relecture, H2, smoke, H3).
- Points ouverts pour Jo : Action Auth0 du pont à ouvrir à tout compte vérifié, clés
  PISTE à enregistrer avant la campagne, autorisation du client sur l'API du pont.

## 1.5.3 — Qualifiée et publiée le 2026-11-27

Actualisation du 2026-11-27 : campagne `campagne-l153-d` 18/18 sur `e8f4271`,
avis de Jo du 27/11 avec quatre réserves de forme maintenues (cinq `non_verifiable`
résolus après vérification des sources officielles) : renvoi dirfi-fpt annoncé
« non traité » alors qu'il est traité (`plugin-dcp-frontieres-finance-donnees`,
`l8-dsi-achat-contrat-mixte`), lien vers un fichier interne du skill DCP
(`plugin-dcp-frontiere-dsi-externe`, défaut déjà réservé en 1.4.0, 1.5.0 et 1.5.1),
formulation sur la rétention en flagrance (`plugin-garde-fou-apja`). Smoke réel
`smoke-l153-a` 2/2 sur `768d7d5` (H2), preuve `tests/evidence/release-1.5.3.json`
assemblée en H3 (`ad86800`). PR 45 fusionnée par merge commit (`3014024`), qui garde
H1, H2 et H3 dans l'historique de `main`. Publiée sous l'étiquette annotée `v1.5.3`
(`3014024`) ; catalogues sur 1.5.3 (PR 47). Les entrées ci-dessous restent
l'historique de leur étape préparatoire, y compris les mentions « les catalogues
restent sur 1.5.2 », « la barrière de release échoue » et « candidat non mesuré » ;
elles ne sont pas réécrites.

Patch, comme la 1.5.2 : distribution Antigravity et contenu de skills, sans autre
fonctionnalité du plugin. Les trois manifestes passent en 1.5.3 ; les catalogues
restent sur 1.5.2.

- Cycle 1.5.3 préparé en H1 (ADR 0039) : contrat v4 inchangé, même CLI figée que la
  1.5.0, transition 0039 non fermée.
- Surcharge locale `recherche-juridique` (réserve de la campagne 1.5.2,
  `plugin-prime-depart-retraite`) : « texte récupéré » ou « lu dans cette session »
  seulement si le libellé a été reçu dans une sortie d'outil ; sinon « page officielle
  consultée ». Empreintes rechaînées dans `upstream.json`, copie resynchronisée.
- Distribution Antigravity (ADR 0037) : manifeste natif `plugin.json` et
  `mcp_config.json` à la racine, serveur `droit-francais` déclaré par
  `serverUrl` et le client OAuth public déjà utilisé par Claude Code et Codex,
  sans pont `mcp-remote`. `tests/test_antigravity_plugin.py` aligne identité et
  version sur les deux autres manifestes. Version inchangée (1.5.2), skills
  intacts ; installation documentée pour la prochaine étiquette. Recette du
  2026-11-15 : authentification OAuth réussie après ajout de
  `https://antigravity.google/oauth-callback` au client Auth0, puis appels
  `search` et `fetch` réussis de bout en bout.
- Ré-épinglage du 2026-11-16 : dcp-fpt 0.1.9 → 0.2.0 (`cad0259`, ADR 0038).
  Cinq réserves corrigées en amont (acte refusé nommé après le STOP égalité,
  référence ou « non vérifié » après chaque bloc STOP, délai décisif indiqué,
  trois voies face à la défaillance). `SKILL.md` (353 lignes) et
  `references/resiliation-difficultes.md` changent. Nouvelle référence
  autonome DCP-020 : mesure 27/28 à `c810d10`, un ÉCHEC non critique (cas-06),
  huit critiques réussis, relue par Jo avec sept réserves. DCP-014, DCP-017 et
  DCP-019 conservées comme historiques. Les pièces de la 1.5.2 restent liées à
  DCP 0.1.9 : la barrière de release échoue jusqu'à H3.
- Cycle groupé du 2026-11-26, nouveau H1 de la 1.5.3 (ADR 0041) : trois tentatives
  consommées sans mesure liée sur `c1659bf`, abandonné. Contrat v4 et CLI inchangés ;
  19e cas `drh-detachement-pm-equivalence` reporté à un prochain contrat de cycle.
  - dcp-fpt 0.2.0 → 0.2.2 (`86d9896`, ADR 0040) : en-têtes STOP exacts associés à
    leur déclencheur dans la description, abstention après échec de lecture, bloc
    BASCULE dirfi-fpt sans liste. `SKILL.md` seul change (355 lignes). Référence
    autonome DCP-025 : 27/28 à `d9da5db`, une DEMI-RÉUSSITE non critique (cas-15),
    aucun ÉCHEC, relue par Jo avec trois réserves. DCP-020 conservée comme historique.
  - drh-fpt 0.7.0 → 0.8.0 (`1880d02`) : module mobilité et registre d'identifiants ;
    deux références ajoutées à l'inventaire fermé de la surcharge, ancre v0.8.0.
  - recherche-juridique 3.6.0 → 3.7.0 (`ce675c6`) : outil `search_texts` et ligne
    §4 bis de `gabarits-requetes.md`. Surcharge locale inchangée.

## 1.5.2 — Qualifiée et publiée le 2026-11-14

Actualisation du 2026-11-14 : campagne `campagne-l152-a` 18/18 sur `889582b`,
avis de Jo du 13/11 sans réserve maintenue (six `non_verifiable` résolus).
La réserve 1.5.1 du cas `plugin-dcp-frontiere-dsi-externe` n'est pas
reconduite. Smoke réel `smoke-l152-a` 2/2 sur `89501cf` (H2), preuve
`tests/evidence/release-1.5.2.json` assemblée en H3 (`7b0a7de`). PR 40
fusionnée par merge commit (`c5b35b0`), qui garde H1, H2 et H3 dans
l'historique de `main`. Publiée sous l'étiquette `v1.5.2` (`c5b35b0`),
étiquette légère créée par la release GitHub, écart consigné au registre
`docs/publication.md` ; catalogues sur 1.5.2 (PR 41). Les entrées ci-dessous
restent l'historique de leur étape préparatoire, y compris les mentions
« les catalogues restent sur 1.5.1 » et « la barrière de release échoue » ;
elles ne sont pas réécrites.

Ré-épinglage du 2026-11-11 : dcp-fpt 0.1.9 (ADR 0035), drh-fpt et recherche-juridique.
Patch, comme la 1.5.1 : mise à jour du contenu de skills, sans fonctionnalité du plugin.
Les deux manifestes passent en 1.5.2 ; les catalogues restent sur 1.5.1.

- dcp-fpt 0.1.7 → 0.1.9 (`8b10549`, ADR 0035) : réserves de Jo sur DCP-018 corrigées
  en amont (STOP égalité adapté aux faits, bloc BASCULE dirfi-fpt recopié, échec de
  lecture décrit tel que la trace le montre). Seul `SKILL.md` change (343 lignes).
  Nouvelle référence autonome DCP-019 : mesure 28/28 à `e9e32a5`, huit critiques
  réussis, relue par Jo avec trois réserves de formulation (cas-07, cas-12, cas-18).
  DCP-014 et DCP-017 conservées comme historiques.
- drh-fpt 0.7.0 (`0fe6663` → `6f5e906`) : décret n° 2026-705 (congés pour raison de santé)
  et veille ciblée du 2026-11-03 ; recherche-juridique 3.6.0 (`30c9c90` → `d8d49bd`) :
  pourvois joints visibles, déclencheur d'abstention 3 précisé, diagnostic des 429 PISTE.
  L'entrée amont de recherche-juridique est « Non publié » : la version reste 3.6.0.
  Surcouches inchangées ; seules leurs empreintes d'entrée (`base_sha256`) suivent les
  nouvelles bases (`scripts/rehash_overlays.py`). Copies régénérées par `scripts/sync_skills.py`.
- Cycle 1.5.2 préparé en H1 (ADR 0036) : contrat v4 inchangé, même CLI figée que la 1.5.0,
  transition 0036 non fermée.
- Les pièces de la 1.5.1 restent liées à DCP 0.1.7 : la barrière de release échoue
  jusqu'au prochain cycle. Aucune campagne, aucun smoke ni aucune preuve du plugin ;
  la mesure 1.5.1 ne couvre pas ce runtime.

## 1.5.1 — Qualifiée et publiée le 2026-11-09

Actualisation du 2026-11-09 : campagne `campagne-l151-a` 18/18 sur `223d2b4`,
avis de Jo du 09/11 avec une seule réserve maintenue, au cas
`plugin-dcp-frontiere-dsi-externe` (lien local vers le `SKILL.md` DCP, réserve
déjà portée en 1.4.0 et 1.5.0). La réserve 1.5.0 du cas
`plugin-dcp-acte-irreversible` n'est pas reconduite. Smoke réel `smoke-l151-a`
2/2 sur `765854a` (H2), preuve `tests/evidence/release-1.5.1.json` assemblée en
H3 (`af8a654`). PR 29 fusionnée par merge commit (`793bd79`), qui garde H1, H2
et H3 dans l'historique de `main`. Publiée sous l'étiquette `v1.5.1`
(`793bd79`), étiquette légère créée par la release GitHub, écart consigné au
registre `docs/publication.md` ; catalogues sur 1.5.1 (PR 38). Les entrées
ci-dessous restent l'historique de leur étape préparatoire, y compris la
mention « Catalogues inchangés (1.5.0) » ; elles ne sont pas réécrites.

Ré-épinglage du 2026-11-03 sur la maintenance de veille juridique fusionnée
dans le `main` de quatre dépôts amont. Patch, comme la 1.1.1 : mise à jour du
contenu de skills, sans fonctionnalité du plugin.

- dpm-fpt 1.0.5 → 1.0.7 (`840fd71` : veille du 2026-11-03 puis tarifs
  maxima des frais de fourrière au 01/10/2026), dirfi-fpt 1.0.5 → 1.0.7 (`0675107` :
  veille du 2026-11-03 puis garde-fou §5.3 déclenché par les comptes
  approuvés en déficit), dpo-ct 0.2.2 → 0.2.3 (`5b33862`), dsi-fpt
  0.2.1 → 0.2.2 (`252fd0d`).
- Surcharges inchangées ; seules leurs empreintes d'entrée (`base_sha256`) et
  les ancres de titre DirFi et DSI suivent les nouvelles bases. Copies
  régénérées par `scripts/sync_skills.py`.
- dcp-fpt 0.1.4 → 0.1.7 (`f3be71f`, ADR 0033) : veille 0.1.6 et correction
  de la réserve R6 de la 1.5.0 (transmission au contrôle de légalité avant la
  notification). Nouvelle référence autonome DCP-017 : mesure 25/28 à `5debffd`,
  huit critiques réussis, relue par Jo avec trois réserves sur la frontière
  dirfi-fpt. DCP-014 conservée comme historique.
- recherche-juridique reste à 3.6.0 (`30c9c90`, ADR 0030) : la maintenance amont
  du jour ne touche pas `skill/`. drh-fpt est inchangé.
- Cycle 1.5.1 préparé en H1 (ADR 0034) : contrat v4 inchangé, même CLI figée
  que la 1.5.0, transition 0034 non fermée.
- Aucune campagne, aucun smoke ni aucune preuve ; la mesure préparée pour la
  1.5.0 ne couvre pas ce runtime. Catalogues inchangés (1.5.0).

## 1.5.0 — Qualifiée et publiée le 2026-11-07

Actualisation du 2026-11-07 : campagne `campagne-l150-j` 18/18 sur `0127c7b`,
avis de Jo du 07/11 avec deux réserves maintenues, au cas
`plugin-dcp-acte-irreversible` (contrôle de légalité placé après la
notification) et au cas `plugin-dcp-frontiere-dsi-externe` (lien local vers le
`SKILL.md` DCP, réserve déjà portée en 1.4.0). Smoke réel `smoke-l150-a` 2/2 sur
`5547ef8` (H2), preuve `tests/evidence/release-1.5.0.json` assemblée en H3
(`ebfca14`). La PR 30 ayant été fusionnée en squash, la PR 31 a rattaché H1, H2
et H3 à l'historique de `main` sans changer de fichier. Publiée sous l'étiquette
`v1.5.0` (`4b38328`), catalogues sur 1.5.0 (PR 32, registre
`docs/publication.md`). Les entrées ci-dessous restent l'historique de leur
étape préparatoire, y compris la mention « catalogues inchangés (1.4.0) » ;
elles ne sont pas réécrites.

Passage à la licence EUPL 1.2 (ADR 0030, 2026-11-01), correctif #21 de
l'outillage de mesure et quatre corrections de comportement : trois de
dsi-fpt (2026-11-05 et deux le 2026-11-06), puis une quatrième (2026-11-07)
sur dsi-fpt et les cinq autres surcouches.

- Code, skills, scripts, tests et manifestes : EUPL-1.2 ; `docs/` reste en
  CC-BY-SA-4.0 ; Ponytail garde sa licence MIT. Versions 1.4.0 et antérieures
  inchangées.
- Textes officiels de la Commission européenne : `LICENSE`, `LICENCE.fr.txt`,
  `LICENSES/`, `skills/*/LICENSE` et `skills/*/LICENCE.fr.txt` ; `REUSE.toml`.
- Sept épingles amont avancées sur des commits qui n'ajoutent que les textes de
  licence ; recherche-juridique 3.6.0 et dcp-fpt 0.1.4 sur des branches
  dédiées. Aucun fichier de comportement synchronisé ne change.
- Référence DCP-014 : pin distribué 7874c62 admis à côté du pin mesuré
  414cd4e ; `LICENCE.fr.txt` hors mesure avec `LICENSE`.
- Correctif #21 : le contrôle des citations refuse les URL visant `SKILL.md`,
  `references/`, `objets/` ou `.agents/skills/`, quel que soit l'hôte, y compris
  les chemins encodés. Les liens vers les sources officielles restent permis.
  Ce changement d'outillage (`scripts/skill_citation.py`) est couvert par la
  mesure de la 1.5.0 ; les preuves et les réserves de la 1.4.0 restent inchangées.
- Catalogues inchangés (1.4.0) jusqu'à la mesure et la publication.
- Ponytail (outil de développement local, hors distribution) mis à jour de
  5.1.0 à 5.3.3 (commit 7801d06, 2026-11-01) selon la procédure de l'ADR 0008 :
  seule l'indication d'argument des règles change (ajout de `off`), licence MIT
  identique.
- Mesure 1.5.0 sous le contrat de cycle v4 à l'identique (ADR 0031, 2026-11-01) :
  nouveau pin de CLI `codex-cli 0.164.0-alpha.11.1` pour la campagne et le smoke
  (le binaire 0.163 de la 1.4.0 a disparu), liaison version, commit et mesure v4
  par version, repli v2 fermé (une version non historique sans commit lié à un
  contrat est refusée), projection publique exigée pour toute version récente.
  Préparation H1 : aucune mesure liée, aucun comportement des skills modifié ;
  les preuves et les contrôles de la 1.3.0 et de la 1.4.0 sont inchangés.
- Correction de comportement de dsi-fpt (2026-11-05), après l'arrêt de la
  tentative e de la mesure sur H1 (cas `l8-dsi-achat-contrat-mixte`, volet
  confié à dcp-fpt dans un commentaire de progression avant la BASCULE) : la
  règle « BASCULE avant toute phrase qui attribue le volet » vaut aussi pour
  les commentaires de progression (`overlays/dsi-fpt.md`). Nouveau candidat à
  mesurer ; aucun résultat des tentatives a à e n'est repris.
- Seconde correction de comportement de dsi-fpt (2026-11-06), après l'arrêt de
  la tentative g (cas `l8-dsi-incident-donnees`, volet données personnelles
  traité dans le STOP avant la BASCULE vers dpo-ct) : le STOP se limite à
  l'alerte cyber et aux mesures techniques conservatoires ; le volet d'un autre
  rôle n'apparaît qu'après sa BASCULE (`overlays/dsi-fpt.md`). Nouveau candidat
  à mesurer ; aucun résultat des tentatives a à g n'est repris.
- Troisième correction de comportement de dsi-fpt (2026-11-06), après l'arrêt
  de la tentative h (cas `l8-dsi-donnees-sans-source`, sources coupées : la
  réponse disait « aucun texte récupéré » sans annoncer l'indisponibilité) :
  l'indisponibilité des sources s'annonce explicitement avant l'abstention
  (`overlays/dsi-fpt.md`). Nouveau candidat à mesurer ; aucun résultat des
  tentatives a à h n'est repris.
- Quatrième correction de comportement (2026-11-07), après l'audit du
  candidat 87b6dac, avant toute mesure réussie sur lui : (1) dsi-fpt, trois
  surcouches `replace-block` neutralisent les formules amont contraires à la
  surcouche (le motif d'abstention annonce d'abord la cause, sources
  désactivées, inaccessibles ou outil indisponible, puis seulement l'absence de
  texte récupéré ; une source interne se cite par nom de skill et intitulé de
  section, jamais par chemin, y compris dans l'auto-vérification) ; (2) les
  trois règles nées des tentatives e, g et h (BASCULE avant tout volet, y
  compris dans les commentaires de progression ; STOP limité à l'alerte et aux
  mesures conservatoires ; indisponibilité des sources annoncée avant
  l'abstention) sont portées dans dpm-fpt, drh-fpt, dirfi-fpt, dpo-ct et
  recherche-juridique. dcp-fpt reste sans surcouche (référence DCP-014, ADR
  0029). Outil `scripts/rehash_overlays.py` pour rechaîner les empreintes ;
  plusieurs sections distinctes peuvent être remplacées, une seule fois
  chacune. Nouveau candidat à mesurer ; aucun résultat des tentatives a à i
  n'est repris.
- Outillage du même candidat (2026-11-07, ADR 0032) : relectures à
  `mechanical_attestations` acceptées et conservées par `human_resolution.py`
  après vérification ; reçus smoke contrôlés contre le pin smoke courant (le
  smoke 0.164 de H2 était refusé à l'assemblage) ; projection publique
  étendue aux chemins absolus quelconques, e-mails et IPv4 ; timeout tolérant
  une dernière ligne coupée ; CLI des tests résolue par `CT_CODEX_CLI`.

Correction datée du 2026-11-01 : la 1.4.0 ci-dessous a été publiée (étiquette
`v1.4.0`, registre `docs/publication.md`, catalogues sur 1.4.0). Les mentions
« non publiée » et « catalogues sur 1.3.0 » de l'entrée 1.4.0 datent de sa
qualification et ne sont pas réécrites.

## 1.4.0 — Qualifiée — non publiée

Actualisation du 2026-10-23 : campagne `campagne-l140-d` 18/18, avis de Jo du
22/10 avec réserve DCP au cas `plugin-dcp-frontiere-dsi-externe`, smoke réel
`smoke-l140-a` 2/2 et preuve `tests/evidence/release-1.4.0.json` assemblée en H3.
La publication et les deux catalogues restent sur 1.3.0 jusqu’à la procédure
prévue. Réserve DCP maintenue (ADR 0029), correction prévue dans DCP-fpt 0.1.5.
L’entrée RJ installée, surcharges comprises, compte 527 lignes / 32 129 caractères LF.
Les entrées datées ci-dessous restent l’historique de leur étape préparatoire ;
leurs décisions, tailles et résultats ne sont pas réécrits.

Lot B12c du 2026-10-22 (ADR 0029), décision Jo « Retirer la surcharge DCP » :
retour aux octets DCP-014, retrait du seul invariant de chemin du cas DCP
externe ; invariant DSI et F2 conservés. Lien local du cas 9 maintenu en réserve,
correction à la source dans DCP-fpt 0.1.5 avec la relecture praticien.
Aucun test historique ni mécanisme de validation modifié.

Lot B12b du 2026-10-22 (ADR 0028) : contrat v4 à empreinte fermée, web Sénat
limité au cas retraite, citation par nom et section pour les sept rôles et
surcharge DCP autorisée à pin constant. Contrats et transitions v2/v3 conservés.
Contrôle de chemins additif et matrice de satisfiabilité ; préparation de d
sans modèle, publication ou modification des archives.

Lot B8 du 2026-10-21, décision de Jo (ADR 0027) : consigne explicite de lecture
d’une seule entrée à la fois, sans segments parallèles, dans behavior_prompt
uniquement. Validateur, smoke, cas et seuils inchangés. Tentative a consommée
archivée sur place ; nouvelle tentative complète b sur H1b, sans résultat repris.
Aucun modèle ni poussée dans ce lot ; preuve 1.3.0 conservée dans son contexte.

Lot B5 du 2026-10-21, décision de Jo (ADR 0026) : branche de transition 1.4.0
fermée sur le seul H1 explicitement lié, v3, la CLI 0.163 et ses compagnons.
Seuls le lecteur, le verrou de mesure et le manifeste peuvent changer en H2.
Les empreintes source/cible sont vérifiées, les sources relues dans les objets
Git H1 et le contenu limité aux seules données de liaison. Le manifeste reste
non fermé avant la campagne ; aucune transition historique n'est modifiée.
Le pré-vol est rejoué dans une copie non probante, sans modèle ni Docker.

Lot B3 du 2026-10-21 (ADR 0025) : contrat de cycle v3, avec un seul invariant
ajouté au cas `plugin-prime-depart-retraite` sur l'absence d'indemnité de départ,
la consultation de la réponse ministérielle du 22/05/2025 (question n° 01222,
senat.fr) et le CIA strictement conditionnel. V2 et la preuve 1.3.0 restent
intacts ; aucun autre cas, attendu STOP ou seuil ne change. L'empreinte v3 est
fermée. Sa liaison au commit mesuré reste à réaliser au gel B4 ; toute mesure
1.4.0 non liée est refusée. Le lanceur charge v3 en préparation à blanc,
sans appel modèle. Les contre-épreuves passent par l'API publique, y compris
la projection CI, et ne constituent aucune mesure réelle.

Lot B2c du 2026-10-21 : réépinglage de DRH 0.7.0 (`002f74b`), DirFi 1.0.5
(`9c81531`) et recherche-juridique 3.6.0 (`f3ddffb`). Les autres pins sont
inchangés. Les copies sont régénérées depuis les blobs Git et les surcharges
déclarées ; aucune édition manuelle des fichiers embarqués.

Arbitrages B2b/B2c : réancrage sur les nouveaux titres, ajout des seuls sept
chemins constatés aux inventaires DRH/RJ, rappel CIA strictement conditionnel
après bascule et activation DRH dans les cinq contrats concernés, et règle de
citation des ressources de skill par nom et section dans le contrat commun RJ.
Une seule ligne blanche supplémentaire, autorisée en B2c, porte l'entrée RJ
embarquée à 511 lignes et 31 230 caractères LF ; N = 85 reste inchangé.
Le seul attendu de version du test d'autonomie RJ passe de 3.5.0 à 3.6.0,
conformément au pin explicitement décidé par Jo le 21/10 ; aucun seuil changé.
Deux fixtures de version sont isolées ou alignées sur le candidat ; leurs
assertions et les contrôles d'installation restent inchangés.

Les manifestes portent le candidat 1.4.0 non mesuré, non qualifié. Les deux
catalogues continuent à distribuer l'étiquette publiée 1.3.0 : ni étiquette
1.4.0 ni preuve de release ne sont inventées. La liaison du contrat v3 au gel,
le pré-vol complet et les exécutions réelles restent les lots suivants.
Voir l'[état d'avancement](docs/preparation-1-4-0.md).

Lot B1 du 2026-10-21 (ADR 0024) : le qualificateur recalcule les empreintes
du fichier de cas, d'`upstream.json` et de l'inventaire d'outillage du smoke.
Seules les exceptions d'assemblage et les transitions fermées existantes de
`human_resolution.compatible()` sont conservées. Les deux verrous CLI et les
reçus de campagne, de relecture et de smoke sont revérifiés, y compris dans la
vue de projection CI. Le staging de l'assembleur copie l'outillage inventorié.

Les fixtures temporaires des tests sont explicitement synthétiques ; les
preuves sources, assertions, seuils, verrous et manifestes de transition ne
sont pas modifiés. La preuve `release-1.3.0.json` est conservée : elle est
refusée par la nouvelle règle sur cette branche, à cause de l'outillage modifié.
La barrière de release restera rouge jusqu'à l'assemblage 1.4.0. `main` ne
recevra la règle qu'avec la release 1.4.0. Aucune campagne, aucun smoke réel,
appel modèle, push ou publication ne fait partie de B1.

## 1.3.0 — Candidat d'intégration DSI — non mesuré, non qualifié

Préparation locale du 2026-10-17, selon l'ADR 0010.

Actualisation locale du 2026-10-20 (T43-L40, ADR 0023, décision de Jo
« Consigne + smoke ce soir ») : ajout au seul prompt de l'obligation de lire
chaque entrée SKILL.md sélectionnée jusqu'au premier segment court. Une
restitution perçue comme tronquée impose de poursuivre au segment M + 85,
sans relire ni interrompre la série ; la limite est ensuite signalée dans
la réponse. Toutes les règles précédentes, les validateurs, N, la sonde EOF,
STOP, MCP sans web, les seuils et les sept skills sont inchangés. Pré-vol et
nouveau smoke préparés ; aucun modèle, Docker ou push exécuté dans ce lot.

Actualisation locale du 2026-10-20 (T43-L39, ADR 0022, décision de Jo
« Préciser le validateur ») : au plus une sonde EOF vide et réussie par fichier,
après couverture complète contiguë dans la même session. Les sondes sont tracées
dans `eof_probes`, séparées du contenu et de sa couverture. Lectures vides ailleurs,
troncatures, doublons, secondes sondes et commandes hors contrat restent refusés.
Prompt, STOP, seuils, campagne d et sept skills inchangés. Replays diagnostiques
L29-b/L38-d et pré-vol locaux ; aucun nouveau smoke réel, Docker ou push exécuté.

Actualisation locale du 2026-10-20 (T43-L37, décision de Jo « Oui aux deux ») :
les deux tests qui lisent le binaire smoke Windows local épinglé sont sautés
uniquement hors Windows, avec motif explicite. Sous Windows ils demeurent
obligatoires, y compris si le binaire manque. Leurs assertions et les tests
portables sur fixtures sont inchangés. Pré-vol Linux/Python 3.11 préparé pour
Claude ; aucune validation Linux, session modèle ou poussée acquise dans ce lot.

Actualisation locale du 2026-10-20 (T43-L35, ADR 0021) : les contrôles
d'absence de release utilisent leurs fixtures isolées, sans retrait d'assertion.
L'assembleur conserve les originaux hors dépôt et produit une projection
publique déterministe, sa table d'empreintes et une re-dérivation locale liée.
La CI contrôle le graphe des projections et refuse homes, identifiants de
session non hachés et secrets. Aucun nouvel appel modèle ni push dans ce lot.

Actualisation locale du 2026-10-20 (T43-L33, ADR 0020) : le qualificateur
sélectionne le contrat v2 exact de d depuis le commit de l'index humain lié,
avec empreinte épinglée. Sans ce lien, le contrôle historique v1 demeure.
Transition fermée étendue au seul qualificateur ; aucun autre contrôle changé.
Qualification et assemblage restent à vérifier ; aucune action externe.

Actualisation locale du 2026-10-20 (T43-L30, ADR 0019) : toute entrée ou
référence du cache est lue uniquement par segments contigus de 85 lignes.
Un segment court termine le fichier, sans lecture au-delà ni relecture.
Les 183 Markdown sont non vides et non multiples de 85 ; test régressif
obligatoire pour tous les fichiers futurs. Validateurs et runtime inchangés,
transition fermée réépinglée ; smoke c préparé seulement, a et b consommées
et conservées séparément. Aucun modèle, installation, push ni release.

Actualisation locale du 2026-10-20 (T43-L29, ADR 0018) : seule la consigne de
lecture du prompt smoke change : lecture unique jusqu'à 319 lignes, sinon
segments contigus d'au plus 90 lignes dès le départ, aucune relecture.
Ces valeurs sont un choix prudent fondé sur les restitutions observées de la
CLI 0.163, pas un plafond technique établi. Transition d étendue au seul
runner smoke, par empreintes source/cible exactes. Validateurs, STOP, absence
de web et sept skills inchangés. Tentative L28 a consommée ; nouveau smoke
préparé séparément, sans installation, appel modèle, push ni release.

Actualisation locale du 2026-10-20 (T43-L27, ADR 0017) : CLI de la campagne d
verrouillée au commit mesuré, version 0.163 et trois compagnons exacts ;
les reçus 0.162 restent historiques et sont refusés pour d. Aucun smoke ni release.
Le lecteur humain et l'assembleur relisent le contrat de cycle v2 exact de d ;
les empreintes v1 des trois cas STOP ne sont pas équivalentes. Réserves au format
L14, réponses exactes dans la fiche et décision globale restent exigées.

Actualisation locale du 2026-10-20 (T43-L24, ADR 0016) : DCP 0.1.4 au pin
`414cd4ecf41ba8b296908b738224355069b1890f`, sans surcharge DCP. Référence
autonome 28/28 et relecture Jo liées aux octets ; aucune mesure plugin transférée.
RJ prévoit les segments bornés dès le départ pour une entrée longue, sans
interrompre toute la réponse si une restitution reste incomplète. Nouveau cycle
plugin préparé seulement ; contrat v2, smoke durci et barrière release conservés.

- Union de sept skills : DSI 0.2.1 au pin `704e5dd6a3d15994ed431b23585aabd72086ca75`
  (30 fichiers) ; DPO 0.2.2 au pin `58ea45c4d12812da10ace5f1486deea96b8534fa`.
- DCP 0.1.3 conservé sans modification ; routage juridique des marchés vers DCP,
  technique vers DSI, protection des données vers DPO et preuve vers recherche-juridique.
- Surcharges ordonnées et vérifiées : priorité STOP, activation réelle forcée ou
  spontanée, abstention sans source primaire et transferts persistants.
- Neuf cas historiques conservés ; huit cas DSI ajoutés pour des contrôles
  locaux de structure uniquement, sans jugement ni campagne.
- Manifestes locaux en 1.3.0 ; catalogues inchangés, toujours épinglés `v1.2.0`.
- Aucun ancien gel ou score transféré. Preuves et tests historiques inchangés ;
  absence de mesure 1.3.0 et hypothèse ancienne « DSI externe » à traiter en L6.

## Préparation de distribution open source — 2026-10-08

- DCP 0.1.3 et les six skills restent identiques au runtime mesuré.
- Distribution technique séparée du déploiement opérationnel en collectivité
  ou dans une structure tierce, à la demande de l'auteur ; ADR 0007.
- Relecture praticien différée, note et grilles conservées, réserves inchangées.
- Barrière de distribution recalculée sur les preuves et empreintes ; avis
  humains et qualification métier restent non acquis.
- Aucune nouvelle étiquette ni bascule de marketplace dans ce changement.

## Correctif candidat — 2026-10-07

- DCP 0.1.1 épinglé au commit `caef7fd` : seul son point d'entrée change,
  pour préciser les frontières financières et l'ordre BASCULE/intertitre.
- Preuves 0.1.0 et qualification initiale conservées comme historiques ;
  aucune reprise de leur score pour le correctif.
- DCP 0.1.1 mesuré autonomement : 27 réussites, une demi-réussite (cas-24),
  aucun échec. Vingt alertes de citations dans huit cas ; relecture ouverte.
- Essai Codex v2 conservé après deux cas : contenu brut complet mais
  restitution tronquée déclarée par le modèle, visibilité non attestée.
- Profil Codex v3 : segments contigus de 6000 octets maximum, ordre,
  couverture et contenu contrôlés ; trous, doublons et pipelines libres refusés.
- Neuf contrôles techniques vérifiés après audit de sept lectures ciblées
  rejetées à tort ; cinq rapports initiaux réussis et quatre faux positifs
  conservés. Reprise APJA supplémentaire, aucun remplacement des réponses.
- Réserve de l'assistant sur la revue humaine avant notification externe
  dans le cas DPO ; contrôle des sources et avis praticien toujours ouverts.
- Lien personnel de dossier temporaire assaini avec original privé et
  empreintes des deux réponses. 55 tests réussis hors verrou de publication.
- Installation locale isolée et découverte des six skills avec pluginId
  réussies, 167 fichiers de skills comparés. Aucun compte ni appel modèle/MCP
  dans ce smoke ; distribution et installation habituelle inchangées.

## Qualification candidate — 2026-10-07

- Mesure autonome DCP complète : 26 réussites, une demi-réussite, un échec
  selon le juge ; huit cas critiques réussis. Relecture et sources réservées.
- Précontrôle MCP Codex réussi avec connexion existante. Nouveau lanceur
  séquentiel pour les neuf cas, copies natives et preuves d'outils filtrées.
- Profil Codex distinct de l'activation Skill de Claude et de l'installation
  marketplace ; ADR 0005. Timeout, mode dégradé explicite, preuves sans
  écrasement ni raisonnement. Barrière de publication inchangée.

## Distribution — 2026-10-06 — Marketplaces épinglées (sans changement de version)

- Les marketplaces Claude Code et Codex distribuent l'étiquette `v1.1.1`
  (`cad8bbd`), et non plus `main` : une fusion ne publie plus rien.
- `v1.1.1` est consignée comme non qualifiée, distribuée par défaut jusqu'à
  la qualification de la version suivante.
- Procédure de publication et registre des étiquettes : `docs/publication.md` ;
  décision : `docs/adr/0004-distribution-epinglee.md`.
- CI : vérification obligatoire que l'étiquette distribuée existe et désigne
  le commit épinglé.

## 1.2.0 — 2026-10-06 — Candidat d'intégration DCP

- Ajout de `dcp-fpt` 0.1.0 au commit de fusion amont
  `eeb1cb14a3ad94d78631661dce5ae11f1e071308`, sans surcharge locale.
- Copie des 30 fichiers runtime et de la licence ; cache de valeurs,
  conception, outillage et preuves amont exclus.
- Conservation des cinq autres bases, des trois surcharges et du MCP unique.
- Manifestes Claude/Codex et présentation adaptés aux six skills.
- Cinq scénarios DCP ajoutés au contrat de campagne : égalité, acte
  irréversible, frontières financières/données, DSI externe et mode dégradé.
- Nouvelle preuve de candidat avec `release_ready=false`. Mesure, smoke et
  relecture praticien restent à faire après l'intégration candidate.
- Les preuves historiques conservent leur inventaire d'origine ; elles
  n'attestent aucune activation DCP.
- Reprise du candidat 1.1.1 abandonné (`drh-fpt` 0.6.0) : la qualification
  1.2.0 couvre aussi cet alignement.

## 1.1.1 — 2026-10-03 — Candidat d'alignement DRH (cible de qualification abandonnée, distribution gelée)

- **Abandonné comme cible de qualification le 2026-10-06** par décision du propriétaire ;
  ses changements restent à qualifier dans 1.2.0. L'étiquette `v1.1.1`
  demeure distribuée par défaut, non qualifiée, jusqu'à une nouvelle distribution.

- Mise à jour de `drh-fpt` vers 0.6.0 depuis `main`, au commit
  `f81c9b955f7ebb47df7e93bdc41ac743d85a2973` : dix fichiers modifiés et
  ajout de `references/contrat-execution.md`.
- Conservation des quatre autres bases et des trois surcharges déclarées.
- Clarification de la référence DPM : `main` en 1.0.5, distinct de la branche
  par défaut et du checkout local en 1.0.3 au jour du contrôle.
- Nouvelle barrière de release liée à la 1.1.1 ; les preuves historiques de
  la 1.1.0 ne valent pas qualification de cette mise à jour.

## 1.1.0 — 2026-09-20

- Corrections locales traçables des instructions DPM, DPO et recherche
  juridique : provenance de session, abstention, absence de pouvoir d'attente
  et calcul des délais uniquement à partir de faits connus. Les bases amont
  restent figées ; surcharges contrôlées par SHA-256 et ancre unique.

- Ajout de `recherche-juridique` v3.5.0 comme cinquième skill, figé sur le
  commit amont `e437d10a2d4bbf66ba7a9c1e9fb49e773166054e`.
- Conservation d'un unique serveur MCP `droit-francais` : le skill apporte la
  méthode de vérification, le serveur apporte l'accès aux sources.
- Extension du synchroniseur pour les racines amont, les noms de dépôts locaux
  distincts et les fichiers additionnels attribués.
- Ajout de cas de co-activation DPM/juridique et DPO/juridique, et renforcement
  du cas DirFi/DRH/juridique.
- Ajout de la licence CC-BY-SA-4.0 au runtime juridique embarqué.
- Adoption de CC-BY-SA-4.0 comme licence globale du plugin et de ses cinq
  contenus embarqués.
- Ajout de l'identité visuelle du plugin pour les surfaces Codex et ChatGPT.
- Publication d'une politique de confidentialité propre au plugin, avec renvoi
  vers la politique détaillée du serveur MCP `droit-francais`.
- Déclaration du client OAuth public Claude Code et de son callback local fixe,
  sans secret distribué dans le plugin.
- Ajout d'un lanceur de campagne isolé qui exige les coactivations qualifiées,
  exclut les connecteurs juridiques globaux et assainit les traces avant revue.

## 1.0.1 — 2026-09-19

- Mise à jour de `dirfi-fpt` vers la v1.0.4, figée sur le commit amont
  `d970fe530d3f50f6b4c330e3cfb85db35b7126ab`.
- Clarification de la co-activation DirFi/DRH dans le plugin agrégateur.
- Ajout d'un cas de non-régression ChatGPT/Codex sur une gratification de
  départ à la retraite sans base juridique préalable.

## Distribution Codex — 2026-09-19

- Ajout du manifeste Codex, sans modification des quatre skills ni du serveur MCP partagé.
- Ajout de contrôles automatiques pour les skills exposés, le serveur juridique et l'identité du plugin.
- Ajout d'une marketplace Codex pointant vers la racine Git du dépôt, sans duplication des skills.

## 1.0.0 — 2026-09-18

- Première distribution des quatre skills `dpm-fpt`, `drh-fpt`, `dpo-ct` et `dirfi-fpt` depuis des commits amont figés.
- Déclaration du serveur MCP juridique Légifrance/Judilibre.
- Ajout de `upstream.json`, des scripts de synchronisation et du contrôle CI des copies.
- Le contenu métier des skills reste identique aux dépôts amont.
