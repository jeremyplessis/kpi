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

## Formules de calcul (période P = [début, fin])

- **Numérateur** : nombre de Confirmations dont la date est dans P.
- **Dénominateur** : nombre de demandes **non ghostées**, sans limitation à l'année sélectionnée, dont la date d'ouverture est ≤ fin de P. Une demande est retenue si elle n'est pas « ghostée » : la personne a au moins une réponse (`action_public` non nul, hors `- / Demande / Réservation / Relance`, à toute date — mêmes critères que `TauxGhosting`). **Une demande conclue par un paiement compte quand même dans le dénominateur.** Les demandes ouvertes avant P comptent donc si elles sont non ghostées. Exemple : pour P = 2025/01 → 2025/12, le dénominateur = toutes les demandes ouvertes ≤ 31/12/2025, non ghostées (payées ou non).
- **Dimension canal** : `tx(P, année, statut, canal)` = conf(année A ∈ P, S, C) / dem(ouverture ≤ fin P, non ghostée, année de demande = A, S, C) × 100.
- **Dimension statut** : `tx(P, année, statut)` = conf(A, S) / dem(A, non ghostée, S) × 100.
- **Dimension année** : nœuds par année calendaire A (de la demande pour le dénominateur, de la Confirmation pour le numérateur) ; `tx(P)` global = conf(P) / dem(ouverture ≤ fin P, non ghostée) × 100, affiché sur la carte du tableau de bord.
- Taux borné à [0, 100]. Canaux à 0 % masqués. Hiérarchie : **année → « Tous »/statut → canal**.
- **Graphique dédié** : distinct de celui de « Nombre de conversions » — barres **non empilées**, une barre par couple `Année - Statut` (hors « Tous »), ordonnée en pourcentage (0–100 %), triées par année puis statut.

## Hypothèses enregistrées

- Le statut et le canal d'une personne sont ceux de sa première demande (chronologiquement).
- « Non ghostée » = au moins une réponse au sens du taux de ghosting, à toute date.
- Une demande conclue par un paiement compte quand même dans le dénominateur.
- Le dénominateur d'une année A est constitué des demandes non ghostées d'année A dont l'ouverture est ≤ fin P.
