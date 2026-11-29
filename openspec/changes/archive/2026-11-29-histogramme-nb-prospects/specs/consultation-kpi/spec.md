# Delta: consultation-kpi — Histogramme empilé par canal pour NbProspects

## ADDED Requirements

### Requirement: Rendu histogramme empilé par canal pour l'indicateur Nombre de prospects

Lorsque l'indicateur `NbProspects` est sélectionné, le graphique affiché est un histogramme (bar chart Chart.js) dont chaque barre mensuelle est **détaillée par canal** (barres empilées), et non une courbe.

#### Scenario: Sélection de l'indicateur Nombre de prospects

- **WHEN** l'utilisatrice sélectionne l'indicateur `NbProspects` sur `/kpi`
- **THEN** le graphique rendu utilise `type: 'bar'` dans la configuration Chart.js
- **AND** chaque barre correspond à un couple année/mois, empilée par canal (un dataset par canal)
- **AND** `scales.x.stacked` et `scales.y.stacked` valent `true`
- **AND** la légende affiche les canaux (`legend.display: true`)
- **AND** le graphique ne comporte pas de propriétés de courbe (`fill: true`, `tension`, `pointRadius`)
- **AND** la somme des segments d'un mois est identique au total tous canaux confondus de l'ancienne courbe

#### Scenario: Tooltip par canal

- **WHEN** l'utilisatrice survole une part d'une barre mensuelle
- **THEN** le tooltip affiche « canal : valeur » pour ce segment

#### Scenario: Cohérence avec l'indicateur Nombre de demandes

- **WHEN** l'indicateur `NbDemandes` est sélectionné (partage le même bloc de template)
- **THEN** le rendu est identique : histogramme empilé par canal
