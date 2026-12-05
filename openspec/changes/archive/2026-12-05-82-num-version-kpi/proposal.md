# Proposal: Corriger le numéro de version du package kpi (82)

## Why

Lors de l'installation du package `kpi` via `uv` ou `pip`, le numéro de
version rapporté est **0.0.0** (`pip show kpi`, `uv pip list`, métadonnées
de la wheel), alors que l'interface utilisateur affiche la vraie version
dérivée des tags git (ex. `1.0.0.post23`).

**Cause racine (vérifiée)** : la section de configuration de
`pyproject.toml` s'appelle `[tool.setuptools-scm]` (avec un tiret),
alors que setuptools-scm ne lit que la section `[tool.setuptools_scm]`
(avec un underscore). La version étant déclarée `dynamic = ["version"]`,
setuptools-scm ne la calcule jamais et setuptools retombe silencieusement
sur `0.0.0` dans les métadonnées du package.

Problème secondaire : `src/kpi/__init__.py` calcule `__version__` en
appelant `setuptools_scm.get_version()` à l'import. Cela fonctionne dans
un clone git (l'UI affiche la bonne version), mais échoue dans une
installation classique (pas de dépôt git dans `site-packages`) et retombe
alors sur `0.0.0+dev` — l'UI afficherait donc aussi une version fausse
dans ce contexte.

## What Changes

- **Corrigé** : `pyproject.toml` — renommer la section
  `[tool.setuptools-scm]` en `[tool.setuptools_scm]` pour que
  setuptools-scm infère la version depuis les tags git au moment du
  build (métadonnées de la wheel/sdist correctes).
- **Modifié** : `src/kpi/__init__.py` — chaîne de résolution de
  `__version__` : d'abord `setuptools_scm.get_version()` (contexte de
  développement dans le clone git), puis
  `importlib.metadata.version("kpi")` (package installé), et enfin
  la constante de repli `0.0.0+dev`. L'UI affiche ainsi la même version
  que les métadonnées du package dans tous les contextes.
- **Nouveau** : tests de cohérence de la version
  (`tests/test_version.py`) et documentation technique du mécanisme de
  versionnement.

## Impact

- Aucun changement de schéma, aucun changement fonctionnel pour
  l'utilisatrice : seule la version rapportée par `pip`/`uv` et la
  cohérence UI ↔ package sont corrigées.
- Fichiers touchés : `pyproject.toml`, `src/kpi/__init__.py`,
  `tests/test_version.py`, `documentation/technique/`.
