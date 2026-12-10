# Filtres de période par défaut Specification

## Purpose

Sur l'écran `/kpi` (et `/kpi/TauxGhosting`), quand aucun paramètre de période n'est présent dans l'URL, les filtres couvrent automatiquement toute la plage des données de la base (du couple (année, mois) le plus ancien au plus récent).

## Requirements

### Requirement: Période par défaut = toute la plage des données

Quand l'URL ne fournit **aucun** des paramètres `annee_debut`,
`mois_debut`, `annee_fin`, `mois_fin`, la page KPI MUST appliquer
comme période toute la plage des événements de la base et MUST
afficher « Toutes les années » / « Tous les mois » dans les
sélecteurs.

#### Scenario: Bornes par défaut sans paramètre

- **WHEN** l'utilisatrice ouvre `/kpi` (ou `/kpi/TauxGhosting`)
  sans aucun paramètre de période dans l'URL
- **THEN** les 4 filtres de période sont vides (« Toutes les
  années » / « Tous les mois »)
- **AND** la période appliquée va du couple (année, mois)
  **minimum** au couple (année, mois) **maximum** des événements de
  la base
- **AND** les sélecteurs HTML affichent « Toutes les années » /
  « Tous les mois » comme sélectionnés
- **AND** les indicateurs sont calculés sur cette plage complète

#### Scenario: Ouverture de /kpi sans paramètre

- **WHEN** l'utilisatrice ouvre `/kpi` sans paramètre de période et la base contient des événements de juin 2024 à janvier 2026
- **THEN** la période appliquée est (2024, 6) → (2026, 1)
- **AND** tous les événements de la base sont pris en compte

#### Scenario: Base vide sans paramètre

- **WHEN** la base ne contient aucun événement et l'URL ne contient aucun paramètre de période
- **THEN** les filtres sont vides et les indicateurs affichent « Aucune donnée disponible pour cette période »
- **AND** aucune erreur n'est levée

#### Scenario: Lien « Effacer les filtres »

- **WHEN** l'utilisatrice clique sur « Effacer les filtres » (lien vers `/kpi` sans paramètre)
- **THEN** la page affiche toute la plage des données (bornes min/max des événements)

### Requirement: Paramètre de période fourni = pas de défaut

Quand l'URL fournit au moins un des quatre paramètres de période, la
page KPI MUST s'en tenir aux paramètres fournis : aucun filtre par
défaut n'est appliqué.

#### Scenario: Période explicite dans l'URL

- **WHEN** l'utilisatrice fournit au moins un des 4 paramètres de
  période dans l'URL
- **THEN** aucun filtre par défaut n'est appliqué
- **AND** seuls les paramètres fournis sont pris en compte

### Requirement: « Toutes les années » / « Tous les mois » explicites = bornes min/max des données

Quand l'URL contient au moins un des 4 paramètres de période et que
les 4 valeurs sont vides, la page KPI MUST appliquer les bornes
min/max des événements (et non la période par défaut des 12 mois
glissants), sélecteurs affichés sur « Toutes les années » /
« Tous les mois ».

#### Scenario: Paramètres présents mais vides

- **WHEN** l'URL contient au moins un des 4 paramètres de période,
  et les 4 valeurs sont vides
  (`annee_debut=&mois_debut=&annee_fin=&mois_fin=`)
- **THEN** la période appliquée va du couple (année, mois)
  **minimum** au couple (année, mois) **maximum** présents dans les
  événements du suivi
- **AND** les indicateurs sont recalculés sur cette plage complète
  (tableau de bord et indicateur sélectionné)
- **AND** les sélecteurs affichent « Toutes les années » /
  « Tous les mois » comme sélectionnés (valeurs vides conservées)
- **AND** la période par défaut des 12 mois glissants n'est PAS
  appliquée

#### Scenario: Application des filtres avec tous les sélecteurs vides

- **WHEN** l'utilisatrice sélectionne « Toutes les années » et « Tous les mois » dans les 4 sélecteurs puis clique sur « Appliquer les filtres »
- **THEN** l'URL est `/kpi?...&annee_debut=&mois_debut=&annee_fin=&mois_fin=`
- **AND** les événements pris en compte vont du couple (année, mois) le plus ancien au plus récent de la base
- **AND** les valeurs des indicateurs reflètent l'intégralité de l'historique

#### Scenario: Bornes partielles vides

- **WHEN** l'URL contient `annee_debut=2025` mais `mois_debut`, `annee_fin`, `mois_fin` vides
- **THEN** le début est (2025, mois minimum des événements de 2025), la fin est le couple (année, mois) maximum des événements
- **AND** aucune période par défaut n'est appliquée

#### Scenario: Base vide avec sélecteurs vides explicites

- **WHEN** la base ne contient aucun événement et l'URL contient les 4 paramètres vides
- **THEN** les indicateurs affichent « Aucune donnée disponible pour cette période »
- **AND** aucune erreur n'est levée (pas de calcul de min/max sur liste vide)

### Requirement: Cohérence page de détail du ghosting

La page de détail du taux de ghosting MUST suivre les mêmes règles de
bornes que la page `/kpi` : des paramètres de période présents mais
vides valent bornes min/max des données.

#### Scenario: Détail du ghosting sans période

- **WHEN** l'utilisatrice ouvre `/kpi/TauxGhosting` avec les 4
  paramètres de période présents mais vides
- **THEN** le même comportement s'applique : bornes min/max des
  données, pas de retour aux 12 mois glissants

### Requirement: Années disponibles dans les sélecteurs

Les sélecteurs d'année de la page KPI MUST ne proposer que les années
présentes dans les données, plus l'option « Toutes les années ».

#### Scenario: Base sans événement

- **WHEN** la base ne contient aucun événement
- **THEN** les sélecteurs d'année affichent uniquement l'option
  « Toutes les années »

### Requirement: « Tous les mois » avec une année sélectionnée

Une année sélectionnée avec « Tous les mois » MUST se résoudre en
toute l'année : janvier (mois 1) côté début, décembre (mois 12) côté
fin.

#### Scenario: Année de début sans mois

- **WHEN** l'année de début est renseignée et le mois de début est
  vide (« Tous les mois »)
- **THEN** le mois de début effectif est 1 (janvier de l'année
  sélectionnée)
- **AND** tous les événements de janvier de cette année sont inclus

#### Scenario: Année de fin sans mois

- **WHEN** l'année de fin est renseignée et le mois de fin est vide
  (« Tous les mois »)
- **THEN** le mois de fin effectif est 12 (décembre de l'année
  sélectionnée)
- **AND** tous les événements de décembre de cette année sont inclus

#### Scenario: Années renseignées des deux côtés

- **WHEN** les années de début et de fin sont renseignées avec
  « Tous les mois » des deux côtés (ex: 2026 → 2026)
- **THEN** la période résolue couvre toute l'année : (année, 1) →
  (année, 12)
- **AND** aucun mois de l'année n'est exclu

#### Scenario: Non-régression — les 4 paramètres vides

- **WHEN** l'URL contient les 4 paramètres de période présents mais vides
- **THEN** les bornes restent le min/max des données (pas de forçage à 1 ou 12)

#### Scenario: Cohérence page de détail du ghosting

- **WHEN** l'utilisatrice ouvre `/kpi/TauxGhosting` avec une année renseignée et « Tous les mois »
- **THEN** la même correction s'applique : toute l'année sélectionnée est couverte
