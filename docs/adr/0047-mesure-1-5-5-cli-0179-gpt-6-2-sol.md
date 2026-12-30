# ADR 0047 : mesure 1.5.5 avec la CLI Codex 0.179.0 et le modèle gpt-6.2-sol

Date : 2026-12-22. Décision de Jo du 2026-12-22 : la 1.5.5 se mesure avec la CLI Codex
stable 0.179.0 et le modèle gpt-6.2-sol (effort `high`), au lieu de
`codex-cli 0.164.0-alpha.11.1` et de gpt-6.1-sol. La mesure Claude est reportée à un lot
séparé. Préparation H1 ; aucun appel modèle, aucune campagne, aucun smoke ni aucune preuve
dans ce lot.

## Contexte

La 1.5.5 n'a jamais été mesurée. L'[ADR 0044](0044-mesure-1-5-5-reepinglage-retex.md)
prévoyait la CLI figée des versions 1.5.0 à 1.5.4 ; sa transition
`toolchain-transition-0044.json` n'a jamais été fermée. Le H1 précédent (`185167c`), jamais
mesuré, est levé : ce lot en constitue un nouveau. Deux éléments ont changé :

- le harnais de mesure externe est perdu et il est réécrit, hors de ce dépôt ;
- la CLI `codex-cli 0.164.0-alpha.11.1` n'a pas été retrouvée à l'identique : les binaires
  publiés sur GitHub n'ont pas les empreintes mesurées.

## Portée de la supersession

Cette ADR additive supersède, dans l'ADR 0044 :

- la décision c et le point 2 de la décision (même CLI figée et série comparable) ;
- la transition et la CLI du tableau de la décision ;
- les repères chiffrés de budget (tableau mesuré sur la 1.5.4 et estimation pour la 1.5.5).

Tout le reste de l'ADR 0044 reste applicable, sans réécriture : la version, le runtime à
sept skills, le contrat de cycle v4, la règle de budget de Jo (les 36 sessions de la
campagne dans une seule fenêtre de 5 h, abandon sans mesure partielle en cas de
débordement), la réserve sur dpo-ct et les comportements non couverts.

## Décision

1. **CLI.** `CAMPAIGN_155_CLI` (`scripts/cli_toolchains.py`), pour la seule 1.5.5 :

   | Fichier | SHA-256 |
   |---|---|
   | `codex.exe` (`codex-cli 0.179.0`) | `a6820f2e507da17ca63f7d27b0ab1dae8481895f99f8f3192924c6c0fddd2213` |
   | `codex-code-mode-host.exe` | `99dda69333934211bbe36af14bd281dfd9627f82926bb383dd48d40758217cfa` |
   | `codex-command-runner.exe` | `3ad337c73777210c366cb95898b62e95bcc131fb37025088b1780d9ec71f6eb4` |
   | `codex-windows-sandbox-setup.exe` | `234e98f05228836f1702e1fa0046f1a30d5222ad20ebda6f76b3ed76d18b5040` |

2. **Modèle.** `measurement_model(version)` porte une table explicite : `gpt-6.2-sol` pour
   la 1.5.5, `gpt-6.1-sol` pour les versions 1.1.0 à 1.5.4. Une version absente de la table
   est refusée. L'assemblage et la résolution humaine lisent cette table. L'effort reste
   `high`. Sans `--model`, les trois lanceurs du dépôt prennent le modèle de la version
   courante du plugin.
3. **Transition.** `scripts/toolchain-transition-0047.json`, préparée non fermée, remplace
   la 0044. `MEASUREMENT_155_V4` reste à `None`.

| Version | Commit lié | Transition | CLI | Modèle |
|---|---|---|---|---|
| 1.5.5 | `MEASUREMENT_155_V4` (`None` en H1) | `toolchain-transition-0047.json` | `CAMPAIGN_155_CLI` | `gpt-6.2-sol` |

