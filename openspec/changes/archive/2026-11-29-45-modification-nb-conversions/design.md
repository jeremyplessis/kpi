# Design: Ajouter le regroupement par année à « Nombre de conversions »

## Contexte

L'indicateur `NbConversions` (dans `src/kpi/kpi/indicateurs.py`) compte les événements `action_photographe = "Confirmation"` dans la période filtrée. Les dimensions sont `("année", "statut", "canal")`.

Les autres indicateurs temporels (`NbProspects`, `NbDemandes`, `RdvParCanal`) utilisent déjà `("année", ...)` comme première dimension.

## Décision

**Ajouter `"année"` comme première dimension de `NbConversions`**, en s'appuyant sur `evenement.annee` de chaque Confirmation. La méthode `calculer_periode` agrège par `(année, statut, canal)` et produit les lignes dans l'ordre hiérarchique suivant :

1. Pour chaque année (triée) — niveau 1 :
   - Lignes `(année, "Tous", canal)` pour chaque canal cumulé (tous statuts confondus) — niveau 2 fictif
   - Lignes `(année, statut, canal)` pour chaque vrai statut × canal — niveau 2 réel

**Important** : le niveau 1 (année) est un regroupement pur. Le cumul de l'année = somme des vrais statuts uniquement, sans inclure le statut fictif « Tous » (qui est déjà la somme des vrais statuts, donc l'inclure causerait un double comptage).

Le template `kpi.html` gère déjà les tableaux multi-dimensions de manière générique via le mécanisme de dépliement hiérarchique existant.

**Graphique** : le graphique en barres empilées à 3 dimensions (`chartStacked`) exclut la catégorie fictive « Tous » (filtrage côté template, dans la boucle Jinja qui alimente le JS du graphique). Le tableau dépliable conserve « Tous ».

**Total du tableau dépliable** : dans `calculateTotals` (JS du template), le cumul d'un nœud intermédiaire exclut la clé `"Tous"` pour éviter le double comptage au niveau de l'année. Dans `generateTableHTML`, la cellule de valeur de la ligne « Tous » est rendue vide (option retenue par l'utilisatrice : pas de valeur affichée pour « Tous », seul le dépliement par canal a du sens).

## Alternatives écartées

- **Supprimer le niveau « Tous » du jeu de résultat** : testé puis abandonné — l'utilisatrice souhaite conserver le cumul par canal au niveau 2 du tableau.
- **Filtrer « Tous » côté moteur (calculer_periode)** : écarté — le tableau a besoin de la ligne « Tous », seul le graphique doit l'exclure.
- **Modifier aussi le Taux de conversion** : hors périmètre de la demande.

## Impact

- `src/kpi/kpi/indicateurs.py` : `NbConversions.dimensions` et `NbConversions.calculer_periode` modifiés (avec lignes « Tous » au niveau 2).
- `tests/test_calculs_kpi.py` : tests mis à jour pour vérifier le regroupement par année avec « Tous ».
- `tests/test_web.py` : test de non-régression du rendu web.
- Aucun impact sur les routes, les repositories, le schéma SQLite ou le tableau de bord.
