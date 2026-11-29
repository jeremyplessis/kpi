# Spec Delta: Regroupement par année de l'indicateur « Taux de conversion »

## MODIFIED Requirements

### Requirement: Indicateur « Taux de conversion » regroupé par année, statut et canal

L'application calcule le taux de conversion sur la période filtrée de l'écran KPI, avec une hiérarchie dépliable à 3 niveaux : **année → statut → canal**.

Les dimensions de l'indicateur sont `("année", "statut", "canal")`.

Au niveau 2 (statut), on trouve le statut fictif **« Tous »** (cumul de tous les statuts par canal) suivi des vrais statuts (client, prospect).

Le niveau 1 (année) est un regroupement : le cumul de l'année ne doit **pas** tenir compte du statut fictif « Tous » (sinon les taux seraient faussés par double comptage).

#### Scenario: Hiérarchie année → Tous/statut → canal

- **WHEN** l'utilisatrice affiche l'indicateur « Taux de conversion » sur une période couvrant plusieurs années
- **THEN** les lignes sont regroupées par année (triées par ordre chronologique) — niveau 1
- **AND** sous chaque année, le statut fictif « Tous » apparaît avec le cumul par canal (tous statuts confondus) — niveau 2
- **AND** sous chaque année, les vrais statuts (client, prospect) apparaissent également — niveau 2
- **AND** en dépliant un statut (fictif ou réel) d'une année, son détail par canal apparaît — niveau 3

#### Scenario: Calcul du taux par année

- **WHEN** pour l'année 2026, il y a 4 Confirmations et 10 demandeurs dont la première demande est en 2026
- **THEN** le taux affiché pour le niveau 1 « 2026 » est 40,0 %
- **AND** le taux par (année, statut, canal) = confirmations de cette combinaison / demandeurs de cette combinaison × 100

#### Scenario: Cumul année sans double comptage du statut « Tous »

- **WHEN** le tableau dépliable calcule le taux d'une année (niveau 1)
- **THEN** le taux de l'année = confirmations de l'année / demandeurs de l'année × 100 (recalculé depuis les compteurs, jamais en moyennant des taux)
- **AND** la ligne « Tous » (niveau 2) n'est pas incluse dans ce cumul

#### Scenario: La ligne « Tous » n'affiche pas de valeur propre au niveau 2

- **WHEN** le tableau dépliable affiche la ligne « Tous » au niveau 2
- **THEN** la cellule de valeur de « Tous » est vide (pas de « 0 % », pas de total)
- **AND** la ligne « Tous » reste dépliable : en cliquant dessus, le détail par canal apparaît normalement

#### Scenario: Année d'une conversion = année de la Confirmation

- **WHEN** un événement a `action_photographe = "Confirmation"` dans la période, à une date donnée
- **THEN** il compte pour 1 conversion dans l'année de cet événement (`evenement.annee`)

#### Scenario: Dénominateur = demandes non ghostées sur la période de calcul

- **WHEN** une personne a une demande dans la période P et au moins une réponse (`action_public` non nul, hors `- / Demande / Réservation / Relance`)
- **THEN** elle est comptée comme demandeuse
- **WHEN** une personne a une demande dans P mais aucune réponse (demande ghostée)
- **THEN** elle n'est PAS comptée dans le dénominateur
- **WHEN** une personne a une demande avant P (même avec réponse, même sans Confirmation)
- **THEN** elle n'est PAS comptée dans le dénominateur (hors période de calcul)

#### Scenario: Année d'un demandeur = année de sa demande dans P

- **WHEN** une personne a au moins une demande non ghostée dans la période
- **THEN** son année de référence est l'année de cette demande dans P
- **AND** si elle a des demandes non ghostées dans plusieurs années de P, elle compte dans chaque année concernée

#### Scenario: Canaux à 0 % masqués (règle conservée)

- **WHEN** un canal a un taux de 0 % dans une année donnée (0 Confirmation ou 0 demandeur)
- **THEN** il n'apparaît pas dans le dépliement de cette année

#### Scenario: Période sur une seule année

- **WHEN** la période filtrée ne couvre qu'une seule année (ex. 2026/01 → 2026/12)
- **THEN** une seule année apparaît en niveau 1, suivie de « Tous » et des vrais statuts, puis des canaux

#### Scenario: Période sur plusieurs années

- **WHEN** la période filtrée couvre 2025 et 2026 (ex. « Toutes les années »)
- **THEN** deux blocs année apparaissent : 2025 puis 2026, chacun avec « Tous » + statuts → canaux
- **AND** les taux de 2025 ne sont pas mélangés avec ceux de 2026

#### Scenario: Taux borné entre 0 et 100 %

- **WHEN** le taux est calculé pour une combinaison (année, statut, canal)
- **THEN** il est toujours entre 0 et 100 (inclus)

#### Scenario: Aucune demande non ghostée dans une année

- **WHEN** aucune personne n'a de demande ouverte pour une année donnée
- **THEN** cette année n'apparaît pas dans le regroupement (ou affiche 0,0 % si des confirmations y figurent sans demandeur — cas impossible par construction)

### Requirement: Le graphique exclut la catégorie fictive « Tous »

Le tableau dépliable affiche « Tous » au niveau 2, mais le graphique en barres empilées (indicateurs à 3 dimensions) **ne doit pas** afficher la catégorie fictive « Tous » comme dataset : sinon le total visuel serait doublé.

#### Scenario: Graphique stacked sans « Tous »

- **WHEN** l'utilisatrice affiche l'indicateur « Taux de conversion » (3 dimensions)
- **THEN** le graphique `chartStacked` regroupe les données par (année, statut) en excluant le statut fictif « Tous »
- **AND** les datasets du graphique ne contiennent que les vrais statuts (client, prospect)
- **AND** le tableau dépliable conserve bien la ligne « Tous » au niveau 2
