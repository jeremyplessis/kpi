# Spec Delta

## ADDED Requirements

### Requirement: Valeur obligatoire unique sélectionnée par défaut dans les listes de saisie

Sur les écrans de saisie et de modification de dossier (« + Dossier »,
modification d'un dossier) comme d'événement (ajout, modification,
ré-affichage après erreur), toute liste déroulante dont le référentiel
possède exactement une valeur obligatoire SHALL présenter cette valeur
sélectionnée par défaut à la place de l'option vide « — », qui MUST
disparaître de ces listes. Exception : « Action du contact » a « Demande »
pour valeur par défaut. Une valeur stockée prime toujours sur le défaut.

#### Scenario: Défauts du formulaire « + Dossier »

- **GIVEN** le formulaire « + Dossier » affiché sans valeur saisie
- **THEN** « Prestation » sélectionne « non définie », « Canal du contact »
  et « Canal de réponse » sélectionnent « non défini », « Provenance »
  sélectionne « non définie », « Action de la photographe » sélectionne
  « non définie »
- **AND** « Action du contact » sélectionne « Demande »
- **AND** « Statut » (deux valeurs obligatoires : client et prospect)
  sélectionne « — »

#### Scenario: Défauts du formulaire d'événement

- **GIVEN** le formulaire d'ajout d'un événement affiché depuis l'écran
  d'un dossier
- **THEN** « Canal du contact » et « Canal de réponse » sélectionnent
  « non défini », « Provenance » sélectionne « non définie », « Action
  de la photographe » sélectionne « non définie »
- **AND** « Action du contact » sélectionne « Demande »
- **AND** aucune de ces listes ne propose l'option « — »

#### Scenario: Défaut en modification sans valeur stockée

- **GIVEN** un événement stocké sans canal du contact
- **WHEN** son formulaire de modification est affiché
- **THEN** la liste « Canal du contact » sélectionne « non défini »

#### Scenario: La valeur stockée prime sur le défaut

- **GIVEN** un événement stocké avec le canal du contact « Instagram »
- **WHEN** son formulaire de modification est affiché
- **THEN** la liste « Canal du contact » sélectionne « Instagram », pas
  « non défini »

#### Scenario: L'option « — » reste sur le Statut

- **GIVEN** le formulaire « + Dossier » affiché
- **THEN** la liste « Statut » propose et sélectionne « — », car le
  référentiel `statut_contact` a deux valeurs obligatoires

### Requirement: Enregistrement explicite de la valeur par défaut

Quand un formulaire est enregistré avec une liste présentant sa valeur
obligatoire par défaut, le système SHALL stocker cette valeur explicitement
en base (identifiant du référentiel), et non une absence de valeur NULL.

#### Scenario: Enregistrement sans toucher aux listes

- **WHEN** un événement est enregistré depuis le formulaire d'ajout sans
  modifier « Canal du contact », « Provenance », « Action de la
  photographe » ni « Canal de réponse »
- **THEN** l'événement stocké porte « non défini » comme canal du contact,
  « non définie » comme provenance et action de la photographe, « non
  défini » comme canal de réponse
- **AND** aucune de ces colonnes n'est NULL

#### Scenario: La valeur obligatoire stockée s'affiche telle quelle

- **GIVEN** un événement stocké avec le canal du contact « non défini »
- **WHEN** la liste des événements du dossier est affichée
- **THEN** le canal du contact de cet événement s'affiche « non défini »,
  au même titre que n'importe quelle valeur du référentiel

### Requirement: Absence de canal unifiée sous la valeur obligatoire dans les KPI

Dans les tableaux de consultation des KPI, l'absence de canal (colonne
NULL) et la valeur obligatoire « non défini » désignent le même état :
le système SHALL les regrouper sous le nom courant de la valeur
obligatoire du référentiel `canal`, résolu par identité. L'étiquette
« (vide) » n'est plus utilisée pour les canaux.

#### Scenario: Regroupement des événements sans canal

- **GIVEN** un événement sans canal (NULL) et un événement portant le
  canal « non défini », renommé entre-temps « sans canal » dans le
  référentiel
- **WHEN** un indicateur groupant par canal est calculé
- **THEN** les deux événements sont regroupés sous l'étiquette « sans
  canal » (nom courant de la valeur obligatoire)

#### Scenario: Plus d'étiquette « (vide) » pour les canaux

- **GIVEN** un événement sans canal du contact ni canal de réponse
- **WHEN** les indicateurs groupant par canal ou canal de réponse sont
  calculés
- **THEN** aucune ligne « (vide) » n'apparaît : l'absence est portée
  par la valeur obligatoire du référentiel `canal`
