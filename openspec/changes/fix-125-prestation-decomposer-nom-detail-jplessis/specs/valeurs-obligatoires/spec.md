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
- **AND** la liste des détails de prestation garantit « non défini »

## ADDED Requirements

### Requirement: Détail obligatoire « non défini » des prestations

Le détail « non défini » est une valeur obligatoire de la liste des
détails de prestation : il représente l'état « sans détail » des couples
(nom, détail) et n'est **pas** une ligne du référentiel `prestation`.
Il MUST être en permanence proposé par la liste « Détails de
prestation » de la page « Listes » (en première position, badge
« obligatoire ») et par les déroulantes de détail des formulaires. Son
retrait et son renommage MUST être refusés.

#### Scenario: Présence garantie sur la page des listes

- **GIVEN** une base vierge, sans aucun couple de prestation
- **WHEN** la page `/listes` est affichée
- **THEN** la liste « Détails de prestation » contient « non défini »,
  en première position, marqué obligatoire

#### Scenario: Retrait refusé

- **WHEN** le retrait du détail « non défini » est demandé, y compris
  par une requête forgée hors interface
- **THEN** le retrait est refusé avec un message d'erreur explicitant
  que la valeur est obligatoire pour le fonctionnement
- **AND** les prestations sans détail restent utilisables et
  consultables

#### Scenario: Renommage refusé

- **WHEN** le renommage du détail « non défini » est demandé
- **THEN** la demande est refusée avec un message d'erreur explicitant
  que « non défini » dénote l'absence de détail et ne se renomme pas

#### Scenario: Compteur d'utilisation de l'absence de détail

- **GIVEN** un dossier référençant la prestation (« Mariage », sans
  détail)
- **WHEN** la page `/listes` est affichée
- **THEN** le compteur d'utilisation du détail « non défini » retourne
  au moins 1
