# Delta: consultation-kpi — Histogramme pour NbProspects

## ADDED Requirements

### Requirement: Rendu histogramme pour l'indicateur Nombre de prospects

Lorsque l'indicateur `NbProspects` est sélectionné, le graphique affiché est un histogramme (bar chart Chart.js), et non une courbe.

#### Scenario: Sélection de l'indicateur Nombre de prospects

- **WHEN** l'utilisatrice sélectionne l'indicateur `NbProspects` sur `/kpi`
- **THEN** le graphique rendu utilise `type: 'bar'` dans la configuration Chart.js
- **AND** les données affichées sont les sommes par mois (tous canaux confondus), identiques à celles de la courbe précédente
- **AND** le graphique ne comporte pas de propriétés de courbe (`fill: true`, `tension`, `pointRadius`)

#### Scenario: Cohérence avec l'indicateur Nombre de demandes

- **WHEN** l'indicateur `NbDemandes` est sélectionné (partage le même bloc de template)
- **THEN** le rendu reste cohérent : si NbProspects passe en histogramme, NbDemandes suit le même traitement ou reste inchangé selon la décision produit — **par défaut, les deux indicateurs partagent le même bloc et passent tous deux en histogramme**
