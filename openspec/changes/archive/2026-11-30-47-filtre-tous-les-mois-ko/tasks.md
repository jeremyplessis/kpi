# Tasks: Corriger « Tous les mois » quand une année est sélectionnée

## 1. Correction de `_bornes_periode_resolues`

- [ ] 1.1 Modifier `_bornes_periode_resolues` dans `src/kpi/web/routes.py` : quand l'année est renseignée mais le mois est vide, utiliser 1 (début) ou 12 (fin) au lieu du mois min/max des données — verify: `python -m unittest tests.test_web.TestBornesAnneesMois` passe
- [ ] 1.2 Vérifier la non-régression du cas 4 paramètres vides (bornes min/max des données) — verify: `test_bornes_periode_resolues_parametres_vides` passe toujours

## 2. Tests unitaires

- [ ] 2.1 Ajouter un test : `annee_debut=2026, mois_debut=""` → début = (2026, 1) — verify: test passe
- [ ] 2.2 Ajouter un test : `annee_fin=2026, mois_fin=""` → fin = (2026, 12) — verify: test passe
- [ ] 2.3 Ajouter un test : `annee_debut=2026, mois_debut="", annee_fin=2026, mois_fin=""` → (2026,1) → (2026,12) — verify: test passe
- [ ] 2.4 Ajouter un test de non-régression : 4 paramètres vides → bornes min/max des données — verify: test passe
- [ ] 2.5 Ajouter un test page KPI : `/kpi?indicateur=TauxGhosting&annee_debut=2026&mois_debut=&annee_fin=2026&mois_fin=` affiche tous les mois 2026 — verify: test passe

## 3. Vérification globale

- [ ] 3.1 `python -m unittest discover -s tests` — tous les tests passent
- [ ] 3.2 `pycodestyle src/ tests/` — style PEP 8 respecté
