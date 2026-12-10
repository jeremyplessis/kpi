# Delta: dupliquer le paginateur en haut de la liste des dossiers

## MODIFIED Requirements

### Requirement: Liste des dossiers (R7)

La route « / » affiche la liste des dossiers, groupée par date de dernier
événement en ordre décroissant. Chaque groupe affiche la date, une ligne
horizontale, puis les cartes de dossiers de ce groupe, au maximum 3 par
ligne. La pagination limite l'affichage à 5 dates distinctes par page.
La barre de pagination apparaît **en haut et en bas** de la liste,
immédiatement au-dessus du premier groupe de dates et après le
dernier ; les deux barres sont identiques (mêmes liens, mêmes
libellés, même indicateur « Page X / Y ») et sont absentes lorsque
la liste tient sur une seule page. Chaque barre offre quatre
**boutons ronds à icône vectorielle** (type lecteur multimédia),
**toujours tous visibles** sur une liste multi-pages : barre et
triangle vers la gauche (première page), triangle vers la gauche
(page précédente), triangle vers la droite (page suivante), et
triangle et barre vers la droite (dernière page). Un bouton dont
la cible n'existe pas — première/précédente en page 1,
suivante/dernière sur la dernière page — est **grisé et inerte** :
sans `href` (non cliquable, non focusable au clavier) et
`aria-disabled="true"`. Le texte est le **fallback
systématique** : chaque bouton porte un `aria-label` et un `title`
explicites (« Première page », « Page précédente », « Page
suivante », « Dernière page ») et l'icône est décorative
(`aria-hidden`) ; les liens actifs conservent les filtres actifs.
Chaque carte affiche : nom de la
personne, statut de la personne sous forme d'étiquette colorée, type
et détail de la prestation, état du dossier. Un clic sur une carte
ouvre l'écran du dossier avec la liste de ses événements, où chaque
événement peut être ajouté, modifié ou supprimé.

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

#### Scenario: Pagination en haut et en bas

- **WHEN** la liste des dossiers s'étend sur plusieurs pages
- **THEN** la barre de pagination apparaît en haut de la liste (entre
  les filtres et le premier groupe de dates) et en bas de la liste
  (après le dernier groupe), à l'identique : mêmes boutons ronds à
  icône vectorielle selon la position, même indicateur
  « Page X / Y »

#### Scenario: Boutons à icônes vectorielles

- **WHEN** la liste des dossiers s'étend sur plusieurs pages
- **THEN** chaque barre affiche toujours les quatre boutons ronds à
  icône vectorielle — triangle seul pour page précédente / suivante,
  triangle et barre pour première / dernière page
- **AND** chaque bouton porte un `aria-label` et un `title` parmi
  « Première page », « Page précédente », « Page suivante »,
  « Dernière page », l'icône étant décorative (`aria-hidden`)

#### Scenario: Boutons grisés et inertes sans effet

- **WHEN** la page affichée est la première
- **THEN** les boutons « Première page » et « Page précédente »
  sont grisés et inertes sur chaque barre : sans `href`,
  `aria-disabled="true"`
- **WHEN** la page affichée est la dernière
- **THEN** les boutons « Page suivante » et « Dernière page » sont
  grisés et inertes sur chaque barre : sans `href`,
  `aria-disabled="true"`

#### Scenario: Liens première et dernière page

- **WHEN** la liste des dossiers s'étend sur plusieurs pages et que
  la page affichée n'est ni la première ni la dernière
- **THEN** chaque barre affiche un bouton actif vers la page 1
  (« Première page ») et un bouton actif vers la dernière page
  (« Dernière page »)
- **AND** ces liens conservent les filtres actifs, comme les liens
  de page adjacente

#### Scenario: Page unique

- **WHEN** la liste tient sur une seule page (au plus 5 dates
  distinctes)
- **THEN** aucune barre de pagination n'apparaît, ni en haut ni en bas
