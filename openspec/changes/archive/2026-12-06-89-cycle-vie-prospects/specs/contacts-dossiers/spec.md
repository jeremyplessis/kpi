# Delta: cycle de vie des prospects — passage automatique en « client »

## MODIFIED Requirements

### Requirement: Date de passage client

La table `personne` comporte `date_passage_client` (date ISO, nullable).
Elle est renseignée automatiquement :

- avec la date du premier événement de la personne portant le statut
  « client », et jamais modifiée ensuite ;
- avec la date de fermeture (`dossier.fermeture_date`) du premier
  dossier « abouti » de la personne, et jamais modifiée ensuite. Un
  dossier est abouti s'il est fermé et contient au moins un événement
  avec action photographe « Confirmation » ou « Paiement ».

La date une fois inscrite n'est jamais écrasée, ni par un événement
ultérieur, ni par un autre dossier, ni par la réouverture du dossier.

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
  et aucun de ses dossiers n'est abouti
- **THEN** `date_passage_client` reste NULL

#### Scenario: Passage client par dossier abouti

- **WHEN** un dossier d'une personne « prospect » est fermé (motif
  « Confirmation », fermeture le 2026-09-15) et contient un événement
  avec action photographe « Confirmation » ou « Paiement »
- **THEN** `date_passage_client` vaut "2026-09-15", même si aucun
  événement ne porte le statut « client »

#### Scenario: Dossier abouti d'une personne déjà cliente

- **WHEN** un dossier abouti est fermé pour une personne dont
  `date_passage_client` est déjà renseignée
- **THEN** `date_passage_client` garde sa valeur antérieure

#### Scenario: Dossier fermé sans aboutissement

- **WHEN** un dossier est fermé avec le motif « Refus » ou « Ghost »
  et ne contient aucun événement avec action photographe
  « Confirmation » ni « Paiement »
- **THEN** `date_passage_client` n'est pas renseignée par ce dossier

#### Scenario: Réouverture d'un dossier abouti

- **WHEN** un dossier abouti est rouvert par l'ajout d'un nouvel
  événement
- **THEN** `date_passage_client` reste renseignée (le passage en
  client est définitif)

### Requirement: État et fermeture du dossier (Ghost inclus)

Un dossier est ouvert ou fermé. Un événement avec action publique
« Refus » ferme le dossier avec le motif « Refus ». Un événement avec
action photographe « Confirmation » ou « Paiement » ferme le dossier
avec le motif « Confirmation ». Le bouton « Ghost » ferme le dossier
avec le motif « Ghost ». Tout autre événement ajouté à un dossier
fermé le rouvre (efface le motif et la date de fermeture) ; une
modification d'événement ne rouvre jamais un dossier fermé.

#### Scenario: Fermeture par confirmation

- **WHEN** un événement avec action photographe « Confirmation » est
  ajouté au dossier
- **THEN** le dossier est fermé avec le motif « Confirmation » et la
  date de fermeture est la date de l'événement

#### Scenario: Fermeture par paiement

- **WHEN** un événement avec action photographe « Paiement » est
  ajouté au dossier
- **THEN** le dossier est fermé avec le motif « Confirmation » et la
  date de fermeture est la date de l'événement

#### Scenario: Fermeture ghost manuelle

- **WHEN** le bouton « Ghost » est utilisé sur un dossier ouvert
- **THEN** le dossier est fermé avec le motif « Ghost »

#### Scenario: Réouverture par un nouvel événement

- **WHEN** un événement sans action publique « Refus » et sans action
  photographe « Confirmation » ni « Paiement » est ajouté à un dossier
  fermé
- **THEN** le dossier est rouvert (motif et date de fermeture effacés)

## ADDED Requirements

### Requirement: Statut « client » définitif (cycle de vie prospect → client)

Le statut dérivé d'une personne vaut « client » dès que
`date_passage_client` est renseignée, quel que soit le statut saisi
sur ses événements ultérieurs : le passage en client est définitif.
Sans `date_passage_client`, le statut dérivé reste le statut du
dernier événement connu (comportement inchangé).

#### Scenario: Cliente malgré un dernier événement « prospect »

- **WHEN** une personne a `date_passage_client` renseignée et son
  dernier événement porte `statut_contact = "prospect"`
- **THEN** son statut dérivé affiché est « client »

#### Scenario: Prospect tant qu'aucun passage client

- **WHEN** une personne n'a pas de `date_passage_client` et son
  dernier événement porte `statut_contact = "prospect"`
- **THEN** son statut dérivé affiché est « prospect »

#### Scenario: Étiquettes et charte inchangées

- **WHEN** le statut dérivé d'une personne est affiché (liste des
  dossiers, en-tête de l'écran du dossier)
- **THEN** les classes et couleurs des étiquettes
  (`badge-client`, `badge-prospect`, statut inconnu) sont celles de
  la spécification existante, sans changement

### Requirement: Reprise des données existantes (cycle de vie)

Au démarrage de l'application, après le rattachement des orphelins,
une passe idempotente applique rétroactivement les règles du cycle
de vie :

1. tout dossier ouvert contenant un événement avec action
   photographe « Confirmation » ou « Paiement » est fermé avec le
   motif « Confirmation », daté du premier de ces événements
   (ordre chronologique, puis ordre de saisie) ;
2. toute personne d'un dossier abouti (fermé et contenant un tel
   événement) reçoit `date_passage_client = fermeture_date` du
   dossier si sa date n'est pas déjà renseignée.

Un second démarrage ne modifie rien : les fermetures déjà posées et
les dates déjà inscrites sont conservées.

#### Scenario: Fermeture rétroactive d'un dossier payé

- **WHEN** l'application démarre sur une base contenant un dossier
  ouvert avec un événement action photographe « Paiement »
- **THEN** le dossier est fermé avec le motif « Confirmation » et
  la date de fermeture du premier événement « Confirmation » ou
  « Paiement » du dossier

#### Scenario: Passage client rétroactif

- **WHEN** l'application démarre sur une base contenant un dossier
  abouti fermé (fermeture le 2026-03-10) dont la personne est
  « prospect » sans `date_passage_client`
- **THEN** après la passe, `date_passage_client` de la personne
  vaut "2026-03-10" et son statut dérivé est « client »

#### Scenario: Idempotence de la passe

- **WHEN** l'application démarre une seconde fois sur la même base
- **THEN** aucune fermeture ni date de passage client n'est modifiée

#### Scenario: Dossiers non aboutis ignorés

- **WHEN** la base contient des dossiers ouverts sans événement
  photographe « Confirmation » ni « Paiement », ou fermés avec le
  motif « Refus » ou « Ghost » sans tel événement
- **THEN** la passe ne les ferme pas et ne renseigne pas
  `date_passage_client` de leurs personnes