4. **Aucun assouplissement.** Le contrat v4, les pins antérieurs, les verrous `codex` et
   `smoke_cli`, les transitions fermées et les preuves publiées ne changent pas. Une 1.5.5
   présentée avec l'ancienne CLI ou avec gpt-6.1-sol est refusée ; une version antérieure
   présentée avec gpt-6.2-sol l'est aussi.

## Harnais réécrit

Comme depuis l'[ADR 0031](0031-mesure-1-5-0-contrat-v4.md), la mesure réelle passe par un
harnais externe. La consigne de relecture d'origine est perdue : la nouvelle est rédigée
d'après l'[ADR 0032](0032-relecture-attestee-et-statuts-definis.md). Ce n'est pas le même
texte, et cette ADR ne vérifie pas le nouveau harnais.

Les lanceurs du dépôt ne peuvent pas mesurer la 1.5.5 :

- `run_codex_campaign.py` et `review_codex_campaign.py` vérifient le binaire de campagne
  sans commit de mesure, donc contre le verrou historique `codex` de `measurement-cli.json`.
  Ils refusent la 0.179.0 en exécution réelle, avant comme après H2.
- La relecture d'un reçu enregistré dépend, elle, du commit : tant que la mesure n'est pas
  liée, un reçu de campagne 1.5.5 est comparé à ce même verrou et refusé ; après H2, il est
  attendu sous `CAMPAIGN_155_CLI`.

Le harnais vérifie donc lui-même `CAMPAIGN_155_CLI` (compagnons compris, placés à côté de
`codex.exe`) et écrit des reçus dont `cli_phase` et `cli_toolchain` sont ceux que
l'assemblage attend après H2.

## Conséquences

- **Comparabilité rompue.** La 1.5.5 n'est plus comparable aux cycles 1.4.0 à 1.5.4 : la
  CLI, le modèle, le harnais et la consigne de relecture changent en même temps que le
  runtime. Un écart de résultat ne peut pas être attribué aux seuls skills.
