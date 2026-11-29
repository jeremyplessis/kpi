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
- **Demandeur** : année de sa demande **dans la période P** (et non de sa première demande historique).

### Decision 1b: Dénominateur — demandes non ghostées sur la période

Le dénominateur ne compte que les demandes non ghostées sur la période de calcul : une personne est demandeuse si elle a au moins une demande dans P **et** au moins une réponse (`action_public` non nul, hors `ACTIONS_SANS_REPONSE` — même définition que `TauxGhosting`). Les demandes antérieures à P sont exclues. Cette règle s'applique aussi à `taux_global_periode` (cohérence global/détail).

### Decision 2: Structure des compteurs

Étendre `_compteurs_periode` pour indexer par `(année, statut, canal)`, en produisant également les cumuls par `(année, "Tous", canal)`. `_calculer_demandeurs_ouverts` retourne désormais l'ensemble des années des demandes de la personne dans P.

### Decision 3: Hiérarchie de sortie (identique au change 45)

Pour chaque année (tri chronologique) :
1. Niveau 2 fictif « Tous » : une ligne par canal avec le taux cumulé (tous statuts confondus)
2. Niveau 2 réel : pour chaque statut (client, prospect), une ligne par canal avec le taux

### Decision 4: Cumul année sans double comptage

Le taux de l'année (niveau 1) est recalculé depuis les compteurs (confirmations année / demandeurs année), jamais en moyennant les taux des sous-niveaux. La ligne « Tous » n'est pas incluse dans ce calcul.

### Decision 5: Canaux à 0 % masqués

Règle existante conservée : un canal avec 0 % dans une année n'apparaît pas dans le dépliement de cette année.

## Risks / Trade-offs

- **Année du demandeur vs année de la conversion** : une personne peut avoir sa demande non ghostée en 2025 et sa confirmation en 2026. Elle comptera comme demandeuse 2025 et comme conversion 2026. C'est un choix métier documenté.
- **Demandes antérieures exclues** : une demande de 2025 encore ouverte mais vue depuis une période 2026 n'apparaît plus dans le dénominateur — c'est le changement de règle validé avec l'utilisatrice (demandes non ghostées sur la période de calcul).
- **Comparabilité avec le taux global** : la somme des taux par année ne fait pas le taux global (ce sont des ratios, pas des effectifs). Documenté dans la spec.
