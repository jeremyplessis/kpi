# Proposal

## Why

Le lien « Tout effacer » de l'écran Événement (`saisie.html`) est aujourd'hui
un simple lien de navigation : depuis « dossier / Ajouter un événement » il
ramène à l'écran du dossier (liste des événements), et depuis « dossier /
événements / Modifier » il ramène à la liste des dossiers. L'utilisateurice
s'attend à rester sur le formulaire, avec seulement les champs saisissables
vidés : la navigation est déjà couverte par le lien « Fermer ».

## What Changes

- « Tout effacer » ne quitte plus le formulaire : il vide, sans recharger la
  page, uniquement les champs « Action du contact », « Canal du contact »,
  « Provenance », « Action de la photographe », « Canal de réponse » et
  « Commentaire ».
- Les autres champs (date, personne, téléphone, email, prestation, détail)
  ne bougent pas, y compris les préremplissages contextuels (personne
  présélectionnée, canal/provenance du dernier événement). Le champ caché
  « dossier » est conservé.
- Le comportement est identique sur le formulaire d'ajout et le formulaire de
  modification d'un événement.
- Le lien « Fermer » conserve son retour contextuel issu de la demande 106.
- L'exigence « Retour contextuel de l'abandon du formulaire d'événement en
  modification » est amendée : « Tout effacer » n'est plus un abandon.

## Capabilities

### New Capabilities

- aucune

### Modified Capabilities

- `saisie-suivi` : l'exigence « Retour contextuel de l'abandon du formulaire
  d'événement en modification » est modifiée pour retirer « Tout effacer »
  de l'abandon, et une nouvelle exigence décrit l'effacement local des six
  champs de la demande et de la réponse, sans navigation.

## Impact

- `src/kpi/web/gabarits/saisie.html` : remplacement du lien par un contrôle
  d'effacement local (JavaScript minimal côté client, cohérent avec la
  stack HTMX de l'application).
- `tests/test_web.py` : tests du comportement (marqueurs du contrôle, champs
  visés, absence de navigation).
- `documentation/utilisateur/saisie-suivi.md` et
  `documentation/technique/architecture.md` : mise à jour des descriptions de
  « Tout effacer ».
- Aucun changement de schéma, de route ou de dépendance.
