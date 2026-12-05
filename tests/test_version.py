"""Tests de la cohérence du numéro de version du package kpi.

Valeurs témoins : la version du package est dérivée des tags git par
setuptools-scm (schéma ``post-release``). Les métadonnées du package
installé doivent donc rapporter une version non nulle, cohérente avec
``kpi.__version__`` affichée dans l'interface utilisateur.
"""

import unittest
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as version_package
from pathlib import Path

import kpi

#: Racine du projet (là où se trouve le pyproject.toml).
RACINE_PROJET = Path(__file__).resolve().parents[1]


class TestVersion(unittest.TestCase):
    """Cohérence de kpi.__version__ et des métadonnées du package."""

    def test_version_non_vide(self) -> None:
        """__version__ est une chaîne non vide, non réduite au bug 0.0.0."""
        self.assertIsInstance(kpi.__version__, str)
        self.assertTrue(kpi.__version__)
        self.assertNotEqual(kpi.__version__, "0.0.0")

    def test_version_coherente_avec_metadonnees(self) -> None:
        """__version__ et la métadonnée du package partagent la même base.

        Valeur témoin calculée à la main : une fois le package
        (ré)installé, la métadonnée vaut par ex. ``1.0.0.post23`` ;
        ``kpi.__version__`` doit alors soit lui être identique, soit
        partager le même préfixe ``X.Y.Z`` dérivé du même tag git.

        Si la métadonnée vaut encore ``0.0.0``, l'installation date
        d'avant le correctif du pyproject.toml (bug 82) : le test est
        ignoré, la réinstallation du package doit l'actualiser.
        """
        try:
            _meta = version_package("kpi")
        except PackageNotFoundError:
            self.skipTest("package kpi non installé")
        if _meta == "0.0.0":
            self.skipTest(
                "métadonnées obsolètes (0.0.0) : réinstaller le package"
            )
        self.assertTrue(
            kpi.__version__ == _meta
            or kpi.__version__.startswith(_meta + "."),
            msg=(
                "kpi.__version__ ({}) incohérente avec les métadonnées"
                " ({})".format(kpi.__version__, _meta)
            ),
        )

    def test_section_setuptools_scm_underscore(self) -> None:
        """pyproject.toml utilise l'underscore attendu par setuptools-scm.

        Garde anti-régression du bug 82 : la section avec un tiret
        (``[tool.setuptools-scm]``) est silencieusement ignorée par
        setuptools-scm, qui retombe alors sur la version 0.0.0.
        """
        _contenu = (RACINE_PROJET / "pyproject.toml").read_text(
            encoding="utf-8"
        )
        self.assertIn("[tool.setuptools_scm]", _contenu)
        self.assertNotIn("[tool.setuptools-scm]", _contenu)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
