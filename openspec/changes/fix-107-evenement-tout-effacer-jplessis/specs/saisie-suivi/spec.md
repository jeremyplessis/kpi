# Spec Delta

## MODIFIED Requirements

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

## ADDED Requirements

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
