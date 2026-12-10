# Tasks: Dupliquer le paginateur en haut de la liste des dossiers

## 1. Gabarit

- [x] 1.1 Dans `src/kpi/web/gabarits/evenements.html`, extraire le bloc `<nav class="pagination">` dans une macro Jinja2 `paginateur(position)` acceptant `page`, `total_pages`, `url_page_precedente`, `url_page_suivante` et un `aria-label` distinct (« Pagination des dossiers — haut » / « — bas ») — verify : lecture du gabarit, macro appelée deux fois, plus aucun HTML de pagination duplié à la main
- [x] 1.2 Appeler la macro une première fois juste avant la boucle `{% for _groupe in groupes %}` (après les filtres et l'aide de vue d'alerte), la seconde à l'emplacement actuel après la boucle — verify : lecture du gabarit, ordre filtres → paginateur haut → groupes de dates → paginateur bas
- [x] 1.3 Conserver le comportement `total_pages > 1` : aucun paginateur (haut ni bas) sur une page unique, et aucune pagination dans la branche « aucun dossier » — verify : lecture du gabarit, conditions inchangées

## 2. Tests

- [x] 2.1 Étendre `tests/test_web.py` : avec plus de 5 dates distinctes, la page « / » rend deux `<nav class="pagination">` (haut et bas) avec des `aria-label` distincts, les mêmes liens « ← Précédent » / « Suivant → » et le même indicateur « Page X / Y » ; avec 5 dates ou moins, aucun paginateur — verify : `.venv/bin/python -m unittest tests.test_web` puis suite complète `.venv/bin/python -m unittest discover -s tests`
- [x] 2.2 `.venv/bin/pycodestyle src/ tests/` (aucune modification Python attendue, garde-fou) — verify : aucune erreur PEP 8

## 3. Documentation

- [x] 3.1 Mettre à jour la documentation utilisateur (`documentation/utilisateur/`, guide de l'écran des dossiers) : le paginateur est disponible en haut et en bas de la liste — verify : lecture du guide
- [x] 3.2 Mettre à jour la documentation technique si la page des dossiers y est décrite (schéma ou description de la liste) : macro Jinja2 et double paginateur — verify : lecture de la doc technique

## 4. Liens première / dernière page (amendement du test manuel)

- [x] 4.1 Dans `src/kpi/web/routes.py` (`page_evenements`), ajouter au contexte `url_page_premiere` = `_url_page(_requete, 1)` et `url_page_derniere` = `_url_page(_requete, _total_pages)` — verify : lecture de la route, URLs calculées par le même `_url_page` que les liens existants
- [x] 4.2 Étendre la macro `paginateur()` de `evenements.html` : lien « ← Première » (`{% if page > 1 %}`) avant « ← Précédent », lien « Dernière → » (`{% if page < total_pages %}`) après « Suivant », avec les nouvelles variables en paramètres de la macro et des deux appels — verify : lecture du gabarit, masquage aux extrêmes identique à Précédent/Suivant
- [x] 4.3 Étendre `tests/test_web.py` : page 1 (liens « Dernière → » ×2 présents, « ← Première » absents), page intermédiaire (les deux ×2 présents, URLs pointent vers `page=1` et `page=total_pages`, filtres conservés), dernière page (« ← Première » ×2 présents, « Dernière → » absents) — verify : `.venv/bin/python -m unittest discover -s tests`
- [x] 4.4 Mettre à jour les documentations utilisateur et technique (libellés « ← Première » / « Dernière → », masquage aux extrêmes) — verify : lecture des deux guides

## 5. Boutons à pictogrammes (amendement du test manuel)

- [x] 5.1 Dans `evenements.html`, remplacer les libellés des quatre liens de la macro `paginateur()` par les pictogrammes ⏮ ◀ ▶ ⏭, chacun avec `aria-label` et `title` explicites (« Première page », « Page précédente », « Page suivante », « Dernière page ») — verify : lecture du gabarit, masquage aux extrêmes inchangé
- [x] 5.2 Dans `base.html`, mettre en forme les liens `.pagination a` comme des boutons (fond, bord, survol, focus visible — palette de la charte uniquement) — verify : lecture du CSS, couleurs conformes à la charte graphique
- [x] 5.3 Mettre à jour `tests/test_web.py` : pictogrammes ×2 selon la position (page 1 : ▶ ⏭ ×2, pas de ⏮ ◀ ; page 2/2 : ⏮ ◀ ×2, pas de ▶ ⏭ ; page intermédiaire : les quatre ×2), `aria-label` et `title` présents sur chaque bouton — verify : `.venv/bin/python -m unittest discover -s tests`
- [x] 5.4 Mettre à jour les documentations utilisateur et technique (boutons à pictogrammes, aria-labels) — verify : lecture des deux guides

## 6. Icônes vectorielles type lecteur multimédia (amendement du test manuel)

- [x] 6.1 Dans `evenements.html`, remplacer les glyphes de la macro `paginateur()` par des **SVG inline** (`aria-hidden="true"`), triangles seuls pour précédente/suivante et triangle + barre pour première/dernière ; `aria-label` et `title` conservés comme fallback texte — verify : lecture du gabarit, masquage aux extrêmes inchangé
- [x] 6.2 Dans `base.html`, passer `.pagination a` en **boutons ronds** (largeur/hauteur fixes, `border-radius: 50%`, icône `fill: currentColor` centrée) — palette de la charte uniquement — verify : lecture du CSS
- [x] 6.3 Mettre à jour `tests/test_web.py` : icônes SVG présentes par barre selon la position (page 1 : 2 liens ×2 barres ; page intermédiaire : 4 liens ×2), `aria-hidden` sur les SVG, aria-labels et titles inchangés — verify : `.venv/bin/python -m unittest discover -s tests`
- [x] 6.4 Mettre à jour les documentations utilisateur et technique (icônes vectorielles, fallback texte) — verify : lecture des deux guides

## 7. Boutons toujours visibles, grisés et inertes (amendement du test manuel)

- [x] 7.1 Dans `evenements.html`, rendre toujours les quatre boutons : actif = `<a href>` inchangé ; sans effet = `<span class="desactive" aria-disabled="true" title="…">` sans `href`, même icône SVG — verify : lecture du gabarit, aucun bouton masqué sur liste multi-pages
- [x] 7.2 Dans `base.html`, factoriser le style bouton pour `.pagination a` et `.pagination .desactive`, grisage du bouton inerte (bord `--bord`, icône `--encre-doux`, pas de survol, curseur par défaut) — palette de la charte uniquement — verify : lecture du CSS
- [x] 7.3 Mettre à jour `tests/test_web.py` : page 1 → 4 boutons ×2 barres, `aria-disabled="true"` ×4 (« Première page » et « Page précédente » sans `href`), page 2/2 en miroir, page intermédiaire → aucun `aria-disabled`, liens actifs avec `href` conservant les filtres — verify : `.venv/bin/python -m unittest discover -s tests`
- [x] 7.4 Mettre à jour les documentations utilisateur et technique (boutons grisés inertes au lieu de masqués) — verify : lecture des deux guides
