# Delta: consultation-kpi — Nombre de conversions en camemberts

## ADDED Requirements

### Requirement: Camemberts par année pour NbConversions
L'indicateur `NbConversions` sur l'écran KPI DOIT s'afficher sous forme de camemberts (`type: 'pie'` Chart.js), un par année présente dans la période filtrée.

#### Scenario: Un camembert par année
- **WHEN** l'utilisateur sélectionne l'indicateur « Nombre de conversions » avec une période couvrant 2025 et 2026
- **THEN** deux camemberts sont rendus, titrés « 2025 » et « 2026 », chacun dans son propre `<canvas>`

### Requirement: Parts par statut et canal combinés
Chaque part d'un camembert DOIT correspondre à une combinaison statut/canal, avec le label `« <statut> — <canal> »`.

#### Scenario: Labels statut/canal
- **WHEN** le camembert de l'année 2026 est généré avec des conversions « client — mail » et « prospect — instagram »
- **THEN** les labels affichés sont « client — mail » et « prospect — instagram » avec leurs valeurs respectives

### Requirement: Couleur par canal cohérente
La couleur de chaque part DOIT être déterminée par le canal via `getRandomColor(canal)`, identique à celle utilisée pour les camemberts « RDV par canal ».

#### Scenario: Cohérence des couleurs
- **WHEN** un canal « mail » apparaît dans les camemberts « RDV par canal » et « Nombre de conversions »
- **THEN** sa couleur est identique dans les deux indicateurs

### Requirement: Exclusion de « Tous » des camemberts
Les lignes de statut « Tous » NE DOIVENT PAS apparaître comme parts dans les camemberts.

#### Scenario: « Tous » absent du graphique
- **WHEN** le camembert est généré pour une année contenant une ligne « Tous »
- **THEN** aucune part « Tous » n'est rendue dans le camembert (le tableau dépliable conserve « Tous »)

### Requirement: Infobulle statut/canal
Le tooltip de chaque part DOIT afficher `« <statut> — <canal> : <n> conversion(s) »`.

#### Scenario: Tooltip
- **WHEN** l'utilisateur survole une part « client — mail » valant 3
- **THEN** le tooltip affiche « client — mail : 3 conversions »
