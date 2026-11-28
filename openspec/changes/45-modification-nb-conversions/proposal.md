# Proposal: Ajouter le regroupement par année à l'état « Nombre de conversions »

## Why

L'indicateur « Nombre de conversions » (`NbConversions`) regroupe actuellement les confirmations par **statut** et **canal**, sans tenir compte de l'année. Quand l'utilisatrice filtre sur une période couvrant plusieurs années, les conversions de 2025 et 2026 sont mélangées.

Les autres indicateurs temporels (`NbProspects`, `NbDemandes`, `TauxGhosting`, `RdvParCanal`) intègrent déjà l'année dans leurs dimensions.

## What Changes

- **Modifié** : `src/kpi/kpi/indicateurs.py` — la classe `NbConversions` passe de `dimensions = ("statut", "canal")` à `dimensions = ("année", "statut", "canal")`. La méthode `calculer_periode` agrège les confirmations par `(année, statut, canal)` avec un statut fictif « Tous » au niveau 2 (cumul par canal), produisant une hiérarchie dépliable **année → Tous/statut → canal**. Le cumul de l'année (niveau 1) ne tient pas compte du statut fictif « Tous » pour éviter le double comptage.
- **Modifié** : `tests/test_calculs_kpi.py` — mettre à jour les tests de `NbConversions` pour couvrir le regroupement par année avec « Tous ».
- **Modifié** : `tests/test_web.py` — vérifier le rendu de l'indicateur avec la nouvelle dimension année.

### Hors périmètre

- Pas de modification du « Taux de conversion ».
- Pas de modification du schéma SQLite ni des repositories.
- Pas de changement du tableau de bord.

## Hypothèses enregistrées

- L'année utilisée est celle de l'événement de Confirmation (`evenement.annee`).
- Hiérarchie : **année (niveau 1) → statut fictif « Tous » + vrais statuts (niveau 2) → canal (niveau 3)**.
- Le cumul au niveau année exclut le statut fictif « Tous ».
