# consultation-kpi Specification

## Purpose

L'écran `/kpi` permet de sélectionner un indicateur et une période, mais il manque une vue d'ensemble synthétique. Cette spec définit le tableau de bord affiché par défaut sur `/kpi` quand aucun indicateur n'est sélectionné, avec des cartes de synthèse et des sparklines de tendance, ainsi que les règles de rendu JavaScript sans erreur d'échappement pour les tableaux multi-dimensions.

## Requirements

### Requirement: Vue tableau de bord par défaut

La page `/kpi` sans paramètre `indicateur` MUST afficher un tableau de bord synthétique au lieu d'un message vide.

#### Scenario: Accès direct à /kpi

- **WHEN** l'utilisatrice ouvre `/kpi` sans sélectionner d'indicateur
- **THEN** la page affiche 4 cartes de synthèse (une par indicateur du registre)
- **AND** chaque carte affiche le libellé, la valeur agrégée sur la période, et un sparkline de tendance

#### Scenario: Tableau de bord avec filtres de période

- **WHEN** l'utilisatrice applique des filtres de période puis ouvre `/kpi` sans indicateur
- **THEN** les cartes de synthèse sont calculées sur la période filtrée
- **AND** les sparklines couvrent uniquement la période filtrée

### Requirement: Cartes de synthèse cliquables

Chaque carte du tableau de bord MUST être un lien vers la page détaillée de l'indicateur correspondant.

#### Scenario: Clic sur une carte

- **WHEN** l'utilisatrice clique sur la carte "Taux de ghosting"
- **THEN** elle est redirigée vers `/kpi?indicateur=TauxGhosting` avec les filtres de période conservés
- **AND** l'indicateur TauxGhosting est pré-sélectionné et ses données affichées

### Requirement: Sparkline de tendance mensuelle

Chaque carte MUST afficher un mini-graphique (sparkline) montrant l'évolution mensuelle de l'indicateur sur la période.

#### Scenario: Affichage du sparkline

- **WHEN** la période couvre plusieurs mois
- **THEN** le sparkline affiche un point par mois avec la valeur de l'indicateur ce mois-ci
- **AND** le graphique est un line chart Chart.js sans axes ni légende (mode compact)

#### Scenario: Période d'un seul mois

- **WHEN** la période filtrée ne couvre qu'un seul mois
- **THEN** le sparkline affiche un seul point (ou un message "période trop courte")

### Requirement: Valeurs agrégées cohérentes

Les totaux affichés dans les cartes MUST correspondre exactement à la somme des valeurs affichées dans les tableaux détaillés pour la même période.

#### Scenario: Cohérence total vs détail

- **WHEN** l'utilisatrice consulte le tableau de bord puis clique sur un indicateur
- **THEN** la somme des valeurs du tableau détaillé égale le total affiché dans la carte

### Requirement: Indicateur en pourcentage

La carte « Taux de ghosting » MUST afficher le taux moyen en pourcentage, pas en décimal.

#### Scenario: Affichage du taux de ghosting

- **WHEN** la carte Taux de ghosting est affichée
- **THEN** la valeur est affichée sous forme de pourcentage (ex: "36,7 %")
- **AND** le sparkline utilise la même échelle en pourcentage

### Requirement: Rendu JavaScript des tableaux multi-dimensions sans erreur d'échappement

Les données passées au JavaScript pour le tableau dépliable et les
graphiques MUST être sérialisées avec le filtre `|tojson` de Jinja2, et
non par concaténation manuelle de chaînes : aucun caractère n'est
échappé en entité HTML (`&#34;`) dans le code JavaScript généré.

#### Scenario: Sélection d'un indicateur à 3 dimensions

- **WHEN** l'utilisatrice sélectionne un indicateur à 3 dimensions (NbProspects, NbDemandes)
- **THEN** le tableau dépliable affiche les données (pas d'écran vide)
- **AND** la console JavaScript ne contient aucune erreur de syntaxe

### Requirement: Histogramme empilé par canal pour NbProspects et NbDemandes

Lorsque l'indicateur `NbProspects` ou `NbDemandes` est sélectionné, le graphique MUST être un histogramme (bar chart) dont chaque barre mensuelle est **empilée par canal** (un dataset par canal).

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

Le formulaire de filtres de `/kpi` MUST permettre de modifier la
période sans sélectionner d'indicateur : la soumission n'est pas
bloquée et le tableau de bord est recalculé sur la période demandée.

#### Scenario: Application des filtres sans indicateur

- **WHEN** l'utilisatrice modifie la période (année/mois de début
  et/ou de fin) dans le formulaire de `/kpi` et clique sur
  « Appliquer les filtres » **sans** sélectionner d'indicateur
  (option « — Choisir un indicateur — »)
