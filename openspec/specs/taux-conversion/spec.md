# Taux de conversion Specification

## Purpose

Deux indicateurs mesurent la conversion des demandes en séances (prestation réalisée) sur la période filtrée de l'écran KPI : le nombre de conversions et le taux de conversion, avec une hiérarchie dépliable Tous → statut → canal.

## Requirements

### Requirement: Indicateur « Nombre de conversions » regroupé par année, statut et canal

L'application compte les événements `action_photographe = "Confirmation"` dans la période filtrée de l'écran KPI, avec une hiérarchie dépliable à 3 niveaux : **année → statut → canal**. Les dimensions de l'indicateur sont `("année", "statut", "canal")`.

Au niveau 2 (statut), on trouve le statut fictif **« Tous »** (cumul de tous les statuts par canal) suivi des vrais statuts (client, prospect).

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

#### Scenario: Confirmation hors période ignorée

- **WHEN** un événement a `action_photographe = "Confirmation"` avant ou après la période
- **THEN** il n'est pas compté

#### Scenario: Dépliement par statut

- **WHEN** l'utilisatrice déplie une ligne de statut sous une année
- **THEN** les sous-lignes par canal apparaissent avec le nombre de conversions
- **AND** le statut est celui de la première demande de la personne (chronologiquement)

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

### Requirement: Indicateur « Taux de conversion »

L'application calcule le taux de conversion sur la période filtrée : pourcentage de demandes ouvertes converties en séances. La hiérarchie dépliable est : **Tous → canal → statut → canal**. Les canaux dont le taux vaut 0 % ne sont pas affichés.

```
taux_global           = nb_confirmations_dans_P / nb_demandeurs_ouverts × 100
taux_statut_S_canal_C = confirmations_{S,C} / demandeurs_{S,C} × 100
```

#### Scenario: Demande dans la période, toujours comptée

- **WHEN** une personne a une demande dans la période P (même avec une Confirmation dans P)
- **THEN** elle est comptée dans les demandeurs ouverts

#### Scenario: Demande antérieure sans Confirmation avant fin de période

- **WHEN** une personne a une demande avant P et aucune Confirmation à une date ≤ fin de P
- **THEN** elle est comptée dans les demandeurs ouverts

#### Scenario: Demande antérieure avec Confirmation avant fin de période

- **WHEN** une personne a une demande avant P et une Confirmation à une date ≤ fin de P (même hors de P)
- **THEN** elle n'est PAS comptée dans les demandeurs ouverts (sa demande est fermée)
- **AND** si la Confirmation est dans P, elle est comptée dans les conversions

#### Scenario: Calcul du taux par canal

- **WHEN** sur la période P, un canal C a 2 demandeurs ouverts et 1 Confirmation
- **THEN** le taux affiché pour ce canal est 50,0 %

#### Scenario: Canaux à 0 % masqués

- **WHEN** un canal a un taux de 0 % (0 Confirmation ou 0 demandeur)
- **THEN** il n'apparaît pas dans le dépliement

#### Scenario: Aucune demande ouverte

- **WHEN** aucune personne n'a de demande ouverte sur la période
- **THEN** aucune ligne n'est produite

#### Scenario: Statut vide = prospect

- **WHEN** une personne a une Demande avec `statut_contact = None` (vide)
- **THEN** son statut est « prospect »
- **AND** elle apparaît dans la composante « prospect » du dépliement

#### Scenario: Taux borné entre 0 et 100 %

- **WHEN** le taux est calculé
- **THEN** il est toujours entre 0 et 100 (inclus)

### Requirement: Intégration dans le registre et l'interface

Les deux indicateurs apparaissent dans la liste de `/kpi`, dans les cartes du tableau de bord, et dans la page de détail avec tableau dépliable et graphique.

#### Scenario: Tableau de bord

- **WHEN** l'utilisatrice ouvre `/kpi` sans indicateur sélectionné
- **THEN** 6 cartes sont affichées (4 existantes + NbConversions + TauxConversion)
- **AND** la carte « Taux de conversion » affiche le taux global en %
- **AND** la carte « Nombre de conversions » affiche le total des Confirmations dans la période

#### Scenario: Page de détail du taux de conversion

- **WHEN** l'utilisatrice sélectionne « Taux de conversion » dans `/kpi`
- **THEN** le tableau dépliable affiche les canaux sous « Tous », puis le détail par statut → canal
- **AND** le graphique Chart.js affiche les taux par canal
