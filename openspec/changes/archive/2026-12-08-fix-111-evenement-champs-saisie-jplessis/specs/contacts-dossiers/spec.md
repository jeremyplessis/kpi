# Spec Delta

## MODIFIED Requirements

### Requirement: Table `dossier` et rattachement des événements

Une table `dossier` regroupe les événements d'une même demande.
`suivi_activite.dossier_id` (nullable) référence le dossier. Règles :

- à l'enregistrement d'une action « Demande » ou « Réservation » sans
  dossier précisé (import initial, rattachement rétroactif) → un
  dossier est créé (date d'ouverture = date de l'événement, prestation =
  prestation de l'événement) et l'événement y est rattaché ;
- à l'enregistrement d'un autre événement sans dossier précisé (import
  initial, rattachement rétroactif) → rattachement au dossier **ouvert**
  le plus récent de la personne (un dossier est ouvert tant qu'aucun de
  ses événements n'a `action_public = "Refus"` ou
  `action_photographe = "Confirmation"`) ;
- si aucun dossier ouvert → `dossier_id` reste NULL ;
- le dossier n'est jamais choisi ni modifié depuis le formulaire
  d'événement : depuis le web, l'ajout n'est possible que depuis l'écran
  d'un dossier et l'événement y est toujours rattaché ; à la
  modification, le `dossier_id` stocké est conservé tel quel.

#### Scenario: Ouverture automatique d'un dossier

- **WHEN** l'import initial enregistre `action_public = "Demande"`,
  prestation = "Mariage", date = 2026-06-28 pour une personne
- **THEN** un dossier est créé (`date_ouverture = 2026-06-28`,
  `prestation_id` = Mariage)
- **AND** l'événement a ce `dossier_id`

#### Scenario: Rattachement au dossier ouvert

- **WHEN** l'import initial enregistre ensuite
  `action_photographe = "Devis"` pour la même personne, sans dossier
  précisé
- **THEN** l'événement est rattaché au dossier ouvert de la personne

#### Scenario: Dossier clôturé par une confirmation

- **WHEN** un événement du dossier porte `action_photographe =
  "Confirmation"`, puis qu'un nouvel import enregistre une « Demande »
  pour la même personne
- **THEN** la nouvelle demande ouvre un **nouveau** dossier (l'ancien
  est clôturé) ; un refus public (`action_public = "Refus"`) clôture aussi

#### Scenario: Pas de dossier ouvert

- **WHEN** un événement sans action de demande est enregistré sans
  dossier précisé pour une personne sans dossier ouvert
- **THEN** `dossier_id` vaut NULL

#### Scenario: Ajout depuis l'écran d'un dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert depuis l'écran
  d'un dossier et enregistré
- **THEN** l'événement est rattaché à ce dossier, même si son action est
  « Demande » ou « Réservation » (aucun nouveau dossier n'est ouvert)

#### Scenario: Modification d'un événement

- **WHEN** un événement existant est modifié
- **THEN** son `dossier_id` stocké est conservé tel quel : la correction
  ne peut ni rattacher l'événement à un autre dossier, ni l'en détacher,
  ni rattacher un événement détaché

#### Scenario: Migration d'une base existante

- **WHEN** la base est ouverte et ne possède ni la table `dossier` ni la
  colonne `dossier_id`
- **THEN** la table est créée et la colonne ajoutée (NULL partout), de
  façon idempotente
- **AND** aucun événement existant n'est modifié
