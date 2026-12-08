# Tasks

## 1. Dépendance et script de génération

- [ ] 1.1 Ajouter `markdown>=3.7` à `dependencies` de `pyproject.toml` et vérifier que `.venv/bin/pip install -e .` réussit puis que `import markdown` fonctionne dans le venv
- [ ] 1.2 Créer `outils/generer_html.py` : découverte des sources (`documentation/**/*.md`, `CHANGELOG.md`), conversion markdown → HTML (extensions `tables`, `fenced_code`), réécriture des liens `.md` → `.html`, gabarit avec style embarqué, sortie miroir dans `documentation/html/` ; vérifier que `python -m outils.generer_html` produit l'arborescence du design (README.html, changelog.html, technique/, utilisateur/)
- [ ] 1.3 Rendre le script rejouable : sortie déterministe (pas d'horodatage), suppression des pages orphelines, erreur explicite si une source attendue est absente ; vérifier en exécutant deux fois de suite que `git status --short documentation/html/` reste vide
- [ ] 1.4 Écrire `tests/test_generer_html.py` (sources synthétiques dans un dossier temporaire : titres, listes, tableaux, code, émojis, liens relatifs réécrits, source manquante, suppression d'orphelins) et vérifier que `.venv/bin/python -m unittest tests.test_generer_html` passe

## 2. Service local par l'application

- [ ] 2.1 Dans `src/kpi/web/routes.py` : monter `documentation/html/` (résolu depuis la racine du dépôt) via `StaticFiles(html=True)` sur `/documentation` ; vérifier que `.venv/bin/python -m unittest tests.test_web` passe (montage non cassant)
- [ ] 2.2 Remplacer `_url_changelog`/`_url_documentation` par les routes locales `/documentation/changelog.html` et `/documentation/utilisateur/README.html`, supprimer `_branche_courante` et `_URL_GITHUB` ; vérifier que plus aucune référence à `github.com` ne subsiste dans `routes.py` (`grep -n github.com`)
- [ ] 2.3 Écrire les tests du service local dans `tests/test_web.py` ou `tests/test_kpi_web.py` (page documentation servie 200, changelog servie 200, chemin inconnu 404, liens d'en-tête relatifs locaux avec `target="_blank"`/`rel="noopener"`, absence de `github.com` dans le HTML rendu) et vérifier que la suite passe

## 3. Génération commitée et intégration

- [ ] 3.1 Exécuter `python -m outils.generer_html` sur les sources réelles et vérifier que `documentation/html/` contient une page par source markdown et que les liens entre pages aboutissent (ouvrir `documentation/html/utilisateur/README.html` dans un navigateur, naviguer vers un guide et vers l'index général)
- [ ] 3.2 Vérifier la cohérence de l'ensemble : `.venv/bin/python -m unittest discover -s tests` passe au complet et `.venv/bin/pycodestyle src/ tests/ outils/` ne remonte aucune erreur
- [ ] 3.3 Documenter : ajouter le guide de génération dans `documentation/technique/` (commande, arborescence, déterminisme) et mentionner la consultation locale dans `documentation/utilisateur/` (liens d'en-tête vers pages locales) ; régénérer `documentation/html/` et vérifier que les nouvelles pages sont présentes

## Workflow follow-up

- Commit de la spécification (`docs(...)`), puis commit(s) d'implémentation (`feat(...)`), par la skill openspec-apply-change.
- Test manuel par l'utilisatrice (liens d'en-tête, navigation, hors ligne).
- Archivage du change (openspec-archive-change), entrée CHANGELOG (redaction-changelog), régénération des HTML, commit final, push et MR par l'utilisatrice.
