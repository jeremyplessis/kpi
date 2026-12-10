# Spec Delta

## MODIFIED Requirements

### Requirement: Valeurs obligatoires définies par référentiel

Le système SHALL garantir un jeu de valeurs obligatoires, par référentiel :
« client » et « prospect » pour le statut de contact ; le couple
« prestation non définie » (sans détail) pour les prestations ;
« action non définie » pour les actions (utilisée à la fois comme
action contact et action photographe) ; « canal non défini » pour les
canaux ; « provenance non définie » pour les provenances ; et le
détail « non défini » pour les prestations, valeur décomposée
représentant l'absence de détail (voir le requirement « Détail
obligatoire « non défini » des prestations »).

#### Scenario: Liste des valeurs obligatoires

- **GIVEN** n'importe quelle base (vierge ou existante)
- **THEN** le référentiel `statut_contact` garantit « client » et
  « prospect »
- **AND** le référentiel `prestation` garantit le couple
  (« prestation non définie », sans détail)
- **AND** le référentiel `action` garantit « action non définie »
- **AND** le référentiel `canal` garantit « canal non défini »
- **AND** le référentiel `provenance` garantit
  « provenance non définie »
- **AND** les prestations garantissent le détail « non défini »
  (l'absence de détail)

## ADDED Requirements

### Requirement: Valeur obligatoire unique sélectionnée par défaut dans les listes de saisie

Sur les écrans de saisie et de modification de dossier (« + Dossier »,
modification d'un dossier) comme d'événement (ajout, modification,
ré-affichage après erreur), toute liste déroulante dont le référentiel
possède exactement une valeur obligatoire SHALL présenter cette valeur
sélectionnée par défaut à la place de l'option vide « — », qui MUST
disparaître de ces listes. Exceptions : « Action du contact » a
« Demande » pour valeur par défaut ; le Statut, bien que portant deux
valeurs obligatoires, présente « prospect » par défaut sur le
formulaire « + Dossier » (et y perd son option « — »). Une valeur
stockée prime toujours sur le défaut.

#### Scenario: Défauts du formulaire « + Dossier »

- **GIVEN** le formulaire « + Dossier » affiché sans valeur saisie
- **THEN** « Prestation » sélectionne « prestation non définie »,
  « Canal du contact » et « Canal de réponse » sélectionnent
  « canal non défini », « Provenance » sélectionne
  « provenance non définie », « Action de la photographe »
  sélectionne « action non définie »
- **AND** « Action du contact » sélectionne « Demande »
- **AND** « Statut » sélectionne « prospect » et ne propose plus
  l'option « — »

#### Scenario: Défauts du formulaire d'événement

- **GIVEN** le formulaire d'ajout d'un événement affiché depuis
  l'écran d'un dossier
- **THEN** « Canal du contact » et « Canal de réponse » sélectionnent
  « canal non défini », « Provenance » sélectionne
  « provenance non définie », « Action de la photographe »
  sélectionne « action non définie »
- **AND** « Action du contact » sélectionne « Demande »
- **AND** aucune de ces listes ne propose l'option « — »

#### Scenario: Défaut en modification sans valeur stockée

- **GIVEN** un événement stocké sans canal du contact
- **WHEN** son formulaire de modification est affiché
- **THEN** la liste « Canal du contact » sélectionne
  « canal non défini »

#### Scenario: La valeur stockée prime sur le défaut

- **GIVEN** un événement stocké avec le canal du contact « Instagram »
- **WHEN** son formulaire de modification est affiché
- **THEN** la liste « Canal du contact » sélectionne « Instagram »,
  pas « canal non défini »

#### Scenario: Le Statut de la modification d'un dossier garde « — »

- **GIVEN** le formulaire de modification d'un dossier affiché
- **THEN** la liste « Statut » propose « — » : le vide y signifie
  « ne pas toucher au statut stocké »

#### Scenario: Le défaut du Statut alimente la création

- **WHEN** « + Dossier » est validé sans toucher au champ Statut
- **THEN** la personne créée porte le statut obligatoire
  « prospect » (résolu par identité)

### Requirement: Enregistrement explicite de la valeur par défaut

Quand un formulaire est enregistré avec une liste présentant sa valeur
obligatoire par défaut, le système SHALL stocker cette valeur
explicitement en base (identifiant du référentiel), et non une absence
de valeur NULL.

#### Scenario: Enregistrement sans toucher aux listes

- **WHEN** un événement est enregistré depuis le formulaire d'ajout
  sans modifier « Canal du contact », « Provenance », « Action de la
  photographe » ni « Canal de réponse »
- **THEN** l'événement stocké porte « canal non défini » comme canal
  du contact, « provenance non définie » comme provenance et action
  de la photographe, « canal non défini » comme canal de réponse
- **AND** aucune de ces colonnes n'est NULL

#### Scenario: La valeur obligatoire stockée s'affiche telle quelle

- **GIVEN** un événement stocké avec le canal du contact
  « canal non défini »
- **WHEN** la liste des événements du dossier est affichée
- **THEN** le canal du contact de cet événement s'affiche
  « canal non défini », au même titre que n'importe quelle valeur du
  référentiel

### Requirement: Absence de canal unifiée sous la valeur obligatoire dans les KPI

Dans les tableaux de consultation des KPI, l'absence de canal (colonne
NULL) et la valeur obligatoire « canal non défini » désignent le même
état : le système SHALL les regrouper sous le nom courant de la valeur
obligatoire du référentiel `canal`, résolu par identité. L'étiquette
« (vide) » n'est plus utilisée pour les canaux.

#### Scenario: Regroupement des événements sans canal

- **GIVEN** un événement sans canal (NULL) et un événement portant le
  canal obligatoire, renommé entre-temps « sans canal » dans le
  référentiel
- **WHEN** un indicateur groupant par canal est calculé
- **THEN** les deux événements sont regroupés sous l'étiquette
  « sans canal » (nom courant de la valeur obligatoire)

#### Scenario: Plus d'étiquette « (vide) » pour les canaux

- **GIVEN** un événement sans canal du contact ni canal de réponse
- **WHEN** les indicateurs groupant par canal ou canal de réponse
  sont calculés
- **THEN** aucune ligne « (vide) » n'apparaît : l'absence est portée
  par la valeur obligatoire du référentiel `canal`

### Requirement: Migration des anciens noms et du tiret à l'ouverture de la base

À l'ouverture d'une base existante, le système SHALL migrer l'état
historique vers le catalogue courant : toute valeur obligatoire qui
porte encore son ancien nom (« non définie » / « non défini ») est
renommée sur le nom du catalogue, identité et suivi conservés ; toute
ligne d'action nommée « — » ou « - » (le tiret du classeur d'origine)
est fusionnée dans la valeur obligatoire « action non définie » — ses
événements la référencent désormais, la ligne tiret disparaît. Un
renommage libre de l'utilisatrice MUST être respecté : seules les
valeurs portant encore l'ancien nom sont migrées.

