# Tasks: Ajouter le regroupement par année à « Nombre de conversions » (avec « Tous » au niveau 2)

## 1. Moteur de calcul

- [ ] 1.1 Modifier `NbConversions.dimensions` dans `src/kpi/kpi/indicateurs.py` : `("statut", "canal")` → `("année", "statut", "canal")` — verify: lire la classe
- [ ] 1.2 Modifier `NbConversions.calculer_periode` pour agréger par `(année, statut, canal)` avec les lignes `(année, "Tous", canal)` (cumul par canal) suivies des lignes `(année, statut, canal)` — le cumul de l'année (niveau 1) ne doit pas inclure « Tous » — verify: les tests unitaires couvrent ce regroupement
- [ ] 1.3 Mettre à jour la docstring de `NbConversions` pour mentionner le regroupement par année

## 2. Tests unitaires

- [ ] 2.1 Mettre à jour les tests existants de `NbConversions` dans `tests/test_calculs_kpi.py` — verify: `python -m unittest tests.test_calculs_kpi -v` passe
- [ ] 2.2 Test : présence des lignes `(année, "Tous", canal)` au niveau 2
- [ ] 2.3 Test : cumul de l'année = somme des vrais statuts (pas de double comptage de « Tous »)
- [ ] 2.4 Test : période couvrant 2 années → 2 blocs année distincts
- [ ] 2.5 Test : période sur 1 seule année → 1 seul bloc année
- [ ] 2.6 Non-régression : `python -m unittest discover -s tests` — tous les tests passent

## 3. Graphique et total du tableau sans double comptage de « Tous »

- [ ] 3.1 Modifier `src/kpi/web/gabarits/kpi.html` : dans la boucle Jinja du graphique 3D (`chartStacked`), ajouter `{% if _ligne.dimensions[1] != "Tous" %}` pour exclure la catégorie fictive — verify: `grep -n 'Tous' src/kpi/web/gabarits/kpi.html` montre le filtre
- [ ] 3.2 Modifier `calculateTotals` dans `kpi.html` : exclure la clé `"Tous"` du cumul des nœuds intermédiaires (`if (key === "Tous") continue;`) — verify: le total d'une année = somme des vrais statuts
- [ ] 3.3 Le tableau dépliable conserve « Tous » affiché et dépliable au niveau 2

## 4. Tests web

- [ ] 4.1 Test dans `tests/test_web.py` : GET `/kpi?indicateur=NbConversions` → le JS du graphique ne contient pas `"Tous"` comme key2 — verify: `test_nb_conversions_graphique_exclut_tous`
- [ ] 4.2 Test : le JS de `calculateTotals` contient le filtre `key === "Tous"` — verify: recherche dans le HTML rendu
- [ ] 4.3 Non-régression web : tous les tests web passent

## 5. Vérification manuelle et style

- [ ] 5.1 Lancer l'application, ouvrir `/kpi`, sélectionner « Nombre de conversions » sur « Toutes les années » — verify: tableau avec Tous/statut → canal, graphique sans « Tous »
- [ ] 5.2 `pycodestyle src/ tests/` sans erreur sur les fichiers modifiés
