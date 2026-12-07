# Proposal

## Why

Après avoir ouvert un événement pour le modifier (seul point d'entrée :
le lien « Modifier » d'une ligne de la liste « Événements du dossier »
sur l'écran d'un dossier), le lien « Fermer » de l'en-tête du formulaire
ramène à la liste des dossiers (« / ») au lieu de ramener à la liste des
événements d'où vient l'utilisateurice. Le formulaire de modification ne
positionne en effet jamais `dossier_actif`, et le gabarit `saisie.html`
retombe sur son repli (« / »). L'abandon perd le contexte de navigation,
contrairement à ce qui a été fait pour le formulaire de modification
d'un dossier (demande 98, retour contextuel).

## What Changes

- Le lien « Fermer » (et le lien « Tout effacer », qui partage la même
  URL d'abandon) du formulaire de **modification** d'un événement
  (`/evenements/<id>/modifier`) ramène à l'écran du dossier de
  l'événement (`/dossier/<id>`), où se trouve la liste des événements
  d'où l'utilisateurice vient.
- Le ré-affichage après erreur de validation conserve ce retour
  contextuel.
- Si l'événement modifié n'est rattaché à aucun dossier, l'abandon
  retombe sur la liste des dossiers (« / »), comportement inchangé.
- Le formulaire d'**ajout** d'un événement n'est pas concerné : son
  abandon reste contextuel au dossier d'ouverture (« /dossier/<id> »)
  ou à la liste (« / ») comme aujourd'hui.

## Capabilities

### New Capabilities

- aucune

### Modified Capabilities

- `saisie-suivi` : nouvelle exigence sur le retour contextuel de
  l'abandon (« Fermer », « Tout effacer ») du formulaire d'événement en
  modification : l'abandon ramène à la liste des événements du dossier
  de l'événement, y compris après ré-affichage erreur, avec repli sur la
  liste des dossiers si l'événement n'a pas de dossier.

## Impact

- `src/kpi/web/routes.py` : `page_modifier` (contexte du formulaire de
  modification) et `_reafficher_formulaire` (ré-affichage après erreur)
  pour exposer l'URL d'abandon contextuelle au dossier de l'événement.
- `src/kpi/web/gabarits/saisie.html` : en-tête « Fermer » et lien
  « Tout effacer » de l'écran de modification.
- `tests/test_web.py` : tests du lien « Fermer » en modification (dossier
  attaché, événement sans dossier, conservation après erreur).
- Documentation utilisateur (`documentation/utilisateur/saisie-suivi.md`)
  : paragraphe sur l'abandon du formulaire de modification.
