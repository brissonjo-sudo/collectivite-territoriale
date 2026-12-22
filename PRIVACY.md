# Politique de confidentialité — Collectivité territoriale

Dernière mise à jour : 22 décembre 2026

## Responsable et contact

Le plugin **Collectivité territoriale** est édité par le mainteneur du dépôt
public [`brissonjo-sudo/collectivite-territoriale`](https://github.com/brissonjo-sudo/collectivite-territoriale).

Pour toute question relative à la confidentialité, utiliser la
[page de support du dépôt](https://github.com/brissonjo-sudo/collectivite-territoriale/issues)
en demandant, si nécessaire, un canal privé. Ne jamais publier de donnée
personnelle, de secret ou de pièce confidentielle dans une issue publique.

## Objet et périmètre

Le plugin fournit cinq skills d'aide à la décision pour les collectivités
territoriales et un accès optionnel aux serveurs MCP `droit-francais` et
`donnees-publiques`. Les skills
sont des fichiers statiques exécutés par le client de l'utilisateur. Ils
n'exploitent aucune base de données propre et n'ajoutent aucune télémétrie.

Le client utilisé, notamment ChatGPT, Codex ou Claude Code, peut traiter et
conserver la conversation selon les paramètres, la politique et les conditions
du compte de l'utilisateur. Ces traitements sont distincts de ceux du présent
plugin.

## Données traitées

Lorsque seuls les skills locaux sont utilisés, le dépôt du plugin ne reçoit ni
ne conserve la question, les documents ou la réponse de l'utilisateur.

Lorsque le serveur MCP `droit-francais` est activé et appelé, il peut recevoir :

- la requête juridique, les filtres et les identifiants de sources nécessaires
  à la recherche demandée ;
- les textes et métadonnées publics retournés par Légifrance ou Judilibre ;
- les métadonnées techniques nécessaires aux échanges HTTPS et MCP ;
- le jeton OAuth présenté à l'appel et l'identifiant de sujet nécessaire à
  l'authentification et à la prévention des abus.

Lorsque le serveur MCP `donnees-publiques` est activé et appelé, il peut recevoir :

- le nom ou le code d'une commune, un territoire et un jeu de données Insee ;
- un SIREN, un SIRET ou une dénomination d'entreprise ;
- les métadonnées techniques nécessaires aux échanges HTTPS et MCP.

Ce serveur n'a ni compte, ni clé, ni identifiant d'utilisateur. Un entrepreneur
individuel est une personne physique : la réponse le signale et demande un cadrage
par le délégué à la protection des données avant toute réutilisation.

L'utilisateur ne doit transmettre que les informations strictement nécessaires
et doit éviter les noms, coordonnées, pièces confidentielles et autres données
personnelles lorsque la recherche peut être formulée sans elles.

## Finalités

Les données sont traitées pour :

- exécuter la recherche juridique demandée et restituer les sources officielles ;
- restituer les données publiques demandées, avec leur source et leur date ;
- authentifier les accès au serveur MCP `droit-francais` ;
- assurer la sécurité, la disponibilité, le diagnostic et la prévention des abus.

Le mainteneur n'utilise pas les requêtes pour la publicité, le profilage ou
l'entraînement d'un modèle.

## Destinataires et prestataires

Selon les fonctionnalités utilisées, les données nécessaires peuvent être
traitées par :

- le fournisseur du client conversationnel choisi par l'utilisateur ;
- Auth0/Okta pour l'authentification du serveur MCP `droit-francais` ;
- Render Services, Inc. pour l'hébergement des deux serveurs MCP ;
- PISTE/DILA pour Légifrance ;
- PISTE et la Cour de cassation pour Judilibre ;
- l'Insee, la DINUM et Etalab pour les données publiques.

Les clés PISTE restent côté serveur. Elles ne sont ni demandées à l'utilisateur
ni incluses dans les réponses.

## Conservation

Le plugin statique ne possède aucun stockage propre et ne conserve aucune
requête. Le serveur MCP `droit-francais` ne conserve pas les requêtes ou les résultats dans une
base de données. Son journal métier peut conserver le nom de l'opération,
l'état, la durée et, pour un appel réussi, une empreinte pseudonymisée du sujet
authentifié ; il exclut les arguments, résultats, identifiants bruts, jetons et
secrets.

Le serveur MCP `donnees-publiques` n'écrit rien sur disque ni en base. Les réponses
des sources et les adresses de requête, qui contiennent la saisie, restent en mémoire.
Elles ne sont plus réutilisées après 24 heures pour les communes et les statistiques,
1 heure pour les entreprises, mais ne sont effacées qu'à la demande identique suivante,
à l'atteinte d'un plafond ou au redémarrage du serveur.
Ses journaux ne contiennent aucun SIREN ni SIRET en clair, ni aucune réponse.

À la date de la présente politique, les journaux de l'hébergeur Render sont
conservés sept jours pour l'espace utilisé. Les fournisseurs du client et de
l'authentification peuvent conserver séparément leurs propres journaux selon
leurs politiques et les paramètres du compte de l'utilisateur.

La politique détaillée et tenue à jour du serveur MCP `droit-francais` est disponible dans le
dépôt [`droit-francais-skill`](https://github.com/brissonjo-sudo/droit-francais-skill/blob/main/docs/privacy-policy.md).

## Choix et droits des utilisateurs

L'utilisateur peut désactiver l'un ou l'autre serveur MCP et continuer à utiliser les skills
en mode dégradé. Dans ce cas, le plugin doit signaler qu'une référence ou sa
vigueur n'a pas pu être vérifiée et ne doit pas inventer de source.

Lorsque le RGPD ou la loi Informatique et Libertés s'applique, une personne peut
demander l'accès, la rectification, l'effacement ou la limitation de ses
données et, selon la base juridique, s'opposer au traitement. Elle peut aussi
saisir la [CNIL](https://www.cnil.fr/). Une demande portant sur le compte, la
conversation ou l'authentification peut devoir être adressée directement au
fournisseur concerné.

## Sécurité et mises à jour

Les échanges avec les serveurs MCP utilisent HTTPS. Les secrets d'accès restent
dans l'environnement du serveur et ne sont pas distribués avec le plugin.

Cette politique peut évoluer si le fonctionnement, les prestataires ou les
durées de conservation changent. Sa date de mise à jour est indiquée en tête du
document.
