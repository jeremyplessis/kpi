# Design: Ajouter le regroupement par année à « Nombre de conversions »

## Contexte

L'indicateur `NbConversions` (dans `src/kpi/kpi/indicateurs.py`) compte les événements `action_photographe = "Confirmation"` dans la période filtrée, agrégés par `(statut, canal)`. Les dimensions déclarées sont `("statut", "canal")`.

Les autres indicateurs temporels (`NbProspects`, `NbDemandes`, `RdvParCanal`) utilisent déjà `("année", ...)` comme première dimension. L'absence d'année dans `NbConversions` empêche de distinguer les conversions par année quand la période couvre plusieurs années.

## Décision

**Ajouter `"année"` comme première dimension de `NbConversions`**, en s'appuyant sur `evenement.annee` de chaque Confirmation. La méthode `calculer_periode` agrégera par `(année, statut, canal)` et produira les lignes dans l'ordre hiérarchique suivant :

1. Pour chaque année (triée) :
   - Ligne `("2025", "Tous", canal)` pour chaque canal cumulé
   - Ligne `("2025", statut, canal)` pour chaque statut × canal

Le template `kpi.html` gère déjà les tableaux multi-dimensions de manière générique via le mécanisme de dépliement hiérarchique existant — aucune modification spécifique du JS n'est nécessaire si le regroupement suit le même pattern que les autres indicateurs à 3 dimensions.

## Alternatives écartées

- **Ajouter l'année uniquement dans l'affichage (pas dans les dimensions)** : incohérent avec le moteur de calcul, complexifie le code.
- **Modifier aussi le Taux de conversion** : hors périmètre de la demande, le taux est un ratio calculé sur la période globale et n'a pas besoin de regroupement annuel.

## Impact

- `src/kpi/kpi/indicateurs.py` : `NbConversions.dimensions` et `NbConversions.calculer_periode` modifiés.
- `tests/test_calculs_kpi.py` : tests mis à jour pour vérifier le regroupement par année.
- `tests/test_web.py` : test de non-régression du rendu web.
- Aucun impact sur les routes, les repositories, le schéma SQLite ou le tableau de bord.