- **Consommation inconnue.** Aucune mesure de gpt-6.2-sol n'est disponible. Le repère de
  la 1.5.4 (environ 35 M de jetons d'entrée et 57 minutes avec gpt-6.1-sol) n'est plus
  transposable, et l'estimation de l'ADR 0044 est retirée sans être remplacée. Le respect
  de la fenêtre de 5 h n'est pas prévisible ; la règle d'abandon s'applique.
- **Événements JSON non prouvés.** La compatibilité des événements de la 0.179.0 avec le
  lanceur n'est pas établie sans session réelle. `timeline` classe tout type d'élément
  inconnu en `trace_error`, et `sanitize` ignore les types qu'il ne connaît pas. Le
  `--dry-run` ne lance aucun processus et ne le vérifie pas.
- **Fichiers non épinglés.** Le format de pin couvre `codex.exe` et trois compagnons. Le
  paquet 0.179.0 contient aussi `bin/codex-exec-server.exe`, `codex-path/rg.exe` et, sous
  `codex-resources/voice/`, un exécutable et ses bibliothèques, non couverts, ainsi que des
  copies de deux compagnons sous `codex-resources/`, identiques aux fichiers épinglés le
  2026-12-22 mais non vérifiées à l'exécution.
- **Cycle complet obligatoire**, et barrière de release rouge jusqu'au H3, comme le prévoit
  l'ADR 0044.

## Contre-épreuves

`tests/test_transition_155_v4.py` vise la transition 0047 et refuse la CLI de la 1.5.0
dans le manifeste comme dans le verrou. `tests/test_cli_toolchains.py` vérifie les pins, la
table des modèles et le refus des reçus sous l'ancienne CLI.
`tests/test_human_resolution.py` refuse une 1.5.5 sous gpt-6.1-sol et une version
antérieure sous gpt-6.2-sol, à l'assemblage et à la résolution humaine.

## Amendement du 22 décembre 2026 : bac à sable sans élévation

Décision de Jo. Le poste de mesure n'a pas de droits d'administrateur : lors d'un essai réel
interrompu, chaque commande de lecture a échoué avec le code Windows 1223 (lancement de
l'assistant d'installation du bac à sable `elevated` annulé). La campagne et le smoke passent
donc `windows.sandbox="unelevated"` (constante `WINDOWS_SANDBOX`). La politique reste
`--sandbox read-only`.

Ce que ce mode change, et qu'il faut accepter avant tout appel modèle :

- les commandes du modèle s'exécutent sous le compte de l'utilisateur, et non sous un compte
  local distinct : la politique `read-only` laisse lire tout ce que ce compte peut lire ;
- une lecture hors de `.agents/skills` est refusée par les contrôles (`unexpected_command`),
  **après coup** : elle n'est pas empêchée, et son contenu a alors déjà été transmis au modèle ;
- les règles de pare-feu du bac à sable appartiennent à l'installation `elevated` : aucun
  blocage réseau équivalent n'est attendu ;
- le fonctionnement de ce mode avec la 0.179.0 sur ce poste n'est pas vérifié à la date de cet
  amendement.

L'octroi de lecture du smoke au groupe `CodexSandboxUsers` (ADR 0014) est conservé tel quel : le
groupe existe sur le poste et l'octroi ne demande pas d'élévation.

## Amendement du 22 décembre 2026 : éléments `tool_call` du mode « code »

Le même essai interrompu montre que la 0.179.0 émet des éléments `tool_call` (`tool: "exec"`)
autour des commandes. `timeline` les classait en `trace_error` : toute session aurait été
refusée. Le catalogue de la CLI impose ce mode à gpt-6.2-sol (`tool_mode: code_mode_only`), qui
prime sur les réglages de fonctionnalités.

`timeline` accepte désormais les seuls outils de `CODE_MODE_TOOLS` : `exec`, avec son début et sa
fin, et `wait`, qui n'émet que sa fin (source au tag `rust-v0.179.0`,
`codex-rs/exec/src/event_processor_with_jsonl_output.rs`). Ils restent des frontières d'outil :
le STOP doit les précéder et le relecteur ne peut en émettre aucune. Tout autre outil reste un
`trace_error`. Contre-épreuves : `tests/test_code_mode_events.py`.

Limites : un appel imbriqué dans le script du mode « code » n'apparaît que s'il a son propre
élément, sans preuve que tous les outils en aient un ; et le contrôle d'entrée prouve que la
commande a rendu le contenu, pas que le script l'a transmis en entier au modèle.

## Amendement du 23 décembre 2026 : lecture d'entrée seule dans son `exec`

Une contre-relecture indépendante de l'amendement précédent a montré qu'une trace où treize
segments d'entrée étaient lus dans un seul `exec` devenait acceptée. Or la sortie d'un `exec` est
plafonnée, par défaut à 10 000 jetons, avant d'atteindre le modèle, et la trace n'en dit rien. La
règle est resserrée dans `timeline` :

- une lecture d'entrée (`SKILL.md`) est le seul outil imbriqué de son `exec` ; sinon
  `trace_error`. La trace ne lie pas un outil à son `exec` : il est attribué au plus ancien `exec`
  non terminé, car la CLI peut en annoncer plusieurs avant de les exécuter un par un, sinon, pour
  une commande, au dernier commencé. Les références et les appels MCP peuvent rester groupés ;
- `wait` exige un `exec` antérieur ; une seconde fin, ou une fin d'un autre outil sous le même
  identifiant, est refusée ;
- un texte visible doit suivre la dernière lecture d'entrée.

La campagne du dépôt applique désormais `timeline` aux 18 cas ; elle l'omettait pour les six cas
hors schéma 2. Les consignes de la campagne et du smoke annoncent la règle (`EXEC_RULE`), et celles
des cas à source officielle demandent d'ouvrir chaque page par son URL (`PAGE_RULE`). Une page ouverte
par référence de résultat, émise avec l'action `other`, est désormais soumise à la liste des sources
officielles ; elle ne suffit toujours pas à prouver l'ouverture d'une page officielle.

