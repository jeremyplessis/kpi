# Taux de conversion Specification

## Purpose

Deux indicateurs mesurent la conversion des demandes en séances (prestation réalisée) sur la période filtrée de l'écran KPI : le nombre de conversions et le taux de conversion, avec une hiérarchie dépliable Tous → statut → canal.

## Requirements

### Requirement: Indicateur « Nombre de conversions » regroupé par année, statut et canal

L'application MUST compter les événements `action_photographe = "Confirmation"` dans la période filtrée de l'écran KPI, avec une hiérarchie dépliable à 3 niveaux : **année → statut → canal**. Les dimensions de l'indicateur sont `("année", "statut", "canal")`.

#### Scenario: Niveau statut et statut d'une conversion

- **WHEN** le tableau dépliable affiche le niveau 2 (statut) de l'indicateur
- **THEN** on trouve le statut fictif **« Tous »** (cumul de tous les
  statuts par canal) suivi des vrais statuts (client, prospect)
- **AND** le statut d'une conversion est le **statut stocké de la
  personne** (capability `contacts-dossiers`) ; une personne sans
  statut stocké vaut « prospect »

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
- **AND** le statut est le statut stocké de la personne de l'événement

#### Scenario: Période sur une seule année

- **WHEN** la période filtrée ne couvre qu'une seule année (ex. 2026/01 → 2026/12)
- **THEN** une seule année apparaît en niveau 1, suivie de « Tous » et des vrais statuts, puis des canaux

#### Scenario: Période sur plusieurs années

- **WHEN** la période filtrée couvre 2025 et 2026 (ex. « Toutes les années »)
- **THEN** deux blocs année apparaissent : 2025 puis 2026, chacun avec « Tous » + statuts → canaux
- **AND** les conversions de 2025 ne sont pas mélangées avec celles de 2026

### Requirement: Le graphique exclut la catégorie fictive « Tous »

Le tableau dépliable affiche « Tous » au niveau 2, mais le graphique en barres empilées (indicateurs à 3 dimensions) MUST exclure la catégorie fictive « Tous » des datasets : sinon le total visuel serait doublé (barre « Tous » + barres des vrais statuts).

#### Scenario: Graphique stacked sans « Tous »

- **WHEN** l'utilisatrice affiche l'indicateur « Nombre de conversions » (3 dimensions)
- **THEN** le graphique `chartStacked` regroupe les données par (année, statut) en excluant le statut fictif « Tous »
- **AND** les datasets du graphique ne contiennent que les vrais statuts (client, prospect)
- **AND** le tableau dépliable conserve bien la ligne « Tous » au niveau 2

### Requirement: Indicateur « Taux de conversion » regroupé par année, statut et canal

L'application MUST calculer le taux de conversion sur la période filtrée : pourcentage de demandes ouvertes converties en séances. La hiérarchie dépliable est à 3 niveaux : **année → statut → canal**. Les dimensions de l'indicateur sont `("année", "statut", "canal")`.

#### Scenario: Règles de calcul du taux

- **WHEN** le taux de conversion est calculé sur la période P
- **THEN** les formules appliquées sont : `taux_global = nb_confirmations_dans_P / nb_demandeurs_ouverts × 100` et `taux_année_A_statut_S_canal_C = confirmations_{A,S,C} / demandeurs_{A,S,C} × 100`
- **AND** l'année d'une conversion est celle de l'événement
  Confirmation ; l'année d'un demandeur est celle de sa première
  demande
- **AND** le statut d'un demandeur ou d'une conversion est le
  **statut stocké de la personne** ; une personne sans statut stocké
  vaut « prospect »
- **AND** au niveau 2 (statut), on trouve le statut fictif
  **« Tous »** (cumul de tous les statuts par canal) suivi des vrais
  statuts (client, prospect)
- **AND** les canaux dont le taux vaut 0 % ne sont pas affichés

#### Scenario: Hiérarchie année → Tous/statut → canal

- **WHEN** l'utilisatrice affiche l'indicateur « Taux de conversion » sur une période couvrant plusieurs années
- **THEN** les lignes sont regroupées par année (triées par ordre chronologique) — niveau 1
- **AND** sous chaque année, le statut fictif « Tous » apparaît avec le cumul par canal (tous statuts confondus) — niveau 2
- **AND** sous chaque année, les vrais statuts (client, prospect) apparaissent également — niveau 2
- **AND** en dépliant un statut (fictif ou réel) d'une année, son détail par canal apparaît — niveau 3

#### Scenario: Demande non ghostée dans la période, comptée

- **WHEN** une personne a une demande dans la période P et au moins une réponse (`action_public` non nul, hors `- / Demande / Réservation / Relance`)
- **THEN** elle est comptée dans les demandeurs (demande non ghostée sur la période de calcul)

#### Scenario: Demande ghostée dans la période, exclue

- **WHEN** une personne a une demande dans la période P mais aucune réponse
- **THEN** elle n'est PAS comptée dans les demandeurs

#### Scenario: Demande antérieure à la période, exclue

- **WHEN** une personne a une demande avant P (avec ou sans réponse, avec ou sans Confirmation)
- **THEN** elle n'est PAS comptée dans les demandeurs : seules les demandes non ghostées **sur la période de calcul** forment le dénominateur

#### Scenario: Calcul du taux par canal

- **WHEN** sur la période P, un canal C a 2 demandeurs ouverts et 1 Confirmation
- **THEN** le taux affiché pour ce canal est 50,0 %

#### Scenario: Canaux à 0 % masqués

- **WHEN** un canal a un taux de 0 % (0 Confirmation ou 0 demandeur)
- **THEN** il n'apparaît pas dans le dépliement

#### Scenario: Aucune demande non ghostée sur la période

- **WHEN** aucune personne n'a de demande non ghostée sur la période
- **THEN** aucune ligne n'est produite

#### Scenario: Statut vide = prospect

- **WHEN** une personne n'a pas de statut stocké (colonne de statut de la personne vide)
- **THEN** son statut vaut « prospect » pour l'indicateur
- **AND** elle apparaît dans la composante « prospect » du dépliement

#### Scenario: Taux borné entre 0 et 100 %

- **WHEN** le taux est calculé
- **THEN** il est toujours entre 0 et 100 (inclus)

### Requirement: Intégration dans le registre et l'interface

Les deux indicateurs MUST apparaître dans la liste de `/kpi`, dans les cartes du tableau de bord, et dans la page de détail avec tableau dépliable et graphique.

#### Scenario: Tableau de bord

- **WHEN** l'utilisatrice ouvre `/kpi` sans indicateur sélectionné
- **THEN** 6 cartes sont affichées (4 existantes + NbConversions + TauxConversion)
- **AND** la carte « Taux de conversion » affiche le taux global en %
- **AND** la carte « Nombre de conversions » affiche le total des Confirmations dans la période

#### Scenario: Page de détail du taux de conversion

- **WHEN** l'utilisatrice sélectionne « Taux de conversion » dans `/kpi`
- **THEN** le tableau dépliable affiche les années en niveau 1, puis « Tous » et les statuts, puis le détail par canal
- **AND** le graphique Chart.js (barres empilées, 3 dimensions) affiche les taux par (année, statut) en excluant la catégorie fictive « Tous »
