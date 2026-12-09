# Spec Delta

## MODIFIED Requirements

### Requirement: Valeurs obligatoires définies par référentiel

Le système SHALL garantir un jeu de valeurs obligatoires, par référentiel :
« client » et « prospect » pour le statut de contact ; le couple
« non définie » (sans détail) pour les prestations ; « non définie » pour les
actions (utilisée à la fois comme action contact et action photographe) ;
« non défini » pour les canaux ; « non définie » pour les provenances ; et le
détail « non défini » pour les prestations, valeur décomposée représentant
l'absence de détail (voir le requirement « Détail obligatoire
« non défini » des prestations »).

#### Scenario: Liste des valeurs obligatoires

- **GIVEN** n'importe quelle base (vierge ou existante)
- **THEN** le référentiel `statut_contact` garantit « client » et « prospect »
- **AND** le référentiel `prestation` garantit le couple (« non définie », sans
  détail)
- **AND** le référentiel `action` garantit « non définie »
- **AND** le référentiel `canal` garantit « non défini »
- **AND** le référentiel `provenance` garantit « non définie »
- **AND** les prestations garantissent le détail « non défini » (l'absence de
  détail)

## ADDED Requirements

### Requirement: Détail obligatoire « non défini » des prestations

Le détail « non défini » est la valeur obligatoire de l'absence de
détail d'une prestation : il n'est **pas** une ligne du référentiel
`prestation` mais l'état « sans détail » des couples (nom, détail).
Il MUST être affiché dans la colonne « Détails » de la section
« Prestations » pour chaque prestation sans détail, et proposé par le
formulaire de correction ; son retrait et son renommage MUST être
refusés.

#### Scenario: Affichage dans la colonne « Détails »

- **GIVEN** la prestation active (« Mariage », sans détail)
- **WHEN** la page `/listes` est affichée
- **THEN** la colonne « Détails » de cette prestation affiche
  « non défini »

#### Scenario: Présence garantie sans prestation

- **GIVEN** une base où seule la prestation obligatoire « non définie »
  existe
- **WHEN** la page `/listes` est affichée
- **THEN** la colonne « Détails » affiche « non défini » pour cette
  prestation

#### Scenario: Correction vers « non défini »

- **GIVEN** la prestation (« Mariage », « Château »)
- **WHEN** l'utilisatrice la corrige avec le détail « non défini »
- **THEN** la prestation devient (« Mariage », sans détail)
- **AND** le détail « Château » ne disparaît pas des autres
  prestations qui le portent

#### Scenario: Jamais renommé ni retiré

- **WHEN** une demande de renommage ou de retrait visant le détail
  « non défini » est soumise
- **THEN** la demande est refusée avec un message d'erreur explicitant
  que « non défini » dénote l'absence de détail
