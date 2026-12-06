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
la liste tient sur une seule page. Chaque barre offre, outre
« ← Précédent » et « Suivant → », un lien « ← Première » vers la
première page — affiché seulement si la page courante n'est pas la
première — et un lien « Dernière → » vers la dernière page —
affiché seulement si la page courante n'est pas la dernière ;
ces liens conservent les filtres actifs. Chaque carte affiche : nom de la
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
  (après le dernier groupe), à l'identique : mêmes liens
  « ← Première » / « ← Précédent » / « Suivant → » / « Dernière → »,
  même indicateur « Page X / Y »

#### Scenario: Liens première et dernière page

- **WHEN** la liste des dossiers s'étend sur plusieurs pages et que
  la page affichée n'est ni la première ni la dernière
- **THEN** chaque barre affiche un lien « ← Première » pointant vers
  la page 1 et un lien « Dernière → » pointant vers la dernière page
- **AND** ces liens conservent les filtres actifs, comme les liens
  « Précédent » et « Suivant »
- **WHEN** la page affichée est la première
- **THEN** le lien « ← Première » est absent de chaque barre
- **WHEN** la page affichée est la dernière
- **THEN** le lien « Dernière → » est absent de chaque barre

#### Scenario: Page unique

- **WHEN** la liste tient sur une seule page (au plus 5 dates
  distinctes)
- **THEN** aucune barre de pagination n'apparaît, ni en haut ni en bas
