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

### Requirement: Champ Dossier absent du formulaire d'événement

Le formulaire d'événement — ajout (`/evenements`), modification
(`/evenements/{id}/modifier`) et ré-affichage après erreur — ne comporte
pas de champ « Dossier » : le rattachement au dossier n'est pas une
information de saisie. À l'ajout, le dossier est déterminé par le contexte
d'ouverture du formulaire (écran d'un dossier) ou par les règles
automatiques de rattachement (voir la capability `contacts-dossiers`).
À la modification, le dossier stocké de l'événement est conservé tel quel.

#### Scenario: Ajout d'un événement

- **WHEN** l'écran « Nouvel événement » est affiché
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Modification d'un événement

- **WHEN** l'écran « Modifier un événement » est affiché
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Ré-affichage après erreur

- **WHEN** le formulaire est soumis avec une erreur de validation et
  ré-affiché avec les valeurs saisies
- **THEN** aucun champ dossier n'apparaît dans le formulaire

#### Scenario: Ajout depuis l'écran d'un dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert depuis l'écran
  d'un dossier (paramètre `?dossier=N`)
- **THEN** aucun champ dossier n'apparaît dans le formulaire
- **AND** l'événement enregistré est rattaché à ce dossier

#### Scenario: Ajout sans contexte de dossier

- **WHEN** le formulaire « Nouvel événement » est ouvert sans paramètre
  de dossier et enregistré
- **THEN** le rattachement suit les règles automatiques (« Demande » ou
  « Réservation » ouvre un dossier, les autres actions se rattachent au
  dossier ouvert le plus récent de la personne)

#### Scenario: Modification sans changement de dossier

- **WHEN** un événement rattaché à un dossier est modifié (date, action,
  commentaire, etc.)
- **THEN** l'événement reste rattaché au même dossier
- **AND** si l'événement n'était rattaché à aucun dossier, il en reste
  détaché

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

La table `suivi_activite` comporte des index sur `prestation_id`, `canal_id`, `canal2_id`, `provenance_id`, `action_public_id` et `action_photographe_id`. Les colonnes `statut_contact_id` et `detail_prestation_id` n'existent plus (le statut migre vers `personne`, le détail vers la prestation). La création est idempotente (réouverture de la base ne recrée rien).

#### Scenario: Ouverture d'une base existante

- **WHEN** la base est ouverte et ne possède pas encore ces index
- **THEN** les index sont créés
- **AND** une réouverture ultérieure ne change rien (idempotent)

### Requirement: Formulaire d'événement en pleine largeur (90)

L'écran de formulaire d'événement — qu'il s'agisse de l'ajout
(`/evenements`), de la modification (`/evenements/{id}/modifier`) ou
du ré-affichage après erreur de validation — occupe toute la largeur
de l'interface : la carte du formulaire s'étend sur l'ensemble du
conteneur de page (largeur maximale de la charte, 1240 px). Les
grilles internes de champs s'organisent automatiquement sur
plusieurs colonnes selon la largeur disponible. L'ancienne disposition
à deux colonnes (colonne de saisie étroite réservée au formulaire)
n'est plus utilisée : aucune classe `disposition`, `colonne-saisie`
ou `colonne-liste` ne figure dans le rendu de ces écrans.

#### Scenario: Écran de modification en pleine largeur

- **WHEN** l'écran « Modifier un événement » est affiché
- **THEN** la carte du formulaire s'étend sur toute la largeur du
  conteneur de page, et le rendu ne contient ni `class="disposition"`
  ni `colonne-saisie`

#### Scenario: Écran de nouvel événement en pleine largeur

- **WHEN** l'écran « Nouvel événement » est affiché
- **THEN** la carte du formulaire s'étend sur toute la largeur du
  conteneur de page, comme l'écran de modification

#### Scenario: Ré-affichage après erreur

- **WHEN** le formulaire est soumis avec une erreur de validation et
  ré-affiché (statut 400)
- **THEN** la mise en page reste identique : formulaire en pleine
  largeur, bandeaux (succès, info, erreurs) au-dessus de la carte

#### Scenario: Champs répartis sur la largeur

- **WHEN** l'écran du formulaire est affiché sur un écran large
- **THEN** les champs de chaque groupe (`fieldset`) s'affichent
  côte à côte sur plusieurs colonnes (grille `auto-fit` avec largeur
  minimale de 210 px par champ) au lieu de s'empiler en colonne

#### Scenario: Non-régression des autres écrans

- **WHEN** les autres écrans de l'application sont affichés (liste
  des dossiers, écran d'un dossier, consultation des KPI)
- **THEN** leur mise en page est inchangée

<!-- Requirements (amendement du 7 décembre 2026 : demandes 106 et 107 — retour contextuel de l'abandon, puis effacement local de « Tout effacer ») -->

### Requirement: Retour contextuel de l'abandon du formulaire d'événement en modification

Le formulaire de modification d'un événement (route
`/evenements/<id>/modifier`) DOIT ramener l'abandon (« Fermer ») à l'écran
du dossier de l'événement (`/dossier/<id>`), où se trouve la liste des
événements d'où vient l'utilisateurice. Ce retour DOIT être conservé par le
formulaire réaffiché après une erreur de validation, et retomber sur la
liste des dossiers (« / ») si l'événement n'a pas de dossier. « Tout
effacer » n'est plus un abandon : il ne quitte pas le formulaire (exigence
« Effacement local des champs par "Tout effacer" »). Le formulaire d'ajout
n'est pas concerné.

