# Design: Ajouter le regroupement par année à « Nombre de conversions »

## Contexte

L'indicateur `NbConversions` (dans `src/kpi/kpi/indicateurs.py`) compte les événements `action_photographe = "Confirmation"` dans la période filtrée. Les dimensions sont `("année", "statut", "canal")`.

Les autres indicateurs temporels (`NbProspects`, `NbDemandes`, `RdvParCanal`) utilisent déjà `("année", ...)` comme première dimension.

## Décision

**Ajouter `"année"` comme première dimension de `NbConversions`**, en s'appuyant sur `evenement.annee` de chaque Confirmation. La méthode `calculer_periode` agrège par `(année, statut, canal)` et produit les lignes dans l'ordre hiérarchique suivant :

1. Pour chaque année (triée) :
   - Lignes `(année, statut, canal)` pour chaque combinaison statut × canal présente

**Pas de niveau « Tous »** : contrairement à l'indicateur « Taux de conversion », le « Nombre de conversions » n'a pas de ligne agrégée intermédiaire. La hiérarchie est strictement : **année → statut → canal** (3 niveaux).

Le template `kpi.html` gère déjà les tableaux multi-dimensions de manière générique via le mécanisme de dépliement hiérarchique existant.

## Alternatives écartées

- **Conserver un niveau « Tous » par année** : écarté par l'utilisatrice — la hiérarchie doit être année → statut → canal, sans niveau agrégé intermédiaire.
- **Modifier aussi le Taux de conversion** : hors périmètre de la demande, le taux est un ratio calculé sur la période globale et conserve son niveau « Tous ».

## Impact

- `src/kpi/kpi/indicateurs.py` : `NbConversions.dimensions` et `NbConversions.calculer_periode` modifiés (pas de lignes « Tous »).
- `tests/test_calculs_kpi.py` : tests mis à jour pour vérifier le regroupement par année sans niveau « Tous ».
- `tests/test_web.py` : test de non-régression du rendu web.
- Aucun impact sur les routes, les repositories, le schéma SQLite ou le tableau de bord.
