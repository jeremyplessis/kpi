# Tasks: Regroupement par année du « Taux de conversion »

- [x] 1. Modifier `TauxConversion.dimensions` en `("année", "statut", "canal")` dans `src/kpi/kpi/indicateurs.py`
- [x] 2. Adapter `_compteurs_periode` pour indexer par `(année, statut, canal)` avec cumuls `(année, canal)` pour « Tous »
- [x] 3. Réécrire `calculer_periode` pour produire la hiérarchie année → Tous/statut → canal (taux recalculés depuis les compteurs)
- [x] 4. Vérifier que `taux_global_periode` reste inchangé (taux global sur la période)
- [x] 5. Mettre à jour les tests dans `tests/test_calculs_kpi.py` pour `TauxConversion` (regroupement par année, « Tous », cumul sans double comptage, canaux à 0 % masqués)
- [x] 6. Mettre à jour les tests dans `tests/test_web.py` (rendu 3D avec la nouvelle dimension)
- [x] 7. Exécuter la suite de tests complète et pycodestyle
- [x] 8. Synchroniser la spec `openspec/specs/taux-conversion/spec.md` avec le delta
