# Proposal: Ajouter le regroupement par année à l'état « Nombre de conversions »

## Why

L'indicateur « Nombre de conversions » (`NbConversions`) regroupe actuellement les confirmations par **statut** et **canal** (`dimensions = ("statut", "canal")`), sans tenir compte de l'année. Or, quand l'utilisatrice filtre sur une période couvrant plusieurs années (ex. « Toutes les années »), les conversions de 2025 et 2026 sont mélangées dans un seul total, ce qui empêche de comparer l'évolution annuelle.

Les autres indicateurs temporels (`NbProspects`, `NbDemandes`, `TauxGhosting`, `RdvParCanal`) intègrent déjà l'année dans leurs dimensions. « Nombre de conversions » est le seul à ne pas le faire, ce qui crée une incohérence dans l'écran de consultation.

## What Changes

- **Modifié** : `src/kpi/kpi/indicateurs.py` — la classe `NbConversions` passe de `dimensions = ("statut", "canal")` à `dimensions = ("année", "statut", "canal")`. La méthode `calculer_periode` agrège les confirmations par `(année, statut, canal)` au lieu de `(statut, canal)`, en produisant une hiérarchie dépliable **année → Tous → canal** puis **année → statut → canal**.
- **Modifié** : `src/kpi/web/gabarits/kpi.html` — adapter l'affichage du tableau dépliable pour gérer 3 dimensions (année en premier niveau).
- **Modifié** : `tests/test_calculs_kpi.py` — mettre à jour les tests de `NbConversions` pour couvrir le regroupement par année.
- **Modifié** : `tests/test_web.py` — vérifier le rendu de l'indicateur avec la nouvelle dimension année.

### Hors périmètre

- Pas de modification du « Taux de conversion » (qui conserve ses dimensions statut/canal, le taux étant un ratio calculé sur la période globale).
- Pas de modification du schéma SQLite ni des repositories.
- Pas de changement du tableau de bord (les cartes miniatures agrègent toujours sur toute la période).

## Hypothèses enregistrées

- L'année utilisée est celle de l'événement de Confirmation (`evenement.annee`).
- La hiérarchie dépliable devient : **année → Tous → canal**, puis en dépliant un statut : **année → statut → canal**.