#### Scenario: Abandon depuis la modification d'un événement rattaché

- **WHEN** l'utilisateurice ouvre la modification d'un événement
  rattaché à un dossier (depuis la liste des événements de ce dossier)
  et clique « Fermer »
- **THEN** elle revient à l'écran du dossier (`/dossier/<id>`), où se
  trouve la liste des événements d'où elle vient

#### Scenario: Le lien « Tout effacer » partage le même retour

- **WHEN** le formulaire de modification d'un événement rattaché à un
  dossier est affiché et l'utilisateurice clique « Tout effacer »
- **THEN** le formulaire reste affiché : seuls les six champs de la
  demande et de la réponse sont vidés (« Effacement local des champs
  par "Tout effacer" »), aucune navigation n'a lieu

#### Scenario: Conservation du retour après une erreur de validation

- **WHEN** l'enregistrement de la correction échoue (champ invalide)
  et le formulaire est réaffiché avec les erreurs
- **THEN** le lien « Fermer » pointe toujours vers l'écran du dossier
  de l'événement

#### Scenario: Événement sans dossier

- **WHEN** l'utilisateurice modifie un événement qui n'est rattaché à
  aucun dossier et clique « Fermer »
- **THEN** elle revient à la liste des dossiers (« / »)

#### Scenario: Non-régression du formulaire d'ajout

- **WHEN** l'utilisateurice ouvre le formulaire d'ajout d'un événement
  depuis l'écran d'un dossier puis clique « Fermer »
- **THEN** elle revient à l'écran de ce dossier, comme avant le
  changement

### Requirement: Effacement local des champs par « Tout effacer »

Sur le formulaire d'événement (ajout comme modification), « Tout effacer »
DOIT vider uniquement les champs « Action du contact », « Canal du
contact », « Provenance », « Action de la photographe », « Canal de
réponse » et « Commentaire », sans recharger la page ni quitter le
formulaire. Les autres champs (date, personne, téléphone, email,
prestation, détail), y compris les préremplissages contextuels, DOIVENT
rester inchangés, ainsi que le champ caché « dossier ».

#### Scenario: Effacement sur le formulaire d'ajout depuis un dossier

- **WHEN** l'utilisateurice ouvre « Ajouter un événement » depuis
  l'écran d'un dossier (personne présélectionnée, champs préremplis
  du dernier événement) et clique « Tout effacer »
- **THEN** les six champs (action du contact, canal du contact,
  provenance, action de la photographe, canal de réponse, commentaire)
  sont vidés, sans changement de page
- **AND** la personne, le téléphone, l'email, la date, la prestation
  et le détail restent remplis comme avant le clic

#### Scenario: Effacement sur le formulaire de modification

- **WHEN** l'utilisateurice ouvre la modification d'un événement
  rattaché à un dossier et clique « Tout effacer »
- **THEN** les six champs sont vidés, sans changement de page
- **AND** l'utilisateurice reste sur le formulaire de modification

#### Scenario: Le rattachement au dossier est conservé

- **WHEN** l'utilisateurice clique « Tout effacer » sur le formulaire
  d'ajout ouvert depuis l'écran d'un dossier puis enregistre
  l'événement
- **THEN** l'événement est rattaché à ce dossier (le champ caché
  « dossier » n'a pas été vidé)

#### Scenario: Le lien « Fermer » n'est pas affecté

- **WHEN** « Tout effacer » vide les champs du formulaire
- **THEN** le lien « Fermer » conserve son retour contextuel (écran du
  dossier, ou liste des dossiers sans dossier)

### Requirement: Retour contextuel du refus de suppression d'un événement

La page de confirmation de suppression d'un événement (route
`/evenements/<id>/supprimer`) DOIT ramener le refus de suppression
(« Non, revenir à la saisie ») à l'écran du dossier de l'événement
(`/dossier/<id>`), où se trouve la liste des événements d'où vient
l'utilisateurice. Si l'événement n'est rattaché à aucun dossier, le refus
DOIT retomber sur la liste des dossiers (« / »).

#### Scenario: Refus depuis l'écran d'un dossier

- **GIVEN** un événement rattaché à un dossier
- **WHEN** l'utilisateurice ouvre la confirmation de suppression de cet événement depuis la liste des événements du dossier puis clique sur « Non, revenir à la saisie »
- **THEN** elle est ramenée à l'écran du dossier (`/dossier/<id>`), qui affiche la liste des événements du dossier

#### Scenario: Événement sans dossier

- **GIVEN** un événement rattaché à aucun dossier
- **WHEN** l'utilisateurice ouvre la confirmation de suppression de cet événement puis clique sur « Non, revenir à la saisie »
- **THEN** elle est ramenée à la liste des dossiers (« / »)

#### Scenario: Événement inconnu

- **WHEN** la confirmation de suppression est demandée pour un identifiant d'événement inexistant
- **THEN** la page répond avec une erreur 404, sans afficher de confirmation
