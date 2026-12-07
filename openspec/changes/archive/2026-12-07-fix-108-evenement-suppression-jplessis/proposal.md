# Proposal

## Why

Depuis la liste des événements d'un dossier, le bouton « Supprimer » d'un
événement ouvre la page de confirmation. Si l'utilisateurice clique sur
« Non, revenir à la saisie », elle est ramenée à la liste des dossiers (« / »)
au lieu de revenir à la liste des événements du dossier d'où elle vient :
elle perd le contexte de navigation qu'elle n'avait pas quitté volontairement.
Ce retour non contextuel contredit le principe déjà retenu pour l'abandon du
formulaire de modification (retour contextuel, demande 106).

## What Changes

- Le lien « Non, revenir à la saisie » de la page de confirmation de
  suppression d'un événement devient contextuel : il ramène à l'écran du
  dossier de l'événement (`/dossier/<id>`), où se trouve la liste des
  événements d'où vient l'utilisateurice.
- Si l'événement n'est rattaché à aucun dossier, le lien ramène à la liste
  des dossiers (« / »), comportement inchangé.

## Capabilities

### New Capabilities

*(aucune)*

### Modified Capabilities

- `saisie-suivi` : ajout d'une exigence « Retour contextuel du refus de
  suppression d'un événement » — le refus de la suppression ramène à la
  liste des événements du dossier de l'événement, ou à la liste des
  dossiers si l'événement n'a pas de dossier.

## Impact

- `src/kpi/web/routes.py` : `page_supprimer` transmet l'identifiant du
  dossier de l'événement au gabarit.
- `src/kpi/web/gabarits/confirmation_suppression.html` : le lien « Non »
  devient contextuel selon le dossier de l'événement.
- `tests/test_web.py` : tests du retour contextuel (dossier rattaché,
  événement sans dossier, événement inconnu en 404 déjà couvert).
- Documentation utilisateur : `documentation/utilisateur/saisie-suivi.md`
  (comportement du bouton « Non » de la confirmation de suppression).