Limites, qui précisent celles de l'amendement précédent :

- certains outils imbriqués n'ont **aucun** élément dans la trace : d'après la source au tag
  `rust-v0.179.0`, au moins `write_stdin` et `clock.curr_time`. Seul leur `exec` apparaît ;
- la trace ne prouve toujours pas qu'un script a affiché la sortie qu'il a lue. Une lecture
  « prouvée » signifie : commande réussie, contenu exact, aucun autre outil attribué au même
  `exec` ;
- l'attribution échappe à deux cas, acceptés : une commande sans aucun `exec`, et un appel MCP ou
  web émis par un script après la fin annoncée de son `exec` ;
- si le modèle groupe malgré la consigne, le cas échoue. Aucune session réelle ne dit encore à
  quelle fréquence.

## Amendement du 26 décembre 2026 : retour au bac à sable `elevated`

Remplace l'amendement « bac à sable sans élévation » du 22 décembre, gardé ci-dessus comme
historique. Il n'a servi à aucune mesure : en `unelevated`, le premier poste refusait la lecture des
skills dans le dossier temporaire de la campagne et en altérait les caractères ailleurs. La mesure
change de poste et `WINDOWS_SANDBOX` revient à `windows.sandbox="elevated"`. La politique reste
`--sandbox read-only`.

Essai du 26 décembre 2026 sur le nouveau poste, par `codex sandbox` de la 0.179.0, sans modèle, sur
les skills du commit `9e0f318` :

| Point | Résultat |
|---|---|
| Entrée de `dpo-ct` lue par segments | 13 sur 13 exacts, y compris dans le dossier temporaire de la campagne |
| Écriture dans et hors du dossier de travail | refusée |
| Compte des commandes | compte local distinct (`CodexSandboxOffline`), déjà installé ; aucune demande d'administrateur |
| Une connexion sortante (port 443) | bloquée |
| Fichier témoin du profil de l'utilisateur, hors du dossier de travail | **lu** |

À empêcher avant tout appel modèle, sans se contenter de l'accepter : le bac laisse lire les fichiers
du profil. Des témoins fictifs doivent être refusés depuis le bac avant toute sonde ou campagne. Une
lecture hors de `.agents/skills` est refusée par les contrôles après coup, quand son contenu a déjà
été transmis au modèle. Le blocage réseau des commandes n'y change rien.

Limites : l'essai lance `powershell.exe` directement, alors que la CLI peut choisir un autre
PowerShell en session ; une seule entrée de skill a été relue ; le blocage réseau tient à une seule
connexion. Seule une session réelle dira si la mesure fonctionne dans ce mode.

## Amendement du 26 décembre 2026 : réponse finale et provenance des pages web

Suite de la contre-relecture de `8435bd4`. Deux preuves ambiguës étaient acceptées.

**Réponse finale.** Un fragment de message suffisait à satisfaire la règle « un texte visible suit la
dernière lecture d'entrée ». `timeline` retient désormais le dernier message **terminé** et refuse la
trace si ce message a commencé avant la fin de la dernière lecture d'entrée, si un message inachevé
le suit, si aucun message n'est terminé, ou si sa phase est déclarée et n'est pas `final_answer`. La
0.179.0 n'émet un message qu'une fois terminé ; elle peut lui joindre une phase (`commentary`,
`partial_answer`, `final_answer`), que les modèles ne donnent pas toujours. Une phase absente reste
donc admise : elle est inconnue, pas prouvée finale.

La même règle vaut pour les sources, après la contre-relecture de `af18b2f` : un appel MCP ou web
terminé après le début de la réponse finale donne `trace_error`, même s'il a réussi. Il ne peut pas
étayer un texte déjà rendu. La règle est dans `timeline`, donc commune à la campagne, au smoke et au
harnais externe. La position d'un message dans la trace dit quand la CLI l'a émis, pas quand le modèle
l'a rédigé.

**Pages web.** Le contrôle des hôtes ne lisait que les résultats rendus. `sanitize` marque
maintenant chaque page ouverte `attestee` ou `non_verifiee`, et relève l'hôte demandé :

