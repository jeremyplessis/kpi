# Spécification des valeurs obligatoires des listes déroulantes

## Purpose

Garantir en permanence la présence et l'activité des valeurs de référentiel
indispensables au fonctionnement de l'application, et permettre au moteur
de calcul de les résoudre de façon stable même après renommage.

## Requirements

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

### Requirement: Création automatique à l'ouverture de la base

À chaque ouverture de la base, le système SHALL créer toute valeur
obligatoire absente du référentiel et réactiver toute valeur obligatoire
inactive. Ce mécanisme couvre aussi bien une base vierge qu'une base
existante où la valeur aurait manqué ou déjà été retirée.

#### Scenario: Base vierge

- **GIVEN** une base créée pour la première fois, tous les référentiels vides
- **WHEN** la base est ouverte
- **THEN** chaque valeur obligatoire existe, active, dans son référentiel

#### Scenario: Base existante où une valeur obligatoire manque

- **GIVEN** une base existante dont le référentiel `canal` ne contient pas
  « non défini »
- **WHEN** la base est ouverte
- **THEN** « non défini » est créé actif dans `canal`
- **AND** les autres valeurs existantes de `canal` sont inchangées

#### Scenario: Valeur obligatoire précédemment retirée

- **GIVEN** une base existante où « prospect » est présent mais inactif
- **WHEN** la base est ouverte
- **THEN** « prospect » est réactivé (actif), sans création de doublon

### Requirement: Résolution stable des valeurs obligatoires par identité

Le moteur de calcul des KPI et la logique de passage client SHALL résoudre
les valeurs obligatoires par leur identité en base plutôt que par
comparaison de leur nom en dur, de sorte qu'un renommage ultérieur d'une
valeur obligatoire n'altère pas les règles métier (demandes, réponses,
passage client, statuts « client » / « prospect »).

#### Scenario: Calcul des KPI après renommage du statut « prospect »

- **GIVEN** une base où le statut de contact obligatoire « prospect » a été
  renommé « lead »
- **WHEN** les indicateurs sont calculés pour des événements portant ce statut
- **THEN** chaque événement est traité comme portant le statut obligatoire
  « prospect » (résolu par identité, pas par nom)

#### Scenario: Passage client après renommage du statut « client »

- **GIVEN** une base où le statut de contact obligatoire « client » a été
  renommé « cliente »
- **WHEN** une personne passe cliente (date de passage renseignée)
- **THEN** son statut contact devient le statut obligatoire « client » (résolu
  par identité), quel que soit son nom actuel

#### Scenario: Valeur obligatoire absente au moment du calcul

- **GIVEN** une base où l'amorçage n'a pas encore créé une valeur
  obligatoire attendue par le moteur
- **WHEN** le moteur résout cette valeur obligatoire
- **THEN** la résolution échoue explicitement (erreur claire), sans valeur
  silencieusement substituée
