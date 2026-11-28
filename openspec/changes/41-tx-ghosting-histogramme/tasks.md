# Tasks: Taux de ghosting en histogramme

## 1. Modification du gabarit

- [ ] 1.1 Dans `src/kpi/web/gabarits/kpi.html`, branche `indicateur_selectionne == "TauxGhosting"` : remplacer `type: 'line'` par `type: 'bar'` dans la config Chart.js du canvas `chartGhosting` — verify: `grep -n "type: 'bar'" src/kpi/web/gabarits/kpi.html` montre la branche ghosting
- [ ] 1.2 Ajuster le `backgroundColor` du dataset ghosting en `rgba(53, 63, 56, 0.7)` pour des barres pleines lisibles (cohérent avec les autres barres de la page)
- [ ] 1.3 Vérifier que l'axe Y conserve `beginAtZero: true` et `max: 100`

## 2. Tests de non-régression

- [ ] 2.1 Test : GET `/kpi?indicateur=TauxGhosting` → le HTML rendu contient `type: 'bar'` dans le script du canvas `chartGhosting` — verify: recherche de `chartGhosting` + `type: 'bar'` dans le HTML
- [ ] 2.2 Test : GET `/kpi?indicateur=TauxConversion` → le graphique reste inchangé (non-régression)
- [ ] 2.3 Non-régression : `python -m unittest discover -s tests` — tous les tests passent

## 3. Vérification manuelle et style

- [ ] 3.1 Lancer l'application, ouvrir `/kpi?indicateur=TauxGhosting` — verify: le graphique s'affiche bien en barres verticales, axe Y 0–100 %
- [ ] 3.2 `pycodestyle src/ tests/` sans erreur — verify: style PEP 8 respecté
