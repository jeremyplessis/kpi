# Spec Delta

## ADDED Requirements

### Requirement: Champ Dossier absent du formulaire d'événement

Le formulaire d'événement — ajout (`/evenements`), modification
(`/evenements/{id}/modifier`) et ré-affichage après erreur — ne comporte
pas de champ « Dossier » : le rattachement au dossier n'est pas une
information de saisie. À l'ajout, le dossier est déterminé par le contexte
d'ouverture du formulaire (écran d'un dossier) ou par les règles
automatiques de rattachement (voir la capability `contacts-dossiers`).
À la modification, le dossier stocké de l'événement est conservé tel quel.

#### Scenario: Ajout d'un événement

- **WHEN** l'écran « Nouvel événement » est affiché
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Modification d'un événement

- **WHEN** l'écran « Modifier un événement » est affiché
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Ré-affichage après erreur

- **WHEN** le formulaire est soumis avec une erreur de validation et
  ré-affiché avec les valeurs saisies
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Ajout depuis l'écran d'un dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert depuis l'écran
  d'un dossier (paramètre `?dossier=N`)
- **THEN** aucun champ dossier n'apparaît dans le formulaire
- **AND** l'événement enregistré est rattaché à ce dossier

#### Scenario: Ajout sans contexte de dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert sans paramètre
  de dossier et enregistré
- **THEN** le rattachement suit les règles automatiques (« Demande » ou
  « Réservation » ouvre un dossier, les autres actions se rattachent au
  dossier ouvert le plus récent de la personne)

#### Scenario: Modification sans changement de dossier

- **WHEN** un événement rattaché à un dossier est modifié (date, action,
  commentaire, etc.)
- **THEN** l'événement reste rattaché au même dossier
- **AND** si l'événement n'était rattaché à aucun dossier, il en reste
  détaché
