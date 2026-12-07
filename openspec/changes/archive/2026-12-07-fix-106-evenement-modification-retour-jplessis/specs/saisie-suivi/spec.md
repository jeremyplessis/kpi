# Spec Delta

## ADDED Requirements

### Requirement: Retour contextuel de l'abandon du formulaire d'événement en modification

Le formulaire de modification d'un événement (route
`/evenements/<id>/modifier`) DOIT ramener tout abandon (« Fermer »,
« Tout effacer ») à l'écran du dossier de l'événement
(`/dossier/<id>`), où se trouve la liste des événements d'où vient
l'utilisateurice. Ce retour DOIT être conservé par le formulaire
réaffiché après une erreur de validation, et retomber sur la liste
des dossiers (« / ») si l'événement n'a pas de dossier. Le
formulaire d'ajout n'est pas concerné.

#### Scenario: Abandon depuis la modification d'un événement rattaché

- **WHEN** l'utilisateurice ouvre la modification d'un événement
  rattaché à un dossier (depuis la liste des événements de ce dossier)
  et clique « Fermer »
- **THEN** elle revient à l'écran du dossier (`/dossier/<id>`), où se
  trouve la liste des événements d'où elle vient

#### Scenario: Le lien « Tout effacer » partage le même retour

- **WHEN** le formulaire de modification d'un événement rattaché à un
  dossier est affiché
- **THEN** le lien « Tout effacer » pointe, comme « Fermer », vers
  l'écran du dossier de l'événement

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
