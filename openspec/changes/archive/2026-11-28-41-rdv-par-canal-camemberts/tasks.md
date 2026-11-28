# Tasks: RDV par canal en camemberts (un par année)

- [x] 1. Ajouter une branche conditionnelle `{% elif indicateur_selectionne == "RdvParCanal" %}` dans `src/kpi/web/gabarits/kpi.html`, placée avant le bloc générique des indicateurs à 2 dimensions
- [x] 2. Dans cette branche, grouper les `lignes_indicateur` par année (dimension[0]) avec Jinja2, puis pour chaque année générer un `<canvas>` et un script Chart.js `type: 'pie'`
- [x] 3. Chaque camembert affiche les canaux (dimension[1]) en labels et les valeurs sommées pour cette année en données, avec `getRandomColor` pour les couleurs (cohérence inter-années garantie par le hash déterministe)
- [x] 4. Ajouter un titre au-dessus de chaque camembert indiquant l'année
- [x] 5. Configurer l'infobulle pour afficher « <canal> : <nombre> RDV »
- [x] 6. Ajouter un test dans `tests/test_web.py` (ou `test_kpi_web.py`) vérifiant que la page `/kpi?indicateur=RdvParCanal` contient `type: 'pie'` et un canvas par année
- [x] 7. Vérifier manuellement dans le navigateur que les camemberts s'affichent correctement, un par année, avec les bonnes données
