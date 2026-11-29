# Spec Delta: Regroupement par année de l'indicateur « Nombre de conversions »

## MODIFIED Requirements

### Requirement: Indicateur « Nombre de conversions » regroupé par année, statut et canal

L'application compte les événements `action_photographe = "Confirmation"` dans la période filtrée de l'écran KPI, avec une hiérarchie dépliable à 3 niveaux : **année → statut → canal**.

Les dimensions de l'indicateur sont `("année", "statut", "canal")`.

Au niveau 2 (statut), on trouve le statut fictif **« Tous »** (cumul de tous les statuts par canal) suivi des vrais statuts (client, prospect).

Le niveau 1 (année) est un regroupement : le cumul de l'année ne doit **pas** tenir compte du statut fictif « Tous » (sinon les conversions seraient comptées deux fois).

#### Scenario: Hiérarchie année → Tous/statut → canal

- **WHEN** l'utilisatrice affiche l'indicateur « Nombre de conversions » sur une période couvrant plusieurs années
- **THEN** les lignes sont regroupées par année (triées par ordre chronologique) — niveau 1
- **AND** sous chaque année, le statut fictif « Tous » apparaît avec le cumul par canal (tous statuts confondus) — niveau 2
- **AND** sous chaque année, les vrais statuts (client, prospect) apparaissent également — niveau 2
- **AND** en dépliant un statut (fictif ou réel) d'une année, son détail par canal apparaît — niveau 3

#### Scenario: Cumul année sans double comptage du statut « Tous »

- **WHEN** le tableau dépliable calcule le total d'une année (niveau 1)
- **THEN** le total de l'année = somme des vrais statuts uniquement (client + prospect)
- **AND** la ligne « Tous » (niveau 2) n'est pas incluse dans ce cumul

#### Scenario: La ligne « Tous » n'affiche pas de valeur propre

- **WHEN** le tableau dépliable affiche la ligne « Tous » au niveau 2
- **THEN** la cellule de valeur de « Tous » est vide (pas de « 0 », pas de total)
- **AND** la ligne « Tous » reste dépliable : en cliquant dessus, le détail par canal apparaît normalement

#### Scenario: Confirmation dans la période = conversion, associée à son année

- **WHEN** un événement a `action_photographe = "Confirmation"` dans la période, à une date donnée
- **THEN** il compte pour 1 conversion dans l'année de cet événement (`evenement.annee`)
- **AND** aucune vérification de demande préalable n'est faite

#### Scenario: Période sur une seule année

- **WHEN** la période filtrée ne couvre qu'une seule année (ex. 2026/01 → 2026/12)
- **THEN** une seule année apparaît en niveau 1, suivie de « Tous » et des vrais statuts, puis des canaux

#### Scenario: Période sur plusieurs années

- **WHEN** la période filtrée couvre 2025 et 2026 (ex. « Toutes les années »)
- **THEN** deux blocs année apparaissent : 2025 puis 2026, chacun avec « Tous » + statuts → canaux
- **AND** les conversions de 2025 ne sont pas mélangées avec celles de 2026

### Requirement: Le graphique exclut la catégorie fictive « Tous »

Le tableau dépliable affiche « Tous » au niveau 2, mais le graphique en barres empilées (indicateurs à 3 dimensions) **ne doit pas** afficher la catégorie fictive « Tous » comme dataset : sinon le total visuel serait doublé (barre « Tous » + barres des vrais statuts).

#### Scenario: Graphique stacked sans « Tous »

- **WHEN** l'utilisatrice affiche l'indicateur « Nombre de conversions » (3 dimensions)
- **THEN** le graphique `chartStacked` regroupe les données par (année, statut) en excluant le statut fictif « Tous »
- **AND** les datasets du graphique ne contiennent que les vrais statuts (client, prospect)
- **AND** le tableau dépliable conserve bien la ligne « Tous » au niveau 2
