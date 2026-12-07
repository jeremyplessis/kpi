# Spec Delta

## MODIFIED Requirements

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
- le dossier n'est jamais choisi ni modifié depuis le formulaire
  d'événement : à l'ajout, l'événement est rattaché au dossier de son
  contexte d'ouverture (écran d'un dossier), ou aux règles automatiques
  ci-dessus sans contexte ; à la modification, le `dossier_id` stocké est
  conservé tel quel.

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
