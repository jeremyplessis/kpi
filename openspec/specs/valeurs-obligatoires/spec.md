# Spécification des valeurs obligatoires des listes déroulantes

## Purpose

Garantir en permanence la présence et l'activité des valeurs de référentiel
indispensables au fonctionnement de l'application, et permettre au moteur
de calcul de les résoudre de façon stable même après renommage.

## Requirements

### Requirement: Valeurs obligatoires définies par référentiel

Le système SHALL garantir un jeu de valeurs obligatoires par
référentiel, couvrant les statuts de contact, les prestations (avec
leur détail obligatoire), les actions, les canaux et les provenances.

#### Scenario: Détail du catalogue des valeurs obligatoires

- **WHEN** le système garantit son jeu de valeurs obligatoires
- **THEN** « client » et « prospect » sont garantis pour le statut
  de contact ; le couple « prestation non définie » (sans détail)
  pour les prestations ; « action non définie » pour les actions
  (utilisée à la fois comme action contact et action photographe) ;
  « canal non défini » pour les canaux ; « provenance non définie »
  pour les provenances
- **AND** le détail « non défini » est garanti pour les prestations,
  valeur décomposée représentant l'absence de détail (voir le
  requirement « Détail obligatoire « non défini » des prestations »)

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

### Requirement: Valeur obligatoire unique sélectionnée par défaut dans les listes de saisie

Sur les écrans de saisie et de modification de dossier (« + Dossier »,
modification d'un dossier) comme d'événement (ajout, modification,
ré-affichage après erreur), toute liste — déroulante ou saisissable —
dont le référentiel possède exactement une valeur obligatoire SHALL
présenter cette valeur par défaut à la place de l'option vide « — ».
La saisie libre d'une autre valeur (138) remplace ce défaut ;
une valeur vide à la soumission retombe toujours sur la valeur
obligatoire.

#### Scenario: Exceptions et valeur stockée

- **WHEN** les listes de ces écrans sont affichées
- **THEN** l'option vide « — » disparaît de ces listes
- **AND** exceptions : « Action du contact » a « Demande » pour
  valeur par défaut ; le Statut, bien que portant deux valeurs
  obligatoires, présente « prospect » par défaut sur le formulaire
  « + Dossier » (et y perd son option « — »)
- **AND** une valeur stockée prime toujours sur le défaut

#### Scenario: Défauts du formulaire « + Dossier »

- **GIVEN** le formulaire « + Dossier » affiché sans valeur saisie
- **THEN** « Prestation » présente « prestation non définie »,
  « Canal du contact » et « Canal de réponse » présentent
  « canal non défini », « Provenance » présente
  « provenance non définie », « Action de la photographe » présente
  « action non définie »
- **AND** « Action du contact » présente « Demande »
- **AND** « Statut » présente « prospect » et ne propose plus
  l'option « — »

#### Scenario: Défauts du formulaire d'événement

- **GIVEN** le formulaire d'ajout d'un événement affiché depuis
  l'écran d'un dossier
- **THEN** « Canal du contact » et « Canal de réponse » présentent
  « canal non défini », « Provenance » présente
  « provenance non définie », « Action de la photographe » présente
  « action non définie »
- **AND** « Action du contact » présente « Demande »
- **AND** aucune de ces listes ne propose l'option « — »

#### Scenario: Défaut en modification sans valeur stockée

- **GIVEN** un événement stocké sans canal du contact
- **WHEN** son formulaire de modification est affiché
- **THEN** la liste « Canal du contact » présente
  « canal non défini »

#### Scenario: La valeur stockée prime sur le défaut

- **GIVEN** un événement stocké avec le canal du contact « Instagram »
- **WHEN** son formulaire de modification est affiché
- **THEN** la liste « Canal du contact » présente « Instagram »,
  pas « canal non défini »

#### Scenario: La saisie libre remplace le défaut, le vide le restaure

- **GIVEN** le formulaire « + Dossier » affiché
- **WHEN** « Canal du contact » reçoit la saisie « Snapchat »
- **THEN** « Snapchat » remplace le défaut « canal non défini » dans
  le champ (et est créée à l'enregistrement, 138)
- **WHEN** « Tout effacer » est activé, ou le champ est vidé puis
  soumis
- **THEN** le champ présente à nouveau « canal non défini », et
  l'événement enregistré porte « canal non défini »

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
porte encore son ancien nom est renommée sur le nom du catalogue, et
toute ligne d'action tiret (« — » ou « - ») est fusionnée dans la
valeur obligatoire « action non définie ».

#### Scenario: Périmètre de la migration

- **WHEN** une base existante est ouverte
- **THEN** toute valeur obligatoire qui porte encore son ancien nom
  (« non définie » / « non défini ») est renommée sur le nom du
  catalogue, identité et suivi conservés
- **AND** toute ligne d'action nommée « — » ou « - » (le tiret du
  classeur d'origine) est fusionnée dans la valeur obligatoire
  « action non définie » — ses événements la référencent désormais,
  la ligne tiret disparaît
- **AND** un renommage libre de l'utilisatrice MUST être respecté :
  seules les valeurs portant encore l'ancien nom sont migrées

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
