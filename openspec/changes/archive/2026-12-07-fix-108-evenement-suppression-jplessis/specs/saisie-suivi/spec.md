# Spec Delta

## ADDED Requirements

### Requirement: Retour contextuel du refus de suppression d'un événement

La page de confirmation de suppression d'un événement (route
`/evenements/<id>/supprimer`) DOIT ramener le refus de suppression
(« Non, revenir à la saisie ») à l'écran du dossier de l'événement
(`/dossier/<id>`), où se trouve la liste des événements d'où vient
l'utilisateurice. Si l'événement n'est rattaché à aucun dossier, le refus
DOIT retomber sur la liste des dossiers (« / »).

#### Scenario: Refus depuis l'écran d'un dossier

- **GIVEN** un événement rattaché à un dossier
- **WHEN** l'utilisateurice ouvre la confirmation de suppression de cet événement depuis la liste des événements du dossier puis clique sur « Non, revenir à la saisie »
- **THEN** elle est ramenée à l'écran du dossier (`/dossier/<id>`), qui affiche la liste des événements du dossier

#### Scenario: Événement sans dossier

- **GIVEN** un événement rattaché à aucun dossier
- **WHEN** l'utilisateurice ouvre la confirmation de suppression de cet événement puis clique sur « Non, revenir à la saisie »
- **THEN** elle est ramenée à la liste des dossiers (« / »)

#### Scenario: Événement inconnu

- **WHEN** la confirmation de suppression est demandée pour un identifiant d'événement inexistant
- **THEN** la page répond avec une erreur 404, sans afficher de confirmation
