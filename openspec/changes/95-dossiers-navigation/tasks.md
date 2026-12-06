# Tasks: Dupliquer le paginateur en haut de la liste des dossiers

## 1. Gabarit

- [ ] 1.1 Dans `src/kpi/web/gabarits/evenements.html`, extraire le bloc `<nav class="pagination">` dans une macro Jinja2 `paginateur(position)` acceptant `page`, `total_pages`, `url_page_precedente`, `url_page_suivante` et un `aria-label` distinct (« Pagination des dossiers — haut » / « — bas ») — verify : lecture du gabarit, macro appelée deux fois, plus aucun HTML de pagination duplié à la main
- [ ] 1.2 Appeler la macro une première fois juste avant la boucle `{% for _groupe in groupes %}` (après les filtres et l'aide de vue d'alerte), la seconde à l'emplacement actuel après la boucle — verify : lecture du gabarit, ordre filtres → paginateur haut → groupes de dates → paginateur bas
- [ ] 1.3 Conserver le comportement `total_pages > 1` : aucun paginateur (haut ni bas) sur une page unique, et aucune pagination dans la branche « aucun dossier » — verify : lecture du gabarit, conditions inchangées

## 2. Tests

- [ ] 2.1 Étendre `tests/test_web.py` : avec plus de 5 dates distinctes, la page « / » rend deux `<nav class="pagination">` (haut et bas) avec des `aria-label` distincts, les mêmes liens « ← Précédent » / « Suivant → » et le même indicateur « Page X / Y » ; avec 5 dates ou moins, aucun paginateur — verify : `.venv/bin/python -m unittest tests.test_web` puis suite complète `.venv/bin/python -m unittest discover -s tests`
- [ ] 2.2 `.venv/bin/pycodestyle src/ tests/` (aucune modification Python attendue, garde-fou) — verify : aucune erreur PEP 8

## 3. Documentation

- [ ] 3.1 Mettre à jour la documentation utilisateur (`documentation/utilisateur/`, guide de l'écran des dossiers) : le paginateur est disponible en haut et en bas de la liste — verify : lecture du guide
- [ ] 3.2 Mettre à jour la documentation technique si la page des dossiers y est décrite (schéma ou description de la liste) : macro Jinja2 et double paginateur — verify : lecture de la doc technique
