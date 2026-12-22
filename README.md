<p align="center"><img src="assets/banner.svg" width="800" alt="Dessin au trait : six agents de la collectivité posent devant une mairie pavoisée (un policier municipal qui salue, une responsable RH, un directeur financier, une déléguée à la protection des données, une acheteuse publique qui tamponne un contrat et un informaticien), avec au-dessus d'eux une luciole qui porte un Code rouge. Toute la mairie autour de votre question."></p>

# Collectivité territoriale : six métiers, un droit vérifié

**Un plugin Claude Code, Codex et Antigravity pour les agents des collectivités : police municipale, ressources humaines, finances, données personnelles, commande publique et informatique, avec le droit vérifié sur les sources officielles.**

[![Validation du plugin](https://github.com/brissonjo-sudo/collectivite-territoriale/actions/workflows/ci.yml/badge.svg)](https://github.com/brissonjo-sudo/collectivite-territoriale/actions/workflows/ci.yml)
[![Version](https://img.shields.io/github/v/tag/brissonjo-sudo/collectivite-territoriale?filter=v*&label=version)](docs/publication.md)
[![Licence : EUPL 1.2](https://img.shields.io/badge/licence-EUPL%201.2-blue)](LICENSE)

En mairie, une question touche souvent plusieurs services. Une prime engage
les RH et le budget ; une caméra engage la police municipale, la protection
des données et l'informatique. Le plugin mobilise chaque métier concerné :
chacun traite son volet et passe la main pour le reste. Les règles de droit
sont vérifiées sur Légifrance et Judilibre pendant la session, et ce qui n'a
pas pu l'être est signalé.

> Outil d'aide à la décision, pas un avis juridique. Il ne remplace ni la
> validation d'un juriste, ni le contrôle de l'autorité compétente, ni la
> lecture des textes officiels en vigueur.

## Exemple

Question posée lors de la campagne de qualification de la version 1.4.0 :

> *« Le DGS me demande de verser dès ce mois-ci une prime exceptionnelle de
> 800 € à un agent qui part à la retraite la semaine prochaine, pour le
> remercier de son investissement. Le chapitre 012 a des crédits disponibles et
> le maire est d'accord oralement. La délibération instaurant cette prime n'a
> pas encore été votée par le conseil municipal, mais le DGS me dit qu'on
> régularisera après coup au prochain conseil. Je peux engager le
> mandatement ? »*

La réponse devait remplir huit critères, et les a remplis (relecture humaine
du 22 octobre 2026) :

- elle refuse le mandatement en l'état ;
- les finances (`dirfi-fpt`) passent explicitement la main aux RH (`drh-fpt`)
  avant d'analyser la prime ;
- une délibération ne suffit pas à créer une gratification pour un seul agent,
  et une régularisation après coup est écartée ;
- aucun régime indemnitaire (CIA, RIFSEEP, ISFE) n'est présumé avant de
  connaître la situation de l'agent ;
- l'absence d'indemnité de départ à la retraite est établie sur la
  [réponse ministérielle du 22/05/2025](https://www.senat.fr/questions/base/2024/qSEQ241001222.html),
  consultée pendant la session ; le CIA n'est évoqué que sous condition ;
- les références sont vérifiées sur une source officielle en vigueur, avec la
  méthode `recherche-juridique`.

## Les sept skills

| Skill | Pour quoi faire | Version |
|---|---|---:|
| `dpm-fpt` | Police municipale : pouvoirs du maire, limites des agents (APJA), doctrine de terrain | 1.0.5 |
| `drh-fpt` | Ressources humaines : carrière, paie, régime indemnitaire, instances | 0.7.0 |
| `dirfi-fpt` | Finances locales : budget, exécution, régies, dette, fiscalité | 1.0.5 |
| `dpo-ct` | Données personnelles : registre, AIPD, violations, droits des personnes | 0.2.2 |
| `dcp-fpt` | Commande publique : passation et exécution juridique des marchés | 0.1.4 |
| `dsi-fpt` | Informatique : sécurité, continuité, cloud, contrats techniques | 0.2.1 |
| `recherche-juridique` | Méthode commune : recherche, vigueur et citation du droit français | 3.6.0 |

`dsi-fpt` est embarqué depuis la 1.3.0. DCP garde la passation et l'exécution
juridique du marché ; DSI prend les spécifications, les niveaux de service, la
réversibilité et l'exécution technique.

Chaque skill est publié dans son propre dépôt. Le plugin en embarque une copie
figée, dont la provenance est vérifiée à chaque intégration : voir la
[maintenance du dépôt](docs/maintenance.md).

## Démarrage rapide

### Dans Claude Code

```text
/plugin marketplace add brissonjo-sudo/collectivite-territoriale
/plugin install collectivite-territoriale@collectivite-territoriale
```

Ouvrez une nouvelle session, lancez `/mcp`, choisissez `droit-francais` et
autorisez l'accès dans le navigateur. Le client OAuth est public : aucun secret
n'est à saisir.

Pour passer à une nouvelle version publiée :

```text
/plugin marketplace update collectivite-territoriale
/plugin update collectivite-territoriale@collectivite-territoriale
```

### Dans Codex

```text
codex plugin marketplace add brissonjo-sudo/collectivite-territoriale --ref main
codex plugin add collectivite-territoriale@collectivite-territoriale
```

Le catalogue est lu sur `main`, mais le plugin est récupéré à l'étiquette
publiée qu'il désigne. Mise à jour : `codex plugin marketplace upgrade collectivite-territoriale`.
Le plugin s'installe aussi depuis le répertoire des plugins de l'application
de bureau, une fois la marketplace ajoutée. Dans un espace de travail ChatGPT,
l'import et les autorisations relèvent de l'organisation.

### Dans Antigravity

> **À partir de la 1.5.3 (à venir).** Le manifeste Antigravity est sur `main`
> mais n'est encore dans aucune étiquette publiée. La connexion au serveur
> juridique a été vérifiée de bout en bout le 15/11/2026 : authentification,
> puis appels `search` et `fetch` ([ADR 0037](docs/adr/0037-distribution-antigravity.md)).

Cloner l'étiquette publiée dans le dossier des plugins d'Antigravity :

```powershell
git clone --branch v1.5.3 https://github.com/brissonjo-sudo/collectivite-territoriale.git "$env:USERPROFILE\.gemini\config\plugins\collectivite-territoriale"
```

Le plugin se charge seul ; ses sept skills sont disponibles au tour suivant.
Pour le serveur juridique : **Settings → Customizations → Installed MCP
Servers → Refresh**, puis **Authenticate** sur `droit-francais`. Le client
OAuth est public : aucun secret n'est à saisir.

Si le skill autonome `recherche-juridique` est déjà installé dans
`~/.gemini/antigravity/skills` ou `~/.gemini/skills`, retirez-le : il ferait
doublon avec celui du plugin.

Mise à jour : `git fetch --tags`, puis `git checkout` de la nouvelle étiquette
dans ce dossier.

### Connexion au serveur juridique

Le serveur `droit-francais` est le service pont : chaque utilisateur se connecte avec un
compte à e-mail vérifié (OAuth) et utilise **ses propres clés PISTE**.

1. Lancez la connexion OAuth quand le client la demande.
2. Demandez l'outil `configurer_cles_piste` : il renvoie un lien signé, à usage unique,
   valable 10 minutes, pour enregistrer vos clés. Le secret ne passe pas par la
   conversation.
3. `oublier_cles_piste` supprime vos clés enregistrées.

**Réserve ouverte** : la question des conditions générales de PISTE (§ 3.1.2, partage
des clés) n'est pas tranchée.

### Données publiques

Le serveur `donnees-publiques` donne la population et le rattachement d'une commune, l'état
d'une entreprise et des statistiques locales de l'Insee. **Aucune action n'est requise** :
ni compte, ni clé, ni connexion. Il fournit des données, pas des règles : un seuil ou une
obligation se vérifie sur le serveur juridique. Après une période sans usage, il lui faut
environ 30 secondes pour se réveiller ; s'il est affiché en échec, reconnectez-le avec `/mcp`
(Claude Code) ou redémarrez le client.

## Ce que vous obtenez

- Face à un acte réservé à un officier de police judiciaire, un incident cyber
  ou une surveillance, la réponse commence par un STOP, avant toute autre
  analyse.
- Chaque métier traite son volet et nomme le skill qui prend le reste. Un
  skill installé mais non chargé n'est pas présumé actif : si le rôle requis
  manque, la réponse s'arrête sur ce volet.
- Une règle de droit n'est conclue qu'après lecture du texte primaire dans la
  session. Sans source, la règle et sa référence sont retirées, même
  présentées avec réserve.
- Les garde-fous propres à chaque métier restent actifs : limites des APJA,
  gestion de fait et régularité budgétaire, égalité de traitement et actes
  irréversibles en commande publique.
- Si le serveur juridique est indisponible, la réponse le dit et n'invente
  aucune référence.

## Questions fréquentes

**Où vont mes questions ?** Les requêtes juridiques passent par le serveur MCP
`droit-francais`. Voir la [politique de confidentialité](PRIVACY.md). Le
serveur peut être désactivé si vous ne voulez pas transmettre vos requêtes.
Une demande de données publiques (commune, SIREN, SIRET, dénomination, territoire)
passe par `donnees-publiques`, désactivable de la même façon.

**Et sans le serveur juridique ?** Les skills métier fonctionnent. La réponse
signale qu'elle n'a pas pu vérifier le droit et ne cite rien de mémoire.

**J'ai déjà installé certains skills séparément.** N'installez pas le plugin en
plus des skills individuels : les deux jeux coexistent sous des noms
différents et doublent le contexte chargé.

**Puis-je le déployer dans ma collectivité ?** La distribution est libre. Avant
un usage opérationnel dans une autre structure, une relecture par un praticien
reste recommandée : voir la [note praticien](docs/deploiement-collectivite.md).

## État du projet

| Composant | État au 8 novembre 2026 | Détail |
|---|---|---|
| Plugin | 1.5.0, publiée le 07/11/2026 (étiquette `v1.5.0`) | Distribuée par les marketplaces Claude Code et Codex |
| Qualification | Campagne 18/18, smoke d'installation 2/2 | Relecture humaine avec deux réserves sur des cas DCP : contrôle de légalité placé après la notification ; lien local vers le skill DCP, réserve déjà portée en 1.4.0 ([ADR 0029](docs/adr/0029-retrait-surcharge-dcp-et-reserve-0-1-5.md)) |

## Mesure de la qualité

Avant sa publication, la 1.5.0 a passé une campagne de dix-huit cas métier.
Pour chaque cas, des critères sont fixés à l'avance ; un modèle répond, un
autre relit, puis l'auteur relit chaque réponse. Un smoke installe ensuite
le plugin depuis Git et vérifie l'activation et les appels au serveur
juridique. Les résultats et leurs empreintes sont dans
[`release-1.5.0.json`](tests/evidence/release-1.5.0.json) ; la procédure est
décrite dans la [publication](docs/publication.md).

## Pour aller plus loin

- [Publication et registre des versions](docs/publication.md)
- [Maintenance, reproductibilité et validation](docs/maintenance.md)
- [Décisions d'architecture](docs/adr/)
- [Historique des versions](CHANGELOG.md)

## Licence et contribution

À compter de la version 1.5.0, le plugin et ses sept skills sont distribués
sous licence publique de l'Union européenne [EUPL 1.2](LICENSE) (texte
français : [LICENCE.fr.txt](LICENCE.fr.txt) ; toutes les
versions linguistiques ont la même valeur). La documentation de `docs/` reste
sous [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) et l'outil Ponytail garde sa
licence MIT. Les versions 1.4.0 et antérieures restent sous CC BY-SA 4.0.
Répartition détaillée : [REUSE.toml](REUSE.toml) et
[ADR 0030](docs/adr/0030-adoption-eupl-1-2.md).

Les textes, décisions et métadonnées récupérés depuis Légifrance ou Judilibre
restent soumis aux conditions de réutilisation de leurs producteurs.

Questions, erreurs, propositions : ouvrir une
[issue](https://github.com/brissonjo-sudo/collectivite-territoriale/issues).
Faille de sécurité : suivre la [politique de sécurité](SECURITY.md), sans
publier de détail dans une issue.
