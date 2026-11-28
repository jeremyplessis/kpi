# Tasks: Ajouter le regroupement par année à « Nombre de conversions »

## 1. Moteur de calcul

- [ ] 1.1 Modifier `NbConversions.dimensions` dans `src/kpi/kpi/indicateurs.py` : `("statut", "canal")` → `("année", "statut", "canal")` — verify: `grep -n 'dimensions' src/kpi/kpi/indicateurs.py | grep NbConv` ou lire la classe
- [ ] 1.2 Modifier `NbConversions.calculer_periode` pour agréger les confirmations par `(année, statut, canal)` et produire les lignes hiérarchiques : pour chaque année triée, d'abord les lignes `("AAAA", "Tous", canal)`, puis les lignes `("AAAA", statut, canal)` — verify: les tests unitaires couvrent ce regroupement
- [ ] 1.3 Mettre à jour la docstring de `NbConversions` pour mentionner le regroupement par année

## 2. Tests unitaires

- [ ] 2.1 Mettre à jour les tests existants de `NbConversions` dans `tests/test_calculs_kpi.py` pour vérifier le regroupement par année — verify: `python -m unittest tests.test_calculs_kpi -v` passe
- [ ] 2.2 Ajouter un test : période couvrant 2 années → 2 blocs année distincts dans les lignes retournées
- [ ] 2.3 Ajouter un test : période sur 1 seule année → 1 seul bloc année
- [ ] 2.4 Non-régression : `python -m unittest discover -s tests` — tous les tests passent

## 3. Tests web

- [ ] 3.1 Ajouter un test dans `tests/test_web.py` : GET `/kpi?indicateur=NbConversions` retourne 200 et le HTML contient les années dans le tableau — verify: le rendu inclut les dimensions année
- [ ] 3.2 Non-régression web : tous les tests web passent

## 4. Vérification manuelle et style

- [ ] 4.1 Lancer l'application, ouvrir `/kpi`, sélectionner « Nombre de conversions » sur « Toutes les années » — verify: les conversions sont bien regroupées par année dans le tableau dépliable
- [ ] 4.2 `pycodestyle src/ tests/` sans erreur — verify: style PEP 8 respecté
