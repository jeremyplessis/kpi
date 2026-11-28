# Delta: consultation-kpi — RDV par canal en camemberts (un par année)

## Purpose

Modifier le type de graphique affiché pour l'indicateur « RDV par canal » (`RdvParCanal`) afin qu'il s'affiche sous forme de camemberts (pie charts), un par année, plutôt qu'en barres groupées.

## Requirements

### Requirement: Un camembert par année pour RdvParCanal

Lorsque l'indicateur sélectionné est `RdvParCanal`, le graphique affiché est un ensemble de camemberts (Chart.js `type: 'pie'`), un par année présente dans la période filtrée.

#### Scenario: Affichage des camemberts

- **WHEN** l'utilisatrice sélectionne l'indicateur « RDV par canal » (`RdvParCanal`)
- **THEN** un camembert est affiché pour chaque année présente dans les données filtrées
- **AND** chaque camembert est de type `pie`
- **AND** chaque part d'un camembert correspond à un canal
- **AND** la valeur de chaque part est le nombre de RDV de ce canal pour cette année

#### Scenario: Une seule année dans la période

- **WHEN** la période filtrée ne couvre qu'une seule année
- **THEN** un seul camembert est affiché

#### Scenario: Plusieurs années dans la période

- **WHEN** la période filtrée couvre plusieurs années (ex: 2024, 2025, 2026)
- **THEN** trois camemberts sont affichés côte à côte, un par année
- **AND** chaque camembert est titré avec son année

#### Scenario: Canaux sans RDV

- **WHEN** un canal n'a aucun RDV sur une année donnée
- **THEN** il n'apparaît pas dans le camembert de cette année

### Requirement: Cohérence visuelle

Chaque camembert utilise la même palette de couleurs que les autres graphiques de l'application (fonction `getRandomColor` existante), avec la même couleur pour un canal donné d'une année à l'autre.

#### Scenario: Couleurs cohérentes entre années

- **WHEN** plusieurs camemberts sont affichés
- **THEN** un même canal a la même couleur dans tous les camemberts
- **AND** deux canaux différents ont des couleurs différentes

### Requirement: Infobulle (tooltip)

L'infobulle affiche le nom du canal et le nombre de RDV correspondant.

#### Scenario: Survol d'une part

- **WHEN** l'utilisatrice survole une part d'un camembert
- **THEN** l'infobulle affiche « <canal> : <nombre> RDV »
