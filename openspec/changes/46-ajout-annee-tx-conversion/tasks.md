# Tasks: Regroupement par année du « Taux de conversion »

- [ ] 1. Modifier `TauxConversion.dimensions` en `("année", "statut", "canal")` dans `src/kpi/kpi/indicateurs.py`
- [ ] 2. Adapter `_compteurs_periode` pour indexer par `(année, statut, canal)` avec cumuls `(année, canal)` pour « Tous »
- [ ] 3. Réécrire `calculer_periode` pour produire la hiérarchie année → Tous/statut → canal (taux recalculés depuis les compteurs)
- [ ] 4. Vérifier que `taux_global_periode` reste inchangé (taux global sur la période)
- [ ] 5. Mettre à jour les tests dans `tests/test_calculs_kpi.py` pour `TauxConversion` (regroupement par année, « Tous », cumul sans double comptage, canaux à 0 % masqués)
- [ ] 6. Mettre à jour les tests dans `tests/test_web.py` (rendu 3D avec la nouvelle dimension)
- [ ] 7. Exécuter la suite de tests complète et pycodestyle
- [ ] 8. Synchroniser la spec `openspec/specs/taux-conversion/spec.md` avec le delta
