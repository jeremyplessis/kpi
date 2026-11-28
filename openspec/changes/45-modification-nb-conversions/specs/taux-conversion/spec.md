# Spec Delta: Regroupement par année de l'indicateur « Nombre de conversions »

## MODIFIED Requirements

### Requirement: Indicateur « Nombre de conversions » regroupé par année, statut et canal

L'application compte les événements `action_photographe = "Confirmation"` dans la période filtrée de l'écran KPI, avec une hiérarchie dépliable : **année → statut → canal**.

Les dimensions de l'indicateur sont `("année", "statut", "canal")`. Il n'y a pas de niveau intermédiaire « Tous » : chaque ligne de résultat est un triplet `(année, statut, canal)`.

#### Scenario: Hiérarchie année → statut → canal

- **WHEN** l'utilisatrice affiche l'indicateur « Nombre de conversions » sur une période couvrant plusieurs années
- **THEN** les lignes sont regroupées par année (triées par ordre chronologique) — niveau 1
- **AND** sous chaque année, les lignes par statut (client, prospect) apparaissent — niveau 2
- **AND** en dépliant un statut d'une année, son détail par canal apparaît — niveau 3
- **AND** aucune ligne « Tous » n'apparaît dans le jeu de résultat

#### Scenario: Confirmation dans la période = conversion, associée à son année

- **WHEN** un événement a `action_photographe = "Confirmation"` dans la période, à une date donnée
- **THEN** il compte pour 1 conversion dans l'année de cet événement (`evenement.annee`)
- **AND** aucune vérification de demande préalable n'est faite

#### Scenario: Période sur une seule année

- **WHEN** la période filtrée ne couvre qu'une seule année (ex. 2026/01 → 2026/12)
- **THEN** une seule année apparaît en niveau 1, suivie des statuts puis des canaux

#### Scenario: Période sur plusieurs années

- **WHEN** la période filtrée couvre 2025 et 2026 (ex. « Toutes les années »)
- **THEN** deux blocs année apparaissent : 2025 puis 2026, chacun avec sa propre hiérarchie statut → canal
- **AND** les conversions de 2025 ne sont pas mélangées avec celles de 2026
