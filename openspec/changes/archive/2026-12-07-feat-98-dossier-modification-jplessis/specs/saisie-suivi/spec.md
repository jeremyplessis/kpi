# Spec Delta

## ADDED Requirements

### Requirement: Champ Statut absent du formulaire d'événement

Le formulaire d'événement — ajout (`/evenements`), modification
(`/evenements/{id}/modifier`) et ré-affichage après erreur — ne comporte
pas de champ « Statut » : les événements ne portent plus de statut. Le
statut d'une personne se gère sur la personne (formulaire « + Dossier »
à la création, formulaire de modification du dossier ensuite — voir la
capability `contacts-dossiers`).

#### Scenario: Ajout d'un événement

- **WHEN** l'écran « Nouvel événement » est affiché
- **THEN** aucun champ statut n'apparaît dans le formulaire et
  l'événement enregistré ne porte aucun statut

#### Scenario: Modification d'un événement

- **WHEN** l'écran « Modifier un événement » est affiché
- **THEN** aucun champ statut n'apparaît dans le formulaire et
  l'événement modifié ne porte aucun statut

## MODIFIED Requirements

### Requirement: Pré-remplissage du formulaire pour une personne existante

Quand la page de saisie est ouverte avec `?personne=<nom>` (cas du bouton « nouvelle ligne pour la même personne »), les champs prestation (nom et détail du couple), canal et provenance sont pré-remplis avec les valeurs du **dernier événement** de cette personne (dernier au sens date puis ordre de saisie). La date vaut aujourd'hui, les actions et le commentaire sont vides. Aucun champ statut n'est pré-rempli : les événements ne portent plus de statut.

#### Scenario: Enchaînement sur la même personne

- **WHEN** l'utilisatrice enregistre un événement pour « Alice Grare » puis clique sur « nouvelle ligne pour la même personne »
- **THEN** le formulaire s'ouvre avec `personne=Alice Grare`, et prestation (nom et détail)/canal/provenance égaux à ceux du dernier événement d'Alice Grare

#### Scenario: Personne sans événement

- **WHEN** la page de saisie est ouverte avec `?personne=<nom inconnu>`
- **THEN** seul le champ personne est pré-rempli, les autres champs sont vides

#### Scenario: Ouverture normale de la saisie

- **WHEN** la page de saisie est ouverte sans paramètre `personne`
- **THEN** aucun champ n'est pré-rempli (sauf la date = aujourd'hui)

### Requirement: Index sur les colonnes de filtre de `suivi_activite`

La table `suivi_activite` comporte des index sur `prestation_id`, `canal_id`, `canal2_id`, `provenance_id`, `action_public_id` et `action_photographe_id`. Les colonnes `statut_contact_id` et `detail_prestation_id` n'existent plus (le statut migre vers `personne`, le détail vers la prestation). La création est idempotente (réouverture de la base ne recrée rien).

#### Scenario: Ouverture d'une base existante

- **WHEN** la base est ouverte et ne possède pas encore ces index
- **THEN** les index sont créés
- **AND** une réouverture ultérieure ne change rien (idempotent)
