# Spec Delta

## ADDED Requirements

### Requirement: Accès à la modification d'un événement par clic sur la ligne

Sur l'écran de détail d'un dossier (`/dossier/<id>`), la liste
« Événements du dossier » n'affiche plus de lien « Modifier » en bout
de ligne. Chaque ligne d'événement DOIT être elle-même l'accès à la
modification : un clic n'importe où sur la ligne ouvre le formulaire
de modification de cet événement (`/evenements/<id>/modifier`). La
suppression d'un événement reste proposée dans la colonne d'actions,
et son clic ne DOIT PAS ouvrir la modification.

#### Scenario: Clic sur une ligne d'événement

- **WHEN** l'écran de détail d'un dossier est affiché et
  l'utilisateurice clique n'importe où sur la ligne d'un événement
- **THEN** le formulaire de modification de cet événement s'ouvre,
  prérempli comme avant

#### Scenario: Disparition du lien « Modifier »

- **WHEN** l'écran de détail d'un dossier est affiché
- **THEN** aucune ligne du tableau « Événements du dossier » ne porte de
  lien « Modifier » vers `/evenements/<id>/modifier`
- **AND** chaque ligne porte une icône de suppression 🗑️, lien vers
  `/evenements/<id>/supprimer` avec un `aria-label` du type
  « Supprimer l'événement du <date> »

#### Scenario: Suppression depuis la ligne cliquable

- **WHEN** l'utilisateurice clique l'icône de suppression 🗑️ d'une
  ligne
- **THEN** la suppression suit son cours (confirmation existante) et le
  clic n'ouvre pas le formulaire de modification de l'événement

#### Scenario: Surlignage de l'icône de suppression au survol et au focus

- **WHEN** le pointeur survole l'icône de suppression 🗑️ d'un événement,
  ou qu'elle reçoit le focus clavier (`:focus-visible`)
- **THEN** l'icône présente la pastille de fond jaune (palette
  officielle) et le léger agrandissement, identiques à l'icône
  corbeille d'un dossier
- **AND** hors survol et hors focus, l'icône retrouve son style
  d'origine

### Requirement: Signal visuel et accessibilité de la ligne cliquable

Chaque ligne d'événement cliquable DOIT être signalée comme telle :
curseur pointeur et surlignage net au survol, ainsi qu'au focus clavier
(`:focus-visible`), avec retour à l'état repos hors interaction. La
navigation clavier vers la modification DOIT rester possible depuis
chaque ligne, avec un libellé accessible décrivant l'action. Le reste de
l'écran (en-tête du dossier, icônes ✏️/🗑️ du dossier, formulaire
d'ajout, retours contextuels du formulaire de modification) DOIT rester
inchangé.

#### Scenario: Surlignage au survol et au focus

- **WHEN** le pointeur survole une ligne d'événement, ou qu'une ligne
  reçoit le focus clavier (`:focus-visible`)
- **THEN** la ligne présente un surlignage net et le curseur pointeur
- **AND** hors survol et hors focus, la ligne retrouve son style
  d'origine

#### Scenario: Navigation clavier

- **WHEN** l'utilisateurice atteinte au clavier la ligne d'un événement
  puis valide (touche Entrée)
- **THEN** le formulaire de modification de cet événement s'ouvre

#### Scenario: Abandon du formulaire inchangé

- **WHEN** l'utilisateurice ouvre la modification d'un événement par clic
  sur sa ligne puis clique « Fermer »
- **THEN** elle revient à l'écran du dossier, comme avec l'ancien lien
  « Modifier » (retour contextuel inchangé)
