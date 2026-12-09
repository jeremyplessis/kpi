# Spec Delta

## ADDED Requirements

### Requirement: Déroulante « Détail » des formulaires de dossier

Les déroulantes « Détail » des formulaires de dossier (création
« + Dossier » et modification) MUST proposer la valeur obligatoire
« non défini » **à la place de l'option vide** : choisir « non défini »
équivaut à ne pas définir de détail, la prestation enregistrée étant
le couple (nom, sans détail).

#### Scenario: Création d'un dossier avec le détail « non défini »

- **WHEN** « + Dossier » est validé avec le nom « Mariage » et le
  détail « non défini »
- **THEN** la prestation du dossier est le couple (« Mariage », sans
  détail)
- **AND** la carte du dossier affiche « Mariage » sans suffixe

#### Scenario: Modification d'un dossier vers « non défini »

- **GIVEN** un dossier dont la prestation est (« Mariage », « Château »)
- **WHEN** la prestation est modifiée avec le nom « Mariage » et le
  détail « non défini »
- **THEN** la prestation du dossier devient (« Mariage », sans détail)
- **AND** l'écran du dossier affiche « Mariage » seul

#### Scenario: L'option vide disparaît au profit de « non défini »

- **WHEN** le formulaire de création ou de modification d'un dossier est
  affiché
- **THEN** la déroulante « Détail » propose « non défini » en première
  option
- **AND** aucune option vide ne subsiste dans cette déroulante

#### Scenario: Re-affichage du formulaire après une erreur

- **GIVEN** une soumission refusée (par exemple téléphone déjà utilisé)
  avec le détail « non défini » choisi
- **WHEN** le formulaire est ré-affiché avec les valeurs saisies
- **THEN** la déroulante « Détail » maintient « non défini » sélectionné
