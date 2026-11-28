# Spec Delta: Taux de ghosting affiché en histogramme

## MODIFIED Requirements

### Requirement: Le graphique du taux de ghosting est un histogramme

- **WHEN** l'utilisatrice consulte `/kpi?indicateur=TauxGhosting`
- **THEN** le graphique affiché est de type `bar` (histogramme), pas `line` (courbe)
- **AND** chaque mois est représenté par une barre verticale dont la hauteur correspond au taux de ghosting (%) du mois
- **AND** l'axe Y reste borné entre 0 et 100 %
- **AND** la couleur des barres respecte la charte graphique (vert foncé `rgba(53, 63, 56, ...)`)

#### Scenario: Consultation du taux de ghosting

- **WHEN** l'URL est `/kpi?indicateur=TauxGhosting`
- **THEN** le JavaScript du gabarit instancie `new Chart(ctx, { type: 'bar', ... })` pour le canvas `chartGhosting`
- **AND** le tooltip affiche le taux en pourcentage avec une décimale

#### Scenario: Non-régression des autres indicateurs

- **WHEN** l'utilisatrice consulte un autre indicateur (ex. `TauxConversion`, `NbDemandes`)
- **THEN** le type de graphique de ces indicateurs est inchangé
