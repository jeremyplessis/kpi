# Proposal: Ajouter le regroupement par année à l'état « Taux de conversion »

## Why

L'indicateur « Taux de conversion » (`TauxConversion`) regroupe actuellement les taux par **statut** et **canal**, sans tenir compte de l'année. Quand l'utilisatrice filtre sur une période couvrant plusieurs années, les taux de 2025 et 2026 sont mélangés.

Le change 45 a ajouté la dimension année à l'indicateur « Nombre de conversions » (`NbConversions`). Il est cohérent d'appliquer le même regroupement au « Taux de conversion » pour comparer les taux année par année.

## What Changes

- **Modifié** : `src/kpi/kpi/indicateurs.py` — la classe `TauxConversion` passe de `dimensions = ("statut", "canal")` à `dimensions = ("année", "statut", "canal")`. La méthode `calculer_periode` agrège les confirmations et les demandeurs par `(année, statut, canal)` avec un statut fictif « Tous » au niveau 2 (cumul par canal), produisant une hiérarchie dépliable **année → Tous/statut → canal**. Le cumul de l'année (niveau 1) ne tient pas compte du statut fictif « Tous » pour éviter le double comptage.
- **Modifié** : `tests/test_calculs_kpi.py` — mettre à jour les tests de `TauxConversion` pour couvrir le regroupement par année avec « Tous ».
- **Modifié** : `tests/test_web.py` — vérifier le rendu de l'indicateur avec la nouvelle dimension année.

### Hors périmètre

- Pas de modification du « Nombre de conversions » (déjà traité par le change 45).
- Pas de modification du schéma SQLite ni des repositories.
- Pas de changement du tableau de bord.

## Règles métier pour le regroupement par année

- **Année d'une conversion** : année de l'événement `Confirmation` (`evenement.annee`).
- **Année d'un demandeur** : année de sa première demande (chronologiquement, avant ou dans la période).
- **Taux par année A** = confirmations de l'année A / demandeurs dont la première demande est en A × 100.
- **Hiérarchie** : **année (niveau 1) → statut fictif « Tous » + vrais statuts (niveau 2) → canal (niveau 3)**.
- Le cumul au niveau année exclut le statut fictif « Tous ».
- Les canaux à 0 % restent masqués (règle existante conservée).

## Hypothèses enregistrées

- L'année utilisée pour les conversions est celle de l'événement de Confirmation.
- L'année utilisée pour les demandeurs est celle de leur première demande.
- La hiérarchie et le traitement du statut fictif « Tous » suivent exactement le même modèle que le change 45 appliqué à `NbConversions`.
