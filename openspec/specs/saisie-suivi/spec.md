# Spécification de la saisie du suivi

## Purpose

L'écran de saisie du suivi d'activité garantit l'hygiène des données : les actions sont choisies dans une liste fermée, le formulaire se pré-remplit depuis le dernier événement de la personne, les doublons de personne sont évités par normalisation du nom, et les colonnes de filtre de `suivi_activite` sont indexées pour des calculs de KPI rapides.

## Requirements

### Requirement: Liste fermée pour le référentiel `action` à la saisie web

Lors de l'enregistrement d'un événement via le formulaire web, les champs `action_public` et `action_photographe` doivent contenir une valeur **active** du référentiel `action`. Une valeur inconnue est refusée : le formulaire est réaffiché avec un message d'erreur, aucune ligne n'est enregistrée, aucune valeur n'est créée dans le référentiel. L'import initial depuis le classeur Excel conserve la création automatique des valeurs inconnues.

#### Scenario: Saisie d'une action inconnue

- **WHEN** le formulaire web est soumis avec `action_public = "rdv programmé 20/02"` (valeur absente du référentiel `action`)
- **THEN** aucun événement n'est enregistré
- **AND** le formulaire est réaffiché avec un message « Action inconnue »
- **AND** la table `action` est inchangée (aucune nouvelle ligne)

#### Scenario: Saisie d'une action connue

- **WHEN** le formulaire web est soumis avec `action_public = "Demande"` (valeur active du référentiel)
- **THEN** l'événement est enregistré normalement

#### Scenario: Action retirée de la liste

- **WHEN** une valeur de `action` a été retirée (`actif = 0`) et que le formulaire est soumis avec cette valeur
- **THEN** la saisie est refusée comme une valeur inconnue (seules les valeurs actives sont acceptées)

#### Scenario: Import Excel avec valeur inconnue

- **WHEN** l'import initial rencontre une action absente du référentiel
- **THEN** la valeur est créée dans le référentiel (comportement historique conservé)

### Requirement: Nettoyage des valeurs one-shot du référentiel `action`

Les valeurs du référentiel `action` utilisées par un seul événement et manifestement saisies pour une seule occasion (ex. « rdv programmé 20/02 », « Ghost ») sont retirées de la liste (`actif = 0`). Les événements qui les référencent restent inchangés et continuent d'afficher la valeur.

#### Scenario: Retrait d'une valeur one-shot

- **WHEN** l'utilisatrice retire « rdv programmé 20/02 » depuis l'écran Listes
- **THEN** la valeur passe à `actif = 0` et n'apparaît plus dans les listes déroulantes
- **AND** les événements qui la référencent l'affichent toujours

### Requirement: Pré-remplissage du formulaire pour une personne existante

Quand la page de saisie est ouverte avec `?personne=<nom>` (cas du bouton « nouvelle ligne pour la même personne »), les champs statut, prestation, détail de prestation, canal et provenance sont pré-remplis avec les valeurs du **dernier événement** de cette personne (dernier au sens date puis ordre de saisie). La date vaut aujourd'hui, les actions et le commentaire sont vides.

#### Scenario: Enchaînement sur la même personne

- **WHEN** l'utilisatrice enregistre un événement pour « Alice Grare » puis clique sur « nouvelle ligne pour la même personne »
- **THEN** le formulaire s'ouvre avec `personne=Alice Grare`, et statut/prestation/canal/provenance égaux à ceux du dernier événement d'Alice Grare

#### Scenario: Personne sans événement

- **WHEN** la page de saisie est ouverte avec `?personne=<nom inconnu>`
- **THEN** seul le champ personne est pré-rempli, les autres champs sont vides

#### Scenario: Ouverture normale de la saisie

- **WHEN** la page de saisie est ouverte sans paramètre `personne`
- **THEN** aucun champ n'est pré-rempli (sauf la date = aujourd'hui)

### Requirement: Pas de doublon de personne à la saisie

Deux noms qui ne diffèrent que par la casse, les accents ou les espaces sont considérés comme la même personne. À l'enregistrement, si le nom saisi (normalisé) correspond à une personne active existante, c'est cette personne qui est utilisée ; aucune nouvelle ligne n'est créée dans `personne`. L'utilisatrice est informée par un message (« Personne existante réutilisée »).

#### Scenario: Nom saisi avec casse différente

- **WHEN** le formulaire est soumis avec `personne = "justine têtu"` alors que « Justine Têtu » existe
- **THEN** l'événement est rattaché à la personne « Justine Têtu » existante
- **AND** aucune nouvelle personne n'est créée

#### Scenario: Nouveau nom

- **WHEN** le formulaire est soumis avec un nom sans équivalent normalisé
- **THEN** une nouvelle personne est créée (comportement inchangé)

### Requirement: Index sur les colonnes de filtre de `suivi_activite`

La table `suivi_activite` comporte des index sur `statut_contact_id`, `prestation_id`, `detail_prestation_id`, `canal_id`, `canal2_id`, `provenance_id`, `action_public_id` et `action_photographe_id`. La création est idempotente (réouverture de la base ne recrée rien).

#### Scenario: Ouverture d'une base existante

- **WHEN** la base est ouverte et ne possède pas encore ces index
- **THEN** les index sont créés
- **AND** une réouverture ultérieure ne change rien (idempotent)
