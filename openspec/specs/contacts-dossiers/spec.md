# Spécification des contacts et des dossiers

## Purpose

Structurer les contacts (téléphone, email, passage client daté) et
modéliser les « dossiers » : un dossier regroupe les événements d'une même
demande, du premier contact jusqu'au refus ou à la confirmation (demande
D2). Les coordonnées alimentent le dédoublonnage et la relance ; les
dossiers permettent de tracer chaque demande de bout en bout.

## Requirements

### Requirement: Coordonnées structurées de la personne (téléphone, email)

La table `personne` comporte les colonnes `telephone` et `email` (texte,
nullable). Elles sont renseignées à la création de la personne si le
formulaire les fournit, et modifiables ensuite. Deux personnes ne peuvent
pas partager le même téléphone non vide (unicité partielle : index unique
sur `personne.telephone` où le téléphone n'est ni vide ni NULL).

#### Scenario: Création d'une personne avec coordonnées

- **WHEN** le formulaire de saisie est soumis avec une personne inconnue,
  `telephone = "06 12 34 56 78"`, `email = "a@b.fr"`
- **THEN** la personne est créée avec ces coordonnées

#### Scenario: Personne existante, coordonnées fournies

- **WHEN** le formulaire est soumis pour une personne existante avec un
  téléphone
- **THEN** les coordonnées de la personne ne sont pas modifiées (création
  seule) ; une mise à jour explicite passe par
  `PersonneRepository.definir_coordonnees()`

#### Scenario: Doublon de téléphone

- **WHEN** une personne est créée avec un téléphone déjà porté par une
  autre personne
- **THEN** la création est refusée avec un message clair
  (`TelephoneUtiliseeError` côté dépôt, champ en erreur côté web) et
  rien n'est enregistré

#### Scenario: Migration d'une base existante

- **WHEN** la base est ouverte et ne possède pas les colonnes
  `telephone`/`email`
- **THEN** les colonnes sont ajoutées (NULL partout), de façon idempotente

### Requirement: Table `dossier` et rattachement des événements

Une table `dossier` regroupe les événements d'une même demande.
`suivi_activite.dossier_id` (nullable) référence le dossier. Règles :

- à la saisie d'une action « Demande » ou « Réservation » sans dossier
  précisé → un dossier est créé (date d'ouverture = date de l'événement,
  prestation = prestation de l'événement) et l'événement y est rattaché ;
- à la saisie d'un autre événement sans dossier précisé → rattachement au
  dossier **ouvert** le plus récent de la personne (un dossier est ouvert
  tant qu'aucun de ses événements n'a `action_public = "Refus"` ou
  `action_photographe = "Confirmation"`) ;
- si aucun dossier ouvert → `dossier_id` reste NULL ;
- le dossier reste modifiable manuellement dans le formulaire (liste
  déroulante des dossiers de la personne, dossier ouvert présélectionné).

#### Scenario: Ouverture automatique d'un dossier

- **WHEN** on enregistre `action_public = "Demande"`, prestation =
  "Mariage", date = 2026-06-28 pour une personne
- **THEN** un dossier est créé (`date_ouverture = 2026-06-28`,
  `prestation_id` = Mariage)
- **AND** l'événement a ce `dossier_id`

#### Scenario: Rattachement au dossier ouvert

- **WHEN** on enregistre ensuite `action_photographe = "Devis"` pour la
  même personne, sans dossier précisé
- **THEN** l'événement est rattaché au dossier ouvert de la personne

#### Scenario: Dossier clôturé par une confirmation

- **WHEN** un événement du dossier porte `action_photographe =
  "Confirmation"`, puis qu'on enregistre une nouvelle « Demande » pour la
  même personne
- **THEN** la nouvelle demande ouvre un **nouveau** dossier (l'ancien est
  clôturé) ; un refus public (`action_public = "Refus"`) clôture aussi

#### Scenario: Pas de dossier ouvert

- **WHEN** on enregistre un événement sans action de demande pour une
  personne sans dossier ouvert
- **THEN** `dossier_id` vaut NULL

#### Scenario: Migration d'une base existante

- **WHEN** la base est ouverte et ne possède ni la table `dossier` ni la
  colonne `dossier_id`
- **THEN** la table est créée et la colonne ajoutée (NULL partout), de
  façon idempotente
- **AND** aucun événement existant n'est modifié

### Requirement: Date de passage client

La table `personne` comporte `date_passage_client` (date ISO, nullable).
Elle est renseignée automatiquement avec la date du premier événement de
la personne portant le statut « client », et jamais modifiée ensuite.

#### Scenario: Premier événement client

- **WHEN** on enregistre pour une personne un événement avec
  `statut_contact = "client"` et date = 2026-06-28, alors que
  `date_passage_client` est NULL
- **THEN** `date_passage_client` vaut "2026-06-28"

#### Scenario: Événement client ultérieur

- **WHEN** un autre événement « client » est enregistré le 2026-10-27
- **THEN** `date_passage_client` reste "2026-06-28"

#### Scenario: Personne jamais cliente

- **WHEN** aucun événement de la personne n'a le statut « client »
- **THEN** `date_passage_client` reste NULL