| Page | Effet pour un cas à source officielle |
|---|---|
| chaque résultat porte une adresse officielle | peut valoir consultation officielle |
| adresse demandée officielle, sans résultat ou avec un résultat sans adresse | non vérifiée : ne vaut pas consultation, ne suffit pas à refuser le cas |
| adresse demandée ou rendue non officielle | `non_official_web_source` |
| aucune adresse connue | `web_source_unverified`, même si une autre page officielle est attestée |

Une liste de résultats absente (`null`) ne fait plus échouer le lanceur du dépôt. Une recherche
(`search`) n'est pas concernée.

Limites : `attestee` dit d'où viennent les résultats rendus par la CLI, pas que leur texte a été lu ni
rendu en entier ; une activation dite prouvée reste une chronologie compatible, comme l'indique
l'amendement du 23 décembre. Aucune session réelle ne dit à quelle fréquence le modèle omet la phase
ou l'adresse. Contre-épreuves : `tests/test_code_mode_events.py`.

## Amendement du 26 décembre 2026 : attribution indécidable et lecture inachevée

Deux défauts relevés par la contre-relecture du 23 décembre, encore présents sur `ef42826`.

**Attribution indécidable.** La CLI n'annonce la fin d'un `exec` qu'une fois la réponse du modèle
entièrement reçue : deux `exec` d'une même réponse peuvent rester ouverts pendant leurs outils, et
une session saine paraît alors grouper ses lectures. Quand plusieurs `exec` sont ouverts et qu'une
lecture d'entrée est en cause, le cas reste refusé, sous le code `trace_undecidable` : il n'est pas
imputé au modèle. Une faute certaine garde `trace_error`. L'incertitude suit chaque attribution : la
fin de l'autre `exec`, avant l'outil suivant, ne rend pas la première certaine (contre-relecture de
`597e282`). Une faute n'est donc dite certaine que si les seules attributions certaines l'établissent.

**Lecture inachevée.** Une lecture d'entrée finie après la fin de son `exec` n'a rien rendu au modèle
sans un `wait` terminé ensuite, avant la réponse finale ; sinon le cas est refusé. La fin d'un `exec`
pouvant être tardive mais jamais anticipée, cet ordre est probant. La trace ne dit toujours pas quel
`exec` un `wait` attend.

Limite ajoutée au contrôle des pages web : une action `search` n'est pas contrôlée. Si la CLI y
groupe l'ouverture d'une page, cette page échappe à la liste des sources officielles. Aucune session
réelle n'a montré la forme de ces actions groupées.

Contre-épreuves : `tests/test_code_mode_events.py`.

## Amendement du 30 décembre 2026 : `-ErrorAction Stop` toléré

La sonde du 30 décembre sur `e1c27b8` a été refusée pour une commande sur 30 : la lecture d'une
référence autorisée, suivie de `-ErrorAction Stop`, sortie identique au fichier figé. La campagne
s'arrête au premier échec. Le lecteur de la campagne retire cette seule suite, placée juste après
`-Encoding utf8`, avant d'appliquer les mêmes contrôles de chemin, de forme et de contenu. Toute
autre valeur, position, abréviation ou répétition reste refusée. La consigne donnée au modèle ne
change pas. Le contrat de lecture du smoke (ADR 0014) n'est pas modifié. La modification crée un
nouveau H1 ; la sonde du 30 décembre ne vaut pas pour lui.

## Points ouverts pour Jo

- **Compatibilité de la 0.179.0** : une session réelle préalable, à autoriser, avant de
  consommer la fenêtre de la campagne.
- **Budget** de la campagne (36 sessions) et du smoke (2 sessions).
- **Mesure Claude** : lot séparé.
- Les autres points ouverts de l'ADR 0044 (pont MCP, clés PISTE, réarmement du harnais sur
  357 lignes, relecture de dpo-ct, six cas non couverts) restent ouverts.
