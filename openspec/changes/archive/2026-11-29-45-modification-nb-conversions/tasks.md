# Tasks: Ajouter le regroupement par année à « Nombre de conversions » (avec « Tous » au niveau 2)

## 1. Moteur de calcul

- [x] 1.1 Modifier `NbConversions.dimensions` dans `src/kpi/kpi/indicateurs.py` : `("statut", "canal")` → `("année", "statut", "canal")` — verify: lire la classe
- [x] 1.2 Modifier `NbConversions.calculer_periode` pour agréger par `(année, statut, canal)` avec les lignes `(année, "Tous", canal)` (cumul par canal) suivies des lignes `(année, statut, canal)` — le cumul de l'année (niveau 1) ne doit pas inclure « Tous » — verify: les tests unitaires couvrent ce regroupement
- [x] 1.3 Mettre à jour la docstring de `NbConversions` pour mentionner le regroupement par année

## 2. Tests unitaires

- [x] 2.1 Mettre à jour les tests existants de `NbConversions` dans `tests/test_calculs_kpi.py` — verify: `python -m unittest tests.test_calculs_kpi -v` passe
- [x] 2.2 Test : présence des lignes `(année, "Tous", canal)` au niveau 2
- [x] 2.3 Test : cumul de l'année = somme des vrais statuts (pas de double comptage de « Tous »)
- [x] 2.4 Test : période couvrant 2 années → 2 blocs année distincts
- [x] 2.5 Test : période sur 1 seule année → 1 seul bloc année
- [x] 2.6 Non-régression : `python -m unittest discover -s tests` — tous les tests passent

## 3. Graphique et total du tableau sans double comptage de « Tous »

- [x] 3.1 Modifier `src/kpi/web/gabarits/kpi.html` : dans la boucle Jinja du graphique 3D (`chartStacked`), ajouter `{% if _ligne.dimensions[1] != "Tous" %}` pour exclure la catégorie fictive — verify: `grep -n 'Tous' src/kpi/web/gabarits/kpi.html` montre le filtre
- [x] 3.2 Modifier `calculateTotals` dans `kpi.html` : calculer le total de tous les enfants (y compris « Tous »), mais exclure la clé `"Tous"` uniquement de la somme du parent — verify: le total d'une année = somme des vrais statuts
- [x] 3.3 Modifier `generateTableHTML` dans `kpi.html` : quand la clé du nœud est « Tous », rendre la cellule de valeur vide — verify: pas de « 0 » affiché pour « Tous »
- [x] 3.4 Le tableau dépliable conserve « Tous » dépliable au niveau 2 (détail par canal accessible)

## 4. Tests web

- [x] 4.1 Test dans `tests/test_web.py` : GET `/kpi?indicateur=NbConversions` → le JS du graphique ne contient pas `"Tous"` comme key2 — verify: `test_nb_conversions_graphique_exclut_tous`
- [x] 4.2 Test : le JS de `calculateTotals` exclut « Tous » de la somme du parent mais calcule son total — verify: recherche dans le HTML rendu
- [x] 4.2b Test : la cellule de valeur de « Tous » est vide dans le rendu du tableau — verify: le JS de generateTableHTML contient la condition sur "Tous" pour la cellule vide
- [x] 4.3 Non-régression web : tous les tests web passent

## 5. Vérification manuelle et style

- [x] 5.1 Lancer l'application, ouvrir `/kpi`, sélectionner « Nombre de conversions » sur « Toutes les années » — verify: tableau avec Tous/statut → canal, graphique sans « Tous »
- [x] 5.2 `pycodestyle src/ tests/` sans erreur sur les fichiers modifiés
