# Tasks: Taux de ghosting en histogramme + libellés mois corrigés

## 1. Modification du gabarit kpi.html

- [x] 1.1 Dans `src/kpi/web/gabarits/kpi.html`, branche `indicateur_selectionne == "TauxGhosting"` : remplacer `type: 'line'` par `type: 'bar'` dans la config Chart.js du canvas `chartGhosting` — verify: `grep -n "type: 'bar'" src/kpi/web/gabarits/kpi.html` montre la branche ghosting
- [x] 1.2 Couleur des barres en jaune foncé charte `#DAB941` : `backgroundColor: 'rgba(218, 185, 65, 0.7)'`, `borderColor: 'rgba(218, 185, 65, 1)'` — cohérent avec la page de détail `/kpi/TauxGhosting`
- [x] 1.3 Vérifier que l'axe Y conserve `beginAtZero: true` et `max: 100`

## 2. Filtre Jinja2 personnalisé `mois02` (option B)

- [x] 2.1 Ajouter la fonction `formater_mois_02d(_mois: int) -> str` dans `src/kpi/web/routes.py` à côté de `formater_date_fr`, retournant `f"{_mois:02d}"` — verify: `grep -n "formater_mois_02d" src/kpi/web/routes.py`
- [x] 2.2 Enregistrer le filtre : `self.modeles.env.filters["mois02"] = formater_mois_02d` dans `__init__` — verify: `grep -n '"mois02"' src/kpi/web/routes.py`
- [x] 2.3 Dans `src/kpi/web/gabarits/kpi.html` ligne ~177 : remplacer la chaîne `replace` par `{{ _ligne.dimensions[1]|mois02 }}` — verify: `grep -n 'replace("1", "01")' src/kpi/web/gabarits/kpi.html` retourne vide
- [x] 2.4 Dans `src/kpi/web/gabarits/kpi_ghosting.html` ligne ~100 : remplacer la chaîne `replace` par `{{ _ligne.mois|mois02 }}` — verify: `grep -rn 'replace("1", "01")' src/kpi/web/gabarits/` retourne vide

## 3. Tests de non-régression

- [x] 3.1 Test : GET `/kpi?indicateur=TauxGhosting` → le HTML rendu contient `type: 'bar'` et `rgba(218, 185, 65` dans le script du canvas `chartGhosting`
- [x] 3.2 Test : GET `/kpi?indicateur=TauxGhosting` → libellés contiennent `"2025/12"` et PAS `2025/0102`, `2026/010`, `2026/0101`
- [x] 3.3 Test : GET `/kpi?indicateur=TauxConversion` → le graphique reste inchangé (non-régression)
- [x] 3.4 Non-régression : `python -m unittest discover -s tests` — tous les tests passent (160 tests OK)

## 4. Vérification manuelle et style

- [ ] 4.1 Lancer l'application, ouvrir `/kpi?indicateur=TauxGhosting` avec bornes 2026/01–2026/12 — verify: l'histogramme affiche des barres avec libellés `2026/01` à `2026/12` corrects
- [ ] 4.2 Ouvrir `/kpi/TauxGhosting` avec les mêmes bornes — verify: mêmes libellés corrects sur le graphique combiné
- [ ] 4.3 `pycodestyle src/ tests/` sans erreur — verify: style PEP 8 respecté