- **THEN** le formulaire est soumis sans erreur de validation
  navigateur (aucun attribut `required` sur le sélecteur
  d'indicateur)
- **AND** l'URL générée est `/kpi?annee_debut=...&mois_debut=...&annee_fin=...&mois_fin=...` (paramètre `indicateur` vide ou absent)
- **AND** le tableau de bord (indicateurs miniatures) est recalculé
  sur la période demandée : totaux et sparklines couvrent uniquement
  la période filtrée

#### Scenario: Changement de période seul (2025/01 → 2026/12)

- **WHEN** l'utilisatrice ouvre `/kpi` (période par défaut : 12 mois glissants), remplace le début par 2025/01 et la fin par 2026/12, puis clique sur « Appliquer les filtres » sans toucher au sélecteur d'indicateur
- **THEN** aucune validation navigateur ne bloque la soumission
- **AND** les cartes du tableau de bord affichent les totaux calculés sur 2025/01 → 2026/12
- **AND** les sparklines couvrent les mois de 2025/01 à 2026/12

#### Scenario: Période par défaut puis « Toutes les années »

- **WHEN** l'utilisatrice sélectionne « Toutes les années » / « Tous les mois » dans les 4 sélecteurs et clique sur « Appliquer les filtres » sans indicateur
- **THEN** le tableau de bord est recalculé sur l'intégralité de l'historique (bornes min/max des données, comportement du change bornes-annees-mois)

### Requirement: Sélection d'un indicateur toujours possible

Sélectionner un indicateur dans le formulaire de filtres de `/kpi`
MUST rester possible et conduire à la page détaillée, calculée sur la
période filtrée.

#### Scenario: Sélection puis application

- **WHEN** l'utilisatrice sélectionne un indicateur dans la liste
  puis clique sur « Appliquer les filtres »
- **THEN** le comportement est inchangé : la page détaillée de
  l'indicateur s'affiche, calculée sur la période filtrée, avec les
  filtres conservés dans l'URL

#### Scenario: Non-régression de la page détaillée

- **WHEN** l'URL est `/kpi?indicateur=TauxGhosting&annee_debut=2025&mois_debut=1&annee_fin=2026&mois_fin=12`
- **THEN** le tableau et le graphique du taux de ghosting couvrent 2025/01 → 2026/12

### Requirement: Le sélecteur d'indicateur n'est pas obligatoire

Le sélecteur `indicateur` du formulaire de filtres de `/kpi` MUST
rester optionnel : il n'impose aucun choix et conserve son option par
défaut tant qu'aucun indicateur n'est sélectionné.

#### Scenario: Sélecteur optionnel

- **WHEN** le formulaire de filtres de `/kpi` est rendu
- **THEN** le sélecteur `indicateur` ne porte pas l'attribut HTML
  `required`
- **AND** son option par défaut « — Choisir un indicateur — »
  (valeur vide) reste sélectionnée quand aucun indicateur n'est choisi

### Requirement: Le graphique du taux de ghosting est un histogramme

Lorsque l'indicateur `TauxGhosting` est consulté, le graphique MUST
être de type `bar` (histogramme), pas `line` (courbe).

#### Scenario: Consultation du taux de ghosting

- **WHEN** l'URL est `/kpi?indicateur=TauxGhosting`
- **THEN** le JavaScript du gabarit instancie `new Chart(ctx, { type: 'bar', ... })` pour le canvas `chartGhosting`
- **AND** le tooltip affiche le taux en pourcentage avec une décimale

#### Scenario: Comportement de l'histogramme

- **WHEN** l'utilisatrice consulte `/kpi?indicateur=TauxGhosting`
- **THEN** le graphique affiché est de type `bar` (histogramme),
  pas `line` (courbe)
- **AND** chaque mois est représenté par une barre verticale dont la
  hauteur correspond au taux de ghosting (%) du mois
- **AND** l'axe Y reste borné entre 0 et 100 %
- **AND** la couleur des barres est le jaune foncé de la charte
  graphique `rgba(218, 185, 65, ...)` (#DAB941), identique à la
  couleur du taux sur la page de détail `/kpi/TauxGhosting`

### Requirement: Les libellés de mois sont formatés sur 2 chiffres via le filtre `mois02`

Chaque libellé de mois affiché dans les graphiques MUST être formaté
sur exactement 2 chiffres via le filtre Jinja2 personnalisé `mois02`
enregistré dans `routes.py`.

#### Scenario: Formatage des libellés

- **WHEN** le graphique affiche des libellés année/mois (taux de
  ghosting sur `/kpi` et page de détail `/kpi/TauxGhosting`)
- **THEN** chaque mois est formaté sur exactement 2 chiffres (`01` à
  `12`)
- **AND** aucun libellé ne contient plus de 2 chiffres pour le mois
  (pas de `010`, `0101`, `0102`)
- **AND** le formatage passe par le filtre Jinja2 personnalisé
  `mois02` enregistré dans `routes.py`

#### Scenario: Libellés corrects pour les mois à 2 chiffres

- **WHEN** la période couvre octobre à décembre 2026
- **THEN** les libellés affichés sont `2026/10`, `2026/11`, `2026/12`
- **AND** aucun libellé `2026/010`, `2026/0101` ou `2026/0102` n'apparaît

#### Scenario: Non-régression des mois à 1 chiffre

- **WHEN** la période couvre janvier à septembre 2026
- **THEN** les libellés affichés sont `2026/01` à `2026/09` (inchangé)

### Requirement: Le filtre Jinja2 `mois02` existe et formate sur 2 chiffres

Le filtre `mois02` MUST être enregistré dans l'environnement Jinja2 de
l'application web et formater un mois sur 2 chiffres.

#### Scenario: Enregistrement du filtre

- **WHEN** l'application web est instanciée
- **THEN** le filtre `mois02` est enregistré dans l'environnement
  Jinja2 (`env.filters["mois02"]`)
- **AND** `mois02(1)` retourne `"01"`, `mois02(9)` retourne `"09"`,
  `mois02(10)` retourne `"10"`, `mois02(12)` retourne `"12"`

#### Scenario: Non-régression des autres indicateurs

- **WHEN** l'utilisatrice consulte un autre indicateur (ex. `TauxConversion`, `NbDemandes`)
- **THEN** le type de graphique de ces indicateurs est inchangé

### Requirement: Un camembert par année pour RdvParCanal

Lorsque l'indicateur sélectionné est `RdvParCanal`, le graphique affiché MUST être un ensemble de camemberts (Chart.js `type: 'pie'`), un par année présente dans la période filtrée.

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

### Requirement: Cohérence visuelle des camemberts RdvParCanal

Chaque camembert MUST utiliser la même palette de couleurs que les autres graphiques de l'application (fonction `getRandomColor` existante), avec la même couleur pour un canal donné d'une année à l'autre.

#### Scenario: Couleurs cohérentes entre années

- **WHEN** plusieurs camemberts sont affichés
- **THEN** un même canal a la même couleur dans tous les camemberts
- **AND** deux canaux différents ont des couleurs différentes

### Requirement: Infobulle des camemberts RdvParCanal

L'infobulle MUST afficher le nom du canal et le nombre de RDV correspondant.

#### Scenario: Survol d'une part

- **WHEN** l'utilisatrice survole une part d'un camembert
- **THEN** l'infobulle affiche « <canal> : <nombre> RDV »

### Requirement: Camemberts par année pour NbConversions

Lorsque l'indicateur sélectionné est `NbConversions`, le graphique
affiché MUST être un ensemble de camemberts (Chart.js `type: 'pie'`),
un par année présente dans la période filtrée. Chaque part d'un
camembert correspond à une combinaison « statut — canal » (la
catégorie « Tous » est exclue des camemberts), la couleur est
déterminée par le canal via `getRandomColor`, et l'infobulle affiche
« <statut> — <canal> : <nombre> conversion(s) ».

#### Scenario: Un camembert par année avec parts statut/canal

- **WHEN** l'utilisatrice sélectionne l'indicateur « Nombre de conversions » (`NbConversions`) sur une période couvrant deux années
- **THEN** deux camemberts sont affichés, un par année, titrés chacun
- **AND** chaque part a pour label « <statut> — <canal> »
- **AND** aucune part « Tous — … » n'apparaît
- **AND** l'infobulle d'une part affiche « <statut> — <canal> : <nombre> conversion(s) »
