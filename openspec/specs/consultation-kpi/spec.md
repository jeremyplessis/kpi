# consultation-kpi Specification

## Purpose

L'écran `/kpi` permet de sélectionner un indicateur et une période, mais il manque une vue d'ensemble synthétique. Cette spec définit le tableau de bord affiché par défaut sur `/kpi` quand aucun indicateur n'est sélectionné, avec des cartes de synthèse et des sparklines de tendance, ainsi que les règles de rendu JavaScript sans erreur d'échappement pour les tableaux multi-dimensions.

## Requirements

### Requirement: Vue tableau de bord par défaut

La page `/kpi` sans paramètre `indicateur` affiche un tableau de bord synthétique au lieu d'un message vide.

#### Scenario: Accès direct à /kpi

- **WHEN** l'utilisatrice ouvre `/kpi` sans sélectionner d'indicateur
- **THEN** la page affiche 4 cartes de synthèse (une par indicateur du registre)
- **AND** chaque carte affiche le libellé, la valeur agrégée sur la période, et un sparkline de tendance

#### Scenario: Tableau de bord avec filtres de période

- **WHEN** l'utilisatrice applique des filtres de période puis ouvre `/kpi` sans indicateur
- **THEN** les cartes de synthèse sont calculées sur la période filtrée
- **AND** les sparklines couvrent uniquement la période filtrée

### Requirement: Cartes de synthèse cliquables

Chaque carte du tableau de bord est un lien vers la page détaillée de l'indicateur correspondant.

#### Scenario: Clic sur une carte

- **WHEN** l'utilisatrice clique sur la carte "Taux de ghosting"
- **THEN** elle est redirigée vers `/kpi?indicateur=TauxGhosting` avec les filtres de période conservés
- **AND** l'indicateur TauxGhosting est pré-sélectionné et ses données affichées

### Requirement: Sparkline de tendance mensuelle

Chaque carte affiche un mini-graphique (sparkline) montrant l'évolution mensuelle de l'indicateur sur la période.

#### Scenario: Affichage du sparkline

- **WHEN** la période couvre plusieurs mois
- **THEN** le sparkline affiche un point par mois avec la valeur de l'indicateur ce mois-ci
- **AND** le graphique est un line chart Chart.js sans axes ni légende (mode compact)

#### Scenario: Période d'un seul mois

- **WHEN** la période filtrée ne couvre qu'un seul mois
- **THEN** le sparkline affiche un seul point (ou un message "période trop courte")

### Requirement: Valeurs agrégées cohérentes

Les totaux affichés dans les cartes correspondent exactement à la somme des valeurs affichées dans les tableaux détaillés pour la même période.

#### Scenario: Cohérence total vs détail

- **WHEN** l'utilisatrice consulte le tableau de bord puis clique sur un indicateur
- **THEN** la somme des valeurs du tableau détaillé égale le total affiché dans la carte

### Requirement: Indicateur en pourcentage

La carte "Taux de ghosting" affiche le taux moyen en pourcentage, pas en décimal.

#### Scenario: Affichage du taux de ghosting

- **WHEN** la carte Taux de ghosting est affichée
- **THEN** la valeur est affichée sous forme de pourcentage (ex: "36,7 %")
- **AND** le sparkline utilise la même échelle en pourcentage

### Requirement: Rendu JavaScript des tableaux multi-dimensions sans erreur d'échappement

Les données passées au JavaScript pour le tableau dépliable et les graphiques
sont sérialisées avec le filtre `|tojson` de Jinja2, et non par concaténation
manuelle de chaînes. Aucun caractère n'est échappé en entité HTML (`&#34;`)
dans le code JavaScript généré.

#### Scenario: Sélection d'un indicateur à 3 dimensions