#### Scenario: Ancien nom migré à l'ouverture

- **GIVEN** une base où la valeur obligatoire du canal porte encore
  l'ancien nom « non défini »
- **WHEN** la base est ouverte
- **THEN** la valeur porte « canal non défini », son identité suivie
  est inchangée et aucun doublon n'est créé

#### Scenario: Renommage libre respecté

- **GIVEN** une base où la valeur obligatoire du canal a été renommée
  « N/D » par l'utilisatrice
- **WHEN** la base est ouverte
- **THEN** la valeur porte toujours « N/D », aucune valeur
  « canal non défini » n'est créée

#### Scenario: Fusion du tiret historique

- **GIVEN** une base dont le référentiel `action` contient une ligne
  « - » référencée par des événements (action du contact ou action
  photographe)
- **WHEN** la base est ouverte
- **THEN** ces événements référencent la valeur obligatoire
  « action non définie »
- **AND** la ligne « - » a disparu du référentiel

#### Scenario: L'action obligatoire vaut absence d'action pour les KPI

- **GIVEN** un événement portant « action non définie » en action du
  contact ou en action photographe
- **WHEN** les indicateurs sont calculés (demandes, réponses,
  ghosting, RDV, conversions)
- **THEN** l'événement est traité comme s'il n'avait pas d'action,
  comme le tiret « - » du classeur d'origine : ce n'est ni une
  demande, ni une réponse
