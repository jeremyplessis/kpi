# Spec Delta: Taux de ghosting affiché en histogramme

## MODIFIED Requirements

### Requirement: Le graphique du taux de ghosting est un histogramme

- **WHEN** l'utilisatrice consulte `/kpi?indicateur=TauxGhosting`
- **THEN** le graphique affiché est de type `bar` (histogramme), pas `line` (courbe)
- **AND** chaque mois est représenté par une barre verticale dont la hauteur correspond au taux de ghosting (%) du mois
- **AND** l'axe Y reste borné entre 0 et 100 %
- **AND** la couleur des barres est le jaune foncé de la charte graphique `rgba(218, 185, 65, ...)` (#DAB941), identique à la couleur du taux sur la page de détail `/kpi/TauxGhosting`

#### Scenario: Consultation du taux de ghosting

- **WHEN** l'URL est `/kpi?indicateur=TauxGhosting`
- **THEN** le JavaScript du gabarit instancie `new Chart(ctx, { type: 'bar', ... })` pour le canvas `chartGhosting`
- **AND** le tooltip affiche le taux en pourcentage avec une décimale

### Requirement: Les libellés de mois sont formatés sur 2 chiffres via le filtre `mois02`

- **WHEN** le graphique affiche des libellés année/mois (taux de ghosting sur `/kpi` et page de détail `/kpi/TauxGhosting`)
- **THEN** chaque mois est formaté sur exactement 2 chiffres (`01` à `12`)
- **AND** aucun libellé ne contient plus de 2 chiffres pour le mois (pas de `010`, `0101`, `0102`)
- **AND** le formatage passe par le filtre Jinja2 personnalisé `mois02` enregistré dans `routes.py`

#### Scenario: Libellés corrects pour les mois à 2 chiffres

- **WHEN** la période couvre octobre à décembre 2026
- **THEN** les libellés affichés sont `2026/10`, `2026/11`, `2026/12`
- **AND** aucun libellé `2026/010`, `2026/0101` ou `2026/0102` n'apparaît

#### Scenario: Non-régression des mois à 1 chiffre

- **WHEN** la période couvre janvier à septembre 2026
- **THEN** les libellés affichés sont `2026/01` à `2026/09` (inchangé)

## ADDED Requirements

### Requirement: Le filtre Jinja2 `mois02` existe et formate sur 2 chiffres

- **WHEN** l'application web est instanciée
- **THEN** le filtre `mois02` est enregistré dans l'environnement Jinja2 (`env.filters["mois02"]`)
- **AND** `mois02(1)` retourne `"01"`, `mois02(9)` retourne `"09"`, `mois02(10)` retourne `"10"`, `mois02(12)` retourne `"12"`

#### Scenario: Non-régression des autres indicateurs

- **WHEN** l'utilisatrice consulte un autre indicateur (ex. `TauxConversion`, `NbDemandes`)
- **THEN** le type de graphique de ces indicateurs est inchangé
