# Tasks: Ajouter le regroupement par année à « Nombre de conversions » (sans niveau « Tous »)

## 1. Moteur de calcul

- [ ] 1.1 Modifier `NbConversions.dimensions` dans `src/kpi/kpi/indicateurs.py` : `("statut", "canal")` → `("année", "statut", "canal")` — verify: lire la classe
- [ ] 1.2 Modifier `NbConversions.calculer_periode` pour agréger les confirmations par `(année, statut, canal)` uniquement — **ne PAS générer de lignes `(année, "Tous", canal)`** — verify: les tests unitaires ne trouvent aucune ligne avec `dimensions[1] == "Tous"`
- [ ] 1.3 Mettre à jour la docstring de `NbConversions` pour mentionner le regroupement par année

## 2. Tests unitaires

- [ ] 2.1 Mettre à jour les tests existants de `NbConversions` dans `tests/test_calculs_kpi.py` : remplacer les filtres `_l.dimensions[1] == "Tous"` par une somme sur tous les statuts — verify: `python -m unittest tests.test_calculs_kpi -v` passe
- [ ] 2.2 Ajouter un test : aucune ligne avec `dimensions[1] == "Tous"` dans le résultat
- [ ] 2.3 Ajouter un test : période couvrant 2 années → 2 blocs année distincts
- [ ] 2.4 Ajouter un test : période sur 1 seule année → 1 seul bloc année
- [ ] 2.5 Non-régression : `python -m unittest discover -s tests` — tous les tests passent

## 3. Tests web

- [ ] 3.1 Ajouter un test dans `tests/test_web.py` : GET `/kpi?indicateur=NbConversions` retourne 200, tableau 3 dimensions, pas de "Tous" — verify: le rendu inclut les années mais pas "Tous"
- [ ] 3.2 Non-régression web : tous les tests web passent

## 4. Vérification manuelle et style

- [ ] 4.1 Lancer l'application, ouvrir `/kpi`, sélectionner « Nombre de conversions » sur « Toutes les années » — verify: hiérarchie année → statut → canal, pas de niveau « Tous »
- [ ] 4.2 `pycodestyle src/ tests/` sans erreur sur les fichiers modifiés — verify: style PEP 8 respecté
