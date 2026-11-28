# Spec Delta: Regroupement par année de l'indicateur « Nombre de conversions »

## MODIFIED Requirements

### Requirement: Indicateur « Nombre de conversions » regroupé par année, statut et canal

L'application compte les événements `action_photographe = "Confirmation"` dans la période filtrée de l'écran KPI, avec une hiérarchie dépliable : **année → Tous → canal → statut → canal**.

Les dimensions de l'indicateur sont `("année", "statut", "canal")`.

#### Scenario: Hiérarchie année → Tous → canal → statut → canal

- **WHEN** l'utilisatrice affiche l'indicateur « Nombre de conversions » sur une période couvrant plusieurs années
- **THEN** les lignes sont regroupées par année (triées par ordre chronologique)
- **AND** sous chaque année, la ligne « Tous » affiche le total des Confirmations de cette année
- **AND** en dépliant « Tous » d'une année, les canaux cumulés (tous statuts confondus) apparaissent pour cette année
- **AND** sous chaque année, les lignes par statut (client, prospect) apparaissent
- **AND** en dépliant un statut d'une année, son détail par canal apparaît

#### Scenario: Confirmation dans la période = conversion, associée à son année

- **WHEN** un événement a `action_photographe = "Confirmation"` dans la période, à une date donnée
- **THEN** il compte pour 1 conversion dans l'année de cet événement (`evenement.annee`)
- **AND** aucune vérification de demande préalable n'est faite

#### Scenario: Période sur une seule année

- **WHEN** la période filtrée ne couvre qu'une seule année (ex. 2026/01 → 2026/12)
- **THEN** une seule année apparaît dans le tableau, avec la même hiérarchie Todos → canal → statut → canal qu'auparavant

#### Scenario: Période sur plusieurs années

- **WHEN** la période filtrée couvre 2025 et 2026 (ex. « Toutes les années »)
- **THEN** deux blocs année apparaissent : 2025 puis 2026, chacun avec sa propre hiérarchie
- **AND** les conversions de 2025 ne sont pas mélangées avec celles de 2026
