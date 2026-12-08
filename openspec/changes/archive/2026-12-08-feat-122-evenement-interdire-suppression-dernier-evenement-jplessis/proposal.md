# Proposal

## Why

Aujourd'hui, supprimer le dernier événement d'un dossier laisse un
dossier vide dans la liste : une carte sans aucun événement, dont la
date de dernier mouvement et le statut n'ont plus de sens. Un dossier
représente une relation suivie avec une personne : il n'existe que par
les événements qui le composent. La suppression de toute la trace
d'échange devrait passer par la suppression du dossier lui-même
(cascade existante, demande 93), pas par la suppression un à un de ses
événements.

## What Changes

- Interdiction de supprimer le dernier événement d'un dossier : un
  dossier DOIT toujours contenir au moins un événement.
- La page de confirmation de suppression
  (`GET /evenements/<id>/supprimer`), ouverte pour un événement qui est
  le seul de son dossier, n'offre plus de bouton « Oui, supprimer » :
  elle explique qu'un dossier doit toujours conserver au moins un
  événement et propose seulement de revenir en arrière.
- Le POST `/evenements/<id>/supprimer` refuse lui aussi la suppression
  du dernier événement d'un dossier (défense en profondeur, même via un
  POST forgé) et ramène l'utilisatrice à l'écran du dossier avec un
  message d'erreur explicite.
- La suppression d'un événement reste possible dès que le dossier
  contient au moins un autre événement ; un événement sans dossier
  reste supprimable (le dossier et ses événements disparaissent
  ensemble dans la suppression en cascade, qui est inchangée).

## Capabilities

### New Capabilities

*(aucune)*

### Modified Capabilities

- `contacts-dossiers` :
  - ajout de l'exigence « Préservation du dernier événement d'un
    dossier » — le dernier événement d'un dossier ne peut pas être
    supprimé, ni depuis la page de confirmation ni par POST direct ;
  - aménagement de l'exigence existante « Suppression en cascade du
    dossier et de ses événements » : la suppression d'un événement
    isolé via l'écran du dossier reste possible **sauf** s'il s'agit
    du dernier événement du dossier.

## Impact

- `src/kpi/bdd/modeles.py` : `SuiviRepository` — comptage des
  événements d'un dossier et refus de suppression du dernier.
- `src/kpi/web/routes.py` : `page_supprimer` (contexte transmis au
  gabarit) et `supprimer_evenement` (refus avec message d'erreur).
- `src/kpi/web/gabarits/confirmation_suppression.html` : variante sans
  bouton de suppression quand l'événement est le dernier de son
  dossier.
- `tests/test_web.py` et `tests/test_bdd.py` : tests du refus
  (page, POST, suppression possible à plusieurs événements,
  événement sans dossier).
- Documentation utilisateur : `documentation/utilisateur/saisie-suivi.md`
  (comportement de la confirmation de suppression pour le dernier
  événement d'un dossier) et éventuellement le guide des dossiers.
