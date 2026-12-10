# Tasks: Corriger le numéro de version du package kpi (82)

## 1. Correction du build

- [x] 1.1 Renommer la section `[tool.setuptools-scm]` en
  `[tool.setuptools_scm]` dans `pyproject.toml` (underscore) — verify:
  `.venv/bin/python -m pip wheel --no-deps -w /tmp <racine>` produit
  une wheel `kpi-<version>.whl` ≠ `kpi-0.0.0` (version conforme à
  `git describe`)
- [x] 1.2 Conserver `version_scheme = "post-release"` et
  `local_scheme = "dirty-tag"` dans la section renommée — verify:
  lecture du `pyproject.toml`

## 2. Résolution runtime de `__version__`

- [x] 2.1 Réécrire `src/kpi/__init__.py` : chaîne
  `setuptools_scm.get_version()` → `importlib.metadata.version("kpi")`
  → repli `"0.0.0+dev"` — verify: import de `kpi` dans le clone affiche
  la version scm ; import depuis une installation affiche la version
  des métadonnées
- [x] 2.2 Conserver la docstring du module et le style PEP 8 — verify:
  `.venv/bin/pycodestyle src/ tests/`

## 3. Tests

- [x] 3.1 Créer `tests/test_version.py` : `__version__` non vide,
  différente de `"0.0.0"`, cohérente avec les métadonnées du package
  quand elles existent, section `[tool.setuptools_scm]` présente dans
  `pyproject.toml` et variante tiret absente — verify:
  `.venv/bin/python -m unittest tests.test_version`
- [x] 3.2 Non-régression complète — verify:
  `.venv/bin/python -m unittest discover -s tests` (tout passe) et
  `.venv/bin/pycodestyle src/ tests/`

## 4. Documentation

- [x] 4.1 Documenter le mécanisme de versionnement (tags git →
  setuptools-scm → métadonnées → UI) dans
  `documentation/technique/` avec un schéma mermaid — verify: lecture
  du document

## 5. Vérification manuelle (avant commit)

- [x] 5.1 `pip show kpi` après réinstallation (`pip install -e .`)
  affiche la version conforme aux tags git — verify: comparaison avec
  `git describe --tags`
- [x] 5.2 L'UI affiche la même version que `pip show kpi`
