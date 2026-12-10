# Spécification delta: Étiquettes colorées pour le type de personne

Capability: `contacts-dossiers`

## MODIFIED Requirements

### Requirement: Liste des dossiers (R7)

La route « / » affiche la liste des dossiers, groupée par date de dernier
événement en ordre décroissant. Chaque groupe affiche la date, une ligne
horizontale, puis les cartes de dossiers de ce groupe, au maximum 3 par
ligne. La pagination limite l'affichage à 5 dates distinctes par page.
Chaque carte affiche : nom de la personne, statut de la personne sous
forme d'étiquette colorée, type et détail de la prestation, état du
dossier. Un clic sur une carte ouvre l'écran du dossier avec la liste de
ses événements, où chaque événement peut être ajouté, modifié ou
supprimé.

#### Scenario: Groupement et tri

- **WHEN** la liste est affichée
- **THEN** les dates de dernier événement apparaissent en ordre
  décroissant, chacune suivie d'une ligne horizontale puis des cartes des
  dossiers de cette date

#### Scenario: Contenu de la carte

- **WHEN** un dossier est affiché
- **THEN** sa carte contient le nom de la personne, son statut sous forme
  d'étiquette colorée, le type et le détail de la prestation et l'état du
  dossier, et ouvre l'écran du dossier au clic

#### Scenario: Pagination par dates

- **WHEN** plus de 5 dates distinctes correspondent aux filtres
- **THEN** seules 5 dates sont affichées par page, avec la pagination
  existante

### Requirement: Étiquette du type de personne (prospect / client)

Le type de la personne (statut dérivé : « prospect » ou « client »)
s'affiche sous forme d'étiquette (badge) dans la liste des dossiers et
dans l'en-tête de l'écran du dossier. La couleur de l'étiquette dépend du
statut et provient exclusivement de la palette de la charte graphique :
« client » en nuances de vert, « prospect » en nuances de jaune. Un
statut inconnu ou vide s'affiche dans une étiquette neutre avec le
libellé « statut inconnu ».

#### Scenario: Prospect dans la liste des dossiers

- **WHEN** la carte d'un dossier dont la personne est « prospect » est
  affichée
- **THEN** le statut apparaît dans une étiquette de classe
  `badge-prospect` portant le libellé « prospect »
- **AND** aucune autre couleur que les nuances de jaune de la palette
  (fond #F1E3A1, bord #DAB941, texte #353F38) n'est utilisée

#### Scenario: Client dans la liste des dossiers

- **WHEN** la carte d'un dossier dont la personne est « client » est
  affichée
- **THEN** le statut apparaît dans une étiquette de classe `badge-client`
  portant le libellé « client »
- **AND** aucune autre couleur que les nuances de vert de la palette
  (fond #E8E6D0, bord #ABA857, texte #475836) n'est utilisée

#### Scenario: Statut dans l'en-tête du dossier

- **WHEN** l'écran du dossier est affiché
- **THEN** l'en-tête porte une étiquette du type de la personne, de la
  même classe de badge que dans la liste (`badge-prospect` ou
  `badge-client`), aux côtés de l'étiquette « État »

#### Scenario: Statut inconnu

- **WHEN** la personne d'un dossier n'a aucun statut dérivé
- **THEN** la carte et l'en-tête du dossier affichent une étiquette au
  style neutre (sans classe de couleur) avec le libellé
  « statut inconnu »

#### Scenario: Cohérence de la charte graphique

- **WHEN** une étiquette de type de personne est affichée
- **THEN** toutes ses couleurs (fond, bordure, texte) appartiennent à la
  palette officielle (jaune #ECD981 et nuances, vert #879675 et nuances,
  vert clair #D1CF95 et nuances, sapin #353F38 et nuances, beige
  #F4F2ED et nuances, bleu #C1D3CE et nuances)
