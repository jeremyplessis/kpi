# Design: Corriger le numéro de version du package kpi (82)

## Vue d'ensemble

Deux corrections indépendantes et complémentaires :

1. **Build** : faire en sorte que setuptools-scm calcule réellement la
   version au moment du build (`pyproject.toml`).
2. **Runtime** : faire en sorte que `kpi.__version__` (affichée dans
   l'UI) reste correcte dans tous les contextes d'exécution
   (`src/kpi/__init__.py`).

## Diagnostic (reproduit)

- `pip show kpi` → `Version: 0.0.0` ; la wheel construite embarque
  `Version: 0.0.0` dans `METADATA`.
- `setuptools_scm.get_version(root=".")` appelé directement →
  `1.0.0.post23` : le dépôt git et les tags sont sains.
- `read_pyproject().section_present` → `False` : setuptools-scm 10 ne
  reconnaît pas la section `[tool.setuptools-scm]` (tiret). Il n'attend
  que `[tool.setuptools_scm]` (underscore). Avec
  `dynamic = ["version"]` et aucune inférence, setuptools écrit `0.0.0`.
- Après simple renommage de la section en `[tool.setuptools_scm]`, la
  wheel embarque `Version: 1.0.0.post23` ✅ (vérifié sur une copie du
  dépôt).

## Décisions techniques

### 1. Correction du `pyproject.toml`

```toml
[tool.setuptools_scm]   # underscore, pas de tiret
version_scheme = "post-release"
local_scheme = "dirty-tag"
```

Aucune autre option nécessaire : la version est dérivée des tags git
(`v1.2.3` ou `1.2.3`). Sans tag, setuptools-scm produit
`0.1.devN+…` ; avec des tags, `X.Y.Z` exact sur le tag, et
`X.Y.Z.postN` entre les tags (schéma `post-release`).

### 2. Chaîne de résolution de `__version__` (runtime)

`src/kpi/__init__.py` résout la version dans cet ordre :

1. **`setuptools_scm.get_version()`** (clone git, développement) :
   version la plus fraîche, y compris entre les tags. Échoue hors d'un
   dépôt git → étape suivante.
2. **`importlib.metadata.version("kpi")`** (package installé par
   pip/uv) : lit la métadonnée `Version:` de la dist-info, désormais
   correcte grâce au correctif 1. Ne nécessite aucune dépendance.
3. **Repli** : `0.0.0+dev`, uniquement si les deux échouent (exécution
   depuis les sources sans installation, sans dépôt git).

```python
try:  # 1. développement : version calculée depuis git
    from setuptools_scm import get_version
    __version__ = get_version(
        root="../..",
        relative_to=__file__,
        version_scheme="post-release",
        local_scheme="dirty-tag",
    )
except Exception:
    try:  # 2. package installé : métadonnées pip/uv
        from importlib.metadata import version
        __version__ = version("kpi")
    except Exception:  # 3. repli
        __version__ = "0.0.0+dev"
```

Justification de l'ordre : en développement (clone git, install
éditable), la version scm est plus précise que la métadonnée figée à
l'installation ; dans une installation classique, la version scm n'est
pas disponible et la métadonnée est la seule source fiable. Les deux
sources proviennent du même mécanisme (tags git), elles sont donc
cohérentes entre elles.

Alternative écartée : générer un fichier `_version.py` au build
(`version_file`). Plus « canonique » mais introduit un fichier généré
à gitignorer et complexifie le repli ; la chaîne try/except couvre les
mêmes cas avec moins de pièces mobiles.

### 3. Suppression des doublons de déclaration

`setuptools-scm` reste une dépendance **runtime** (utilisée par la
branche 1 de la chaîne) et une dépendance de build (déjà dans
`[build-system]`). Aucun changement de dépendances.

## Tests

- `tests/test_version.py` :
  - `__version__` est une chaîne non vide ;
  - `__version__` ne vaut pas `"0.0.0"` (la valeur du bug) ;
  - si les métadonnées du package sont lisibles
    (`importlib.metadata.version("kpi")`), `__version__` est cohérente :
    soit identique à la métadonnée, soit une version scm dérivée du
    même tag (préfixe `X.Y.Z` commun) ;
  - la section `[tool.setuptools_scm]` (underscore) est bien présente
    dans `pyproject.toml` et la variante avec tiret est absente (garde
    anti-régression, lecture simple du fichier).
- Vérification manuelle : `pip wheel --no-deps .` → nom de wheel
  `kpi-<version>.whl` ≠ `kpi-0.0.0` ; `pip show kpi` après
  réinstallation → version conforme à `git describe`.
