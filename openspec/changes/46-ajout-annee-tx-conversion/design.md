# Design: Regroupement par année du « Taux de conversion »

## Context

L'indicateur `TauxConversion` (défini dans `src/kpi/kpi/indicateurs.py`) a deux dimensions : `("statut", "canal")`. Le change 45 a déjà appliqué le même ajout de la dimension année à `NbConversions` (passage à `("année", "statut", "canal")`). L'objectif est de répliquer ce pattern pour `TauxConversion`.

## Goals / Non-Goals

**Goals:**
- Ajouter la dimension `année` à `TauxConversion` : `("année", "statut", "canal")`
- Produire une hiérarchie dépliable **année → Tous/statut → canal**
- Conserver les règles métier existantes (taux = confirmations / demandeurs × 100, canaux à 0 % masqués, taux borné 0–100)
- Cohérence avec le change 45 appliqué à `NbConversions`

**Non-Goals:**
- Modifier le calcul du taux global (la méthode `taux_global_periode` reste sur la période globale)
- Modifier d'autres indicateurs
- Modifier le schéma SQLite ou les repositories
- Changer le rendu graphique générique (le bloc 3D stacked existant gère déjà 3 dimensions)

## Decisions

### Decision 1: Année de référence

- **Conversion** : année de l'événement `Confirmation` (`evenement.annee`).
- **Demandeur** : année de sa première demande (chronologiquement).

### Decision 2: Structure des compteurs

Étendre `_compteurs_periode` pour indexer par `(année, statut, canal)` au lieu de `(statut, canal)`, en produisant également les cumuls par `(année, canal)` pour le statut fictif « Tous ».

### Decision 3: Hiérarchie de sortie (identique au change 45)

Pour chaque année (tri chronologique) :
1. Niveau 2 fictif « Tous » : une ligne par canal avec le taux cumulé (tous statuts confondus)
2. Niveau 2 réel : pour chaque statut (client, prospect), une ligne par canal avec le taux

### Decision 4: Cumul année sans double comptage

Le taux de l'année (niveau 1) est recalculé depuis les compteurs (confirmations année / demandeurs année), jamais en moyennant les taux des sous-niveaux. La ligne « Tous » n'est pas incluse dans ce calcul.

### Decision 5: Canaux à 0 % masqués

Règle existante conservée : un canal avec 0 % dans une année n'apparaît pas dans le dépliement de cette année.

## Risks / Trade-offs

- **Année du demandeur vs année de la conversion** : une personne peut avoir sa première demande en 2025 et sa confirmation en 2026. Elle comptera comme demandeur 2025 et comme conversion 2026. C'est un choix métier documenté ; le taux par année mesure la conversion des cohortes de demandeurs par année de première demande.
- **Comparabilité avec le taux global** : la somme des taux par année ne fait pas le taux global (ce sont des ratios, pas des effectifs). Documenté dans la spec.
