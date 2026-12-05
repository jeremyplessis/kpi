# Delta: supprimer un dossier depuis la liste des dossiers

## ADDED Requirements

### Requirement: Icône de suppression sur chaque carte de dossier

Chaque carte de dossier de la liste (écran « Dossiers », route « / »)
porte une icône corbeille (🗑️) qui est un lien distinct vers la page
de confirmation de suppression de ce dossier. La carte conserve son
lien principal vers l'écran du dossier et son code couleur de statut
(demande 92) : l'icône n'altère ni le lien principal, ni le liseré,
ni les badges. L'écran d'un dossier porte la même icône, à droite
du nom de la personne dans son en-tête.

#### Scenario: Icône présente sur chaque carte

- **WHEN** la liste des dossiers est affichée avec au moins un dossier
- **THEN** chaque carte affiche une icône corbeille cliquable
  pointant vers `/dossier/<id>/supprimer` pour l'identifiant de
  cette carte
- **AND** chaque icône porte un `aria-label` explicite de la forme
  « Supprimer le dossier de <personne> »

#### Scenario: Le lien principal reste intact

- **WHEN** une carte porte l'icône de suppression
- **THEN** le contenu de la carte reste un lien vers
  `/dossier/<id>` (écran du dossier)
- **AND** l'icône de suppression est un lien frère, dans un
  conteneur unique par carte (pas de lien imbriqué dans un lien)

#### Scenario: Icône présente sur l'écran du dossier

- **WHEN** l'écran d'un dossier (`/dossier/<id>`) est affiché
- **THEN** le nom de la personne dans l'en-tête est suivi d'une
  icône corbeille pointant vers `/dossier/<id>/supprimer`
- **AND** cette icône porte un `aria-label` de la forme « Supprimer
  le dossier de <personne> »

#### Scenario: Dossier inconnu

- **WHEN** l'icône d'un dossier supprimé est suivie (URL
  `/dossier/<id>/supprimer` avec identifiant inexistant)
- **THEN** la réponse est 404

### Requirement: Confirmation obligatoire avant suppression

La suppression d'un dossier passe par une page de confirmation
dediée affichée en GET : elle rappelle la personne, la prestation,
la date d'ouverture, l'état du dossier et le nombre d'événements
qu'il contient, avec un avertissement d'irréversibilité. Aucune
suppression ne s'exécute depuis la liste en un seul clic.

#### Scenario: Page de confirmation

- **WHEN** l'utilisatrice clique sur l'icône corbeille d'un dossier
- **THEN** une page de confirmation affiche la personne, la
  prestation, la date d'ouverture et le nombre d'événements du
  dossier
- **AND** un message indique que la suppression est irréversible
- **AND** un bouton « Oui, supprimer » et un lien « Non, revenir
  aux dossiers » sont proposés

#### Scenario: Annulation

- **WHEN** l'utilisatrice choisit « Non » sur la page de confirmation
- **THEN** elle revient à la liste des dossiers si la confirmation a
  été ouverte depuis la liste, ou à l'écran du dossier si elle a été
  ouverte depuis l'écran de ce dossier
- **AND** le dossier et ses événements sont intacts

### Requirement: Suppression en cascade du dossier et de ses événements

La suppression confirmée (POST `/dossier/<id>/supprimer`) supprime
définitivement le dossier **et tous les événements qui lui sont
rattachés**, dans une même transaction. La personne liée au dossier
est conservée, ainsi que ses autres dossiers et événements. La
requête est soumise à la vérification d'origine (`Origin`) comme
toute écriture.

#### Scenario: Suppression confirmée

- **WHEN** l'utilisatrice confirme la suppression d'un dossier
  contenant des événements
- **THEN** le dossier et tous ses événements sont supprimés de la
  base
- **AND** la personne concernée existe toujours avec ses
  coordonnées
- **AND** l'utilisatrice est redirigée vers la liste des dossiers
  avec un bandeau « Dossier supprimé. »

#### Scenario: Dossier supprimé absent de la liste

- **WHEN** la liste des dossiers est réaffichée après suppression
- **THEN** la carte du dossier supprimé n'apparaît plus, ni dans
  les alertes d'inactivité (comptages recalculés)

#### Scenario: Les autres données sont préservées

- **WHEN** un dossier est supprimé
- **THEN** les autres dossiers de la même personne et les
  événements des autres dossiers sont intacts
- **AND** la suppression d'un événement isolé via l'écran du
  dossier reste possible et inchangée

#### Scenario: Origine invalide

- **WHEN** le POST de suppression arrive avec un en-tête `Origin`
  non autorisé
- **THEN** la requête est rejetée (403) et rien n'est supprimé
