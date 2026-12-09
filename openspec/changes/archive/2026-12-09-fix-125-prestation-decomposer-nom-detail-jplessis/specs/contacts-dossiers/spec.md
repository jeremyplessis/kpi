# Spec Delta

## ADDED Requirements

### Requirement: Déroulante unique des prestations sur les formulaires de dossier

Les formulaires de dossier (création « + Dossier » et modification)
proposent une **seule déroulante « Prestation »** listant les
prestations actives : chaque prestation y porte un libellé calculé —
« Nom — Détails » si le nom et le détail sont définis, « Nom » seul
sinon (jamais « Nom — non défini »). La valeur choisie MUST être le
couple enregistré sur le dossier ; les déroulantes séparées « Nom » et
« Détail » disparaissent.

#### Scenario: Libellés calculés de la liste

- **GIVEN** les prestations actives (« Séance », « Famille ») et
  (« Mariage », sans détail)
- **WHEN** le formulaire de création ou de modification d'un dossier
  est affiché
- **THEN** la déroulante « Prestation » propose « Séance — Famille »
  et « Mariage »
- **AND** aucune déroulante « Détail » séparée n'apparaît

#### Scenario: Création d'un dossier avec une prestation sans détail

- **WHEN** « + Dossier » est validé avec la prestation « Mariage »
- **THEN** la prestation du dossier est le couple (« Mariage », sans
  détail)
- **AND** la carte du dossier affiche « Mariage » seul

#### Scenario: Modification d'un dossier vers une autre prestation

- **GIVEN** un dossier dont la prestation est (« Mariage », « Château »)
- **WHEN** la prestation est modifiée en « Séance — Famille »
- **THEN** la prestation du dossier devient (« Séance », « Famille »)
- **AND** l'écran du dossier affiche « Séance — Famille »

#### Scenario: Pré-sélection de la prestation courante

- **GIVEN** un dossier dont la prestation est (« Mariage », « Château »)
- **WHEN** le formulaire de modification est affiché
- **THEN** la déroulante « Prestation » sélectionne « Mariage —
  Château »

#### Scenario: Re-affichage du formulaire après une erreur

- **GIVEN** une soumission refusée (par exemple téléphone déjà utilisé)
  avec la prestation « Séance — Famille » choisie
- **WHEN** le formulaire est ré-affiché avec les valeurs saisies
- **THEN** la déroulante « Prestation » maintient « Séance — Famille »
  sélectionnée