- **WHEN** l'utilisatrice sélectionne un indicateur à 3 dimensions (NbProspects, NbDemandes)
- **THEN** le tableau dépliable affiche les données (pas d'écran vide)
- **AND** la console JavaScript ne contient aucune erreur de syntaxe

### Requirement: Histogramme empilé par canal pour NbProspects et NbDemandes

Lorsque l'indicateur `NbProspects` ou `NbDemandes` est sélectionné, le graphique est un histogramme (bar chart) dont chaque barre mensuelle est **empilée par canal** (un dataset par canal).

#### Scenario: Rendu empilé par canal

- **WHEN** l'utilisatrice sélectionne `NbProspects` sur `/kpi`
- **THEN** le graphique utilise `type: 'bar'` avec `scales.x.stacked: true` et `scales.y.stacked: true`
- **AND** un dataset est créé par canal, avec la légende affichée
- **AND** la somme des segments d'un mois est identique au total tous canaux confondus
- **AND** le tooltip affiche « canal : valeur » pour chaque segment

#### Scenario: Sélection d'un indicateur à 2 dimensions

- **WHEN** l'utilisatrice sélectionne TauxGhosting ou RdvParCanal
- **THEN** le tableau et le graphique s'affichent correctement
- **AND** `dimensionNames` est un tableau JS valide

### Requirement: Application des filtres de période sans indicateur sélectionné

- **WHEN** l'utilisatrice modifie la période (année/mois de début et/ou de fin) dans le formulaire de `/kpi` et clique sur « Appliquer les filtres » **sans** sélectionner d'indicateur (option « — Choisir un indicateur — »)
- **THEN** le formulaire est soumis sans erreur de validation navigateur (aucun attribut `required` sur le sélecteur d'indicateur)
- **AND** l'URL générée est `/kpi?annee_debut=...&mois_debut=...&annee_fin=...&mois_fin=...` (paramètre `indicateur` vide ou absent)
- **AND** le tableau de bord (indicateurs miniatures) est recalculé sur la période demandée : totaux et sparklines couvrent uniquement la période filtrée

#### Scenario: Changement de période seul (2025/01 → 2026/12)

- **WHEN** l'utilisatrice ouvre `/kpi` (période par défaut : 12 mois glissants), remplace le début par 2025/01 et la fin par 2026/12, puis clique sur « Appliquer les filtres » sans toucher au sélecteur d'indicateur
- **THEN** aucune validation navigateur ne bloque la soumission
- **AND** les cartes du tableau de bord affichent les totaux calculés sur 2025/01 → 2026/12
- **AND** les sparklines couvrent les mois de 2025/01 à 2026/12

#### Scenario: Période par défaut puis « Toutes les années »

- **WHEN** l'utilisatrice sélectionne « Toutes les années » / « Tous les mois » dans les 4 sélecteurs et clique sur « Appliquer les filtres » sans indicateur
- **THEN** le tableau de bord est recalculé sur l'intégralité de l'historique (bornes min/max des données, comportement du change bornes-annees-mois)

### Requirement: Sélection d'un indicateur toujours possible

- **WHEN** l'utilisatrice sélectionne un indicateur dans la liste puis clique sur « Appliquer les filtres »
- **THEN** le comportement est inchangé : la page détaillée de l'indicateur s'affiche, calculée sur la période filtrée, avec les filtres conservés dans l'URL

#### Scenario: Non-régression de la page détaillée

- **WHEN** l'URL est `/kpi?indicateur=TauxGhosting&annee_debut=2025&mois_debut=1&annee_fin=2026&mois_fin=12`
- **THEN** le tableau et le graphique du taux de ghosting couvrent 2025/01 → 2026/12

### Requirement: Le sélecteur d'indicateur n'est pas obligatoire

- **WHEN** le formulaire de filtres de `/kpi` est rendu
- **THEN** le sélecteur `indicateur` ne porte pas l'attribut HTML `required`
- **AND** son option par défaut « — Choisir un indicateur — » (valeur vide) reste sélectionnée quand aucun indicateur n'est choisi
