# Spec Delta

## ADDED Requirements

### Requirement: Surlignage au survol des boutons d'action d'un dossier

Les icônes de suppression 🗑️ et de modification ✏️ d'un dossier
DOIVENT présenter au survol (et au focus clavier `:focus-visible`)
un surlignage net : pastille de fond arrondie de la palette
officielle — jaune pour la suppression, bleu pour la modification —
et léger agrandissement. Le surlignage s'applique aux icônes des
cartes de la liste des dossiers **et** à celles de l'en-tête de
l'écran de détail d'un dossier. Il n'altère ni le lien principal
d'une carte, ni son liseré, ni ses badges.

#### Scenario: Surlignage au survol de l'icône de suppression d'une carte

- **WHEN** la liste des dossiers est affichée et le pointeur survole
  l'icône corbeille d'une carte
- **THEN** l'icône présente une pastille de fond jaune (palette
  officielle) et apparaît légèrement agrandie
- **AND** le lien principal, le liseré et les badges de la carte
  restent inchangés

#### Scenario: Surlignage au survol de l'icône de modification d'une carte

- **WHEN** le pointeur survole l'icône crayon d'une carte de la
  liste des dossiers
- **THEN** l'icône présente une pastille de fond bleu (palette
  officielle) et apparaît légèrement agrandie
- **AND** le lien principal, le liseré et les badges de la carte
  restent inchangés

#### Scenario: Surlignage des icônes de l'écran de détail d'un dossier

- **WHEN** l'écran de détail d'un dossier (`/dossier/<id>`) est
  affiché et le pointeur survole l'icône corbeille puis l'icône
  crayon de l'en-tête
- **THEN** l'icône corbeille présente la pastille de fond jaune et
  l'icône crayon la pastille de fond bleu, toutes deux légèrement
  agrandies

#### Scenario: Surlignage au focus clavier

- **WHEN** l'utilisatrice navigue au clavier et une icône de
  suppression ou de modification (carte de la liste ou écran de
  détail) reçoit le focus (`:focus-visible`)
- **THEN** la même pastille de surlignage que pour le survol est
  affichée

#### Scenario: Retour à l'état repos

- **WHEN** le pointeur quitte une icône (fin du survol ou perte du
  focus)
- **THEN** l'icône retrouve son style d'origine, sans pastille ni
  agrandissement
