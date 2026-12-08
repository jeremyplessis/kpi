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
« non défini » pour les canaux ; « non définie » pour les provenances.

#### Scenario: Liste des valeurs obligatoires

- **GIVEN** n'importe quelle base (vierge ou existante)
- **THEN** le référentiel `statut_contact` garantit « client » et « prospect »
- **AND** le référentiel `prestation` garantit le couple (« non définie », sans
  détail)
- **AND** le référentiel `action` garantit « non définie »
- **AND** le référentiel `canal` garantit « non défini »
- **AND** le référentiel `provenance` garantit « non définie »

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
