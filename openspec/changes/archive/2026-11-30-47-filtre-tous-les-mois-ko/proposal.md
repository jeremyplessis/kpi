# Proposal: Corriger « Tous les mois » quand une année est sélectionnée

## Why

Quand l'utilisatrice sélectionne une année précise (ex: 2026) avec « Tous les mois » pour le mois de début et/ou de fin, les données affichées ne couvrent pas l'année complète : les mois 2 à 5 (par exemple) sont absents, alors que la sélection Du "2026" "1" au "2026" "12" fonctionne correctement.

La cause : dans `_bornes_periode_resolues`, quand le mois est vide (« Tous les mois ») mais que l'année est renseignée, le code prend le mois min/max de **toutes les données** (toutes années confondues) au lieu de 1 (début) ou 12 (fin).

## What Changes

- **Modifié** : `src/kpi/web/routes.py` — dans `_bornes_periode_resolues`, quand l'année est fournie mais le mois est vide, utiliser 1 pour le mois de début et 12 pour le mois de fin. Les bornes min/max des données ne s'appliquent que quand **l'année ET le mois** sont vides.
- **Modifié** : `tests/test_web.py` — ajouter des tests pour couvrir ce cas (année renseignée + mois vide).

### Règles de résolution des bornes

| année début | mois début | → mois début effectif |
|---|---|---|
| vide | vide | mois min des données |
| renseignée | vide | **1** |
| renseignée | renseigné | valeur fournie |

| année fin | mois fin | → mois fin effectif |
|---|---|---|
| vide | vide | mois max des données |
| renseignée | vide | **12** |
| renseignée | renseigné | valeur fournie |

### Hors périmètre

- Pas de changement du comportement quand les 4 paramètres sont vides (bornes min/max des données, comportement validé).
- Pas de modification des templates HTML.
- Pas de changement du schéma SQLite.
