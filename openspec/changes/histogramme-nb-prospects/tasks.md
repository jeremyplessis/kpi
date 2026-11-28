# Tasks: Histogramme pour le nombre de prospects

## 1. Modification du template

- [ ] 1.1 Dans `src/kpi/web/gabarits/kpi.html`, bloc `NbProspects`/`NbDemandes`, changer `type: 'line'` en `type: 'bar'` — verify: le template rendu contient `type: 'bar'`
- [ ] 1.2 Supprimer les propriétés de courbe (`fill: true`, `tension: 0.3`, `pointRadius: 3`) du dataset — verify: plus présentes dans le bloc
- [ ] 1.3 Ajuster `backgroundColor` en `rgba(53, 63, 56, 0.7)` et `borderWidth` à `1` pour un rendu histogramme — verify: rendu visuel correct

## 2. Tests

- [ ] 2.1 Ajouter un test dans `tests/test_kpi_web.py` vérifiant que le rendu HTML pour `NbProspects` contient `type: 'bar'` et ne contient plus `type: 'line'` dans le bloc concerné — verify: `python -m unittest tests.test_kpi_web` passe
- [ ] 2.2 Vérifier que les tests existants de consultation KPI passent toujours — verify: suite complète verte

## 3. Vérification manuelle

- [ ] 3.1 Lancer l'application et consulter `/kpi?indicateur=NbProspects` — verify: histogramme affiché, valeurs identiques à l'ancienne courbe
